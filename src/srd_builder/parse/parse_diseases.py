"""Parse raw disease data extracted from SRD PDF.

This module takes the raw disease text from extract_diseases.py
and parses it into structured disease records according to the schema.
"""

from __future__ import annotations

import re
from typing import Any

from ..constants import RULESETS
from ..postprocess import normalize_id
from ..utils.condition_references import find_condition_references
from ..utils.prose import clean_text, extract_bullet_points

_ABILITY = r"Constitution|Strength|Dexterity|Intelligence|Wisdom|Charisma"


def _extract_infection_save(text: str) -> dict[str, Any] | None:
    """Extract the save that determines whether the disease is contracted."""

    infection_match = re.search(
        rf"DC\s+(\d+)\s+({_ABILITY})\s+saving throw[^.]*?"
        r"(?:become|becomes|also become) infected",
        text,
        re.IGNORECASE,
    )
    if infection_match:
        ability = infection_match.group(2).lower()
        return {
            "ability": ability,
            "ability_id": f"ability:{ability}",
            "dc": int(infection_match.group(1)),
            "role": "infection",
        }

    dc_first_match = re.search(
        rf"DC\s+(\d+)\s+({_ABILITY})\s+saving throw",
        text,
        re.IGNORECASE,
    )
    if dc_first_match:
        ability = dc_first_match.group(2).lower()
        return {
            "ability": ability,
            "ability_id": f"ability:{ability}",
            "dc": int(dc_first_match.group(1)),
            "role": "infection",
        }

    ability_first_match = re.search(
        rf"({_ABILITY})\s+saving throw.*?DC\s+(\d+)",
        text,
        re.IGNORECASE,
    )
    if ability_first_match:
        ability = ability_first_match.group(1).lower()
        return {
            "ability": ability,
            "ability_id": f"ability:{ability}",
            "dc": int(ability_first_match.group(2)),
            "role": "infection",
        }

    return None


def _duration_value(expression: str, unit: str) -> dict[str, Any]:
    duration: dict[str, Any] = {"unit": unit.lower().rstrip("s")}
    if "d" in expression.lower():
        duration["dice"] = expression.lower()
    else:
        duration["value"] = int(expression)
    return duration


def _extract_incubation(text: str) -> dict[str, Any] | None:
    """Extract the delay from infection until symptoms begin."""

    patterns = (
        r"Symptoms manifest\s+(\d+d\d+|\d+)\s+(hours?|days?|weeks?)\s+after infection",
        r"It takes\s+(\d+d\d+|\d+)\s+(hours?|days?|weeks?)\s+for .*?symptoms to manifest",
        r"(One|\d+)\s+(hours?|days?|weeks?)\s+after infection",
    )
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            continue
        expression = "1" if match.group(1).lower() == "one" else match.group(1)
        return _duration_value(expression, match.group(2))
    return None


def _extract_contagion(text: str) -> dict[str, Any] | None:
    """Extract source-stated transmission methods and preserve their sentence."""

    sentences = re.split(r"(?<=[.!?])\s+", text)
    candidates = [sentence for sentence in sentences if "infected" in sentence.lower()]
    if not candidates:
        return None
    sentence = next(
        (candidate for candidate in candidates if "become infected" in candidate.lower()),
        candidates[0],
    )
    lowered = sentence.lower()
    methods: list[str] = []
    if re.search(r"\bbit(?:e|ten)\b", lowered):
        methods.append("injury")
    if "contact" in lowered:
        methods.append("contact")
    if "drink" in lowered or "water" in lowered:
        methods.append("ingestion")
    if "within " in lowered or "proximity" in lowered:
        methods.append("proximity")
    if not methods:
        return None
    return {"methods": methods, "description": sentence}


def _extract_symptom_checks(text: str) -> list[dict[str, Any]]:
    """Extract repeatable symptom checks with typed failure outcomes."""

    match = re.search(
        rf"great stress[^.]*?DC\s+(\d+)\s+({_ABILITY})\s+saving throw\.\s*"
        r"On a failed save, [^.]*?(\d+)\s*\((\d+d\d+(?:[+-]\d+)?)\)\s*"
        r"(psychic) damage and becomes (incapacitated)[^.]*?for\s+(\d+)\s+(minutes?)",
        text,
        re.IGNORECASE,
    )
    if not match:
        return []

    ability = match.group(2).lower()
    damage_type = match.group(5).lower()
    condition = match.group(6).lower()
    shared_check = {
        "ability": ability,
        "ability_id": f"ability:{ability}",
        "dc": int(match.group(1)),
    }
    return [
        {
            "role": "symptom",
            **shared_check,
            "trigger": "when the infected creature experiences great stress",
            "on_failure": {
                "damage": {
                    "average": int(match.group(3)),
                    "formula": match.group(4).lower(),
                    "type": damage_type,
                    "type_id": f"damage:{damage_type}",
                },
                "conditions": [f"condition:{condition}"],
                "duration": _duration_value(match.group(7), match.group(8)),
            },
        },
        {
            "role": "recovery",
            **shared_check,
            "trigger": "end of each turn while incapacitated with mad laughter",
            "repeat": "end_of_each_turn",
            "on_success": {"ends_conditions": [f"condition:{condition}"]},
        },
    ]


def _extract_long_rest_recovery_checks(text: str) -> list[dict[str, Any]]:
    """Extract a disease's cumulative long-rest recovery procedure."""

    match = re.search(
        rf"At the end of each long rest, an infected creature can make a "
        rf"DC\s+(\d+)\s+({_ABILITY})\s+saving throw\.\s*"
        r"On a successful save, the DC for this save and for the save to avoid "
        r"an attack of [^.]+? drops by (\d+d\d+(?:[+-]\d+)?)\.\s*"
        r"When the saving throw DC drops to (\d+), the creature recovers from "
        r"the disease\.\s*A creature that fails (three|\d+) of these saving "
        r"throws (gains [^.]+)\.",
        text,
        re.IGNORECASE,
    )
    if not match:
        return []

    failure_count = 3 if match.group(5).lower() == "three" else int(match.group(5))
    ability = match.group(2).lower()
    return [
        {
            "role": "recovery",
            "ability": ability,
            "ability_id": f"ability:{ability}",
            "dc": int(match.group(1)),
            "trigger": "end of each long rest while infected",
            "repeat": "end_of_long_rest",
            "on_success": {
                "dc_reduction": {
                    "formula": match.group(3).lower(),
                    "targets": ["this_check", "symptom_check"],
                },
                "recovers_at_dc": int(match.group(4)),
            },
            "on_failure": {
                "failure_threshold": {
                    "count": failure_count,
                    "effect": match.group(6),
                }
            },
        }
    ]


def parse_disease_records(raw_diseases: list[dict[str, Any]], ruleset: str) -> list[dict[str, Any]]:
    """Parse raw disease extractions into structured records.

    Args:
        raw_diseases: List of raw disease dictionaries from extract_diseases
        ruleset: Ruleset identifier used to stamp source_id on each record.

    Returns:
        List of parsed disease dictionaries matching the schema
    """
    parsed = []

    for raw in raw_diseases:
        disease = _parse_single_disease(raw, ruleset)
        if disease:
            parsed.append(disease)

    return parsed


def _parse_single_disease(raw: dict[str, Any], ruleset: str) -> dict[str, Any] | None:
    """Parse a single raw disease into structured format.

    Args:
        raw: Raw disease dictionary with name, raw_text, page

    Returns:
        Parsed disease dictionary or None if parsing fails
    """
    name = raw.get("name", "").strip()
    raw_text = raw.get("raw_text", "")
    page = raw.get("page", 199)
    pages = raw.get("pages", [page])

    if not name or not raw_text:
        return None

    # Clean up text
    text = clean_text(raw_text)

    # Generate simple_name
    simple_name = normalize_id(name)

    # Extract components
    description = text
    save_info = _extract_infection_save(text)
    incubation = _extract_incubation(text)
    contagion = _extract_contagion(text)
    conditions = find_condition_references([text])
    checks = _extract_symptom_checks(text) + _extract_long_rest_recovery_checks(text)
    prose_effects = extract_bullet_points(text)

    result = {
        "id": f"disease:{simple_name}",
        "name": name,
        "simple_name": simple_name,
        "page": page,
        "source": RULESETS[ruleset]["source_id"],
        "description": description,
    }

    # Add optional fields if present
    if conditions:
        result["effects"] = {"conditions": conditions}
    elif prose_effects:
        result["effects"] = {"notes": prose_effects}
    if save_info:
        result["save"] = save_info
    if incubation:
        result["incubation"] = incubation
    if contagion:
        result["contagion"] = contagion
    if checks:
        result["checks"] = checks
    if len(pages) > 1:
        result["pages"] = pages

    return result
