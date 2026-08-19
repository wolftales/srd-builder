"""Parse class data from extracted PDF records into validated records.

GUARDRAILS: Pure parsing/mapping only (no I/O/logging)
BOUNDARIES: Transforms extract_classes() output → structured records
            with metadata.

NOTE: Each class references its progression table (e.g., table:barbarian_progression)
      These tables contain level-by-level features, abilities, and class-specific values.
      Class progression tables need to be extracted from SRD PDF pages 8-55 and added
      to src/srd_builder/extraction/table_targets.py for complete dataset.
"""

from __future__ import annotations

import re
from typing import Any

from srd_builder.constants import RULESETS
from srd_builder.postprocess.ids import normalize_id

_SPECIFIC_WEAPON_REFS = {
    "clubs": "item:club",
    "daggers": "item:dagger",
    "darts": "item:dart",
    "hand crossbows": "item:crossbow_hand",
    "javelins": "item:javelin",
    "light crossbows": "item:crossbow_light",
    "longswords": "item:longsword",
    "maces": "item:mace",
    "quarterstaffs": "item:quarterstaff",
    "rapiers": "item:rapier",
    "scimitars": "item:scimitar",
    "shortswords": "item:shortsword",
    "sickles": "item:sickle",
    "slings": "item:sling",
    "spears": "item:spear",
}


def parse_classes(
    class_data: list[dict[str, Any]],
    ruleset: str,
) -> list[dict[str, Any]]:
    """Parse all classes from extracted PDF records.

    Args:
        class_data: ``classes`` list from
            :func:`srd_builder.extract.datasets.extract_classes.extract_classes`.
            Each dict carries the same shape the legacy ``CLASS_DATA``
            constant exposed (simple_name, name, hit_die, primary_abilities,
            saving_throw_proficiencies, proficiencies, features, subclasses,
            progression, page, plus optional spellcasting/equipment).
        ruleset: Ruleset identifier (e.g., 'srd_5_1') used to stamp
            the canonical source_id on each record.

    Returns:
        List of class records with complete progression data.
        Each record includes extraction_metadata for provenance.
    """
    classes: list[dict[str, Any]] = []

    for entry in class_data:
        class_record = _build_class_record(entry, ruleset)
        classes.append(class_record)

    return classes


def _build_class_record(data: dict[str, Any], ruleset: str) -> dict[str, Any]:
    """Build a complete class record from extracted target data.

    Args:
        data: Single class dict from extract_classes()["classes"].
        ruleset: Ruleset identifier for source_id lookup.

    Returns:
        Fully structured class record with metadata
    """
    simple_name = data["simple_name"]

    record: dict[str, Any] = {
        "id": f"class:{simple_name}",
        "simple_name": simple_name,
        "name": data["name"],
        "hit_die": data["hit_die"],
        "primary_abilities": data["primary_abilities"],
        "saving_throw_proficiencies": data["saving_throw_proficiencies"],
        "proficiencies": _structure_proficiencies(data["proficiencies"]),
        "features": _qualify_feature_ids(data["features"], simple_name),
        "progression": _structure_progression(data["progression"], simple_name, data["features"]),
        "source": RULESETS[ruleset]["source_id"],
        "page": data["page"],
        "extraction_metadata": {
            "source_pages": data["source_pages"],
            "section": "classes",
            "inferred_fields": ["primary_abilities"],
            "extraction_notes": f"{data['name']} class from SRD 5.1",
        },
    }

    # Optional fields
    if "spellcasting" in data:
        record["spellcasting"] = data["spellcasting"]

    if "equipment" in data:
        record["equipment"] = data["equipment"]

    # Add tables_referenced for classes that use standard tables
    # All classes reference proficiency_bonus table
    tables_referenced = ["table:proficiency_bonus"]

    # Each class has its own progression table with class-specific features
    # These tables need to be extracted and added to table_targets.py
    class_table_id = f"table:{simple_name}_progression"
    tables_referenced.append(class_table_id)

    # Spellcasters reference spell slot tables
    if "spellcasting" in data:
        spell_list = data["spellcasting"]["spell_list"]
        # Map spell lists to their table IDs
        # Note: Class-specific spell slot tables need to be extracted from PDF
        if spell_list in ["wizard", "cleric", "druid"]:
            # Full casters use standard spell slot progression
            tables_referenced.append("table:spell_slots_full_caster")
        elif spell_list in ["bard", "sorcerer"]:
            # Full casters use standard spell slot progression
            tables_referenced.append("table:spell_slots_full_caster")
        elif spell_list == "paladin":
            # Half caster - separate table
            tables_referenced.append("table:paladin_spell_slots")
        elif spell_list == "ranger":
            # Half caster - separate table
            tables_referenced.append("table:ranger_spell_slots")
        elif spell_list == "warlock":
            # Pact magic - unique spell slot progression
            tables_referenced.append("table:warlock_spell_slots")

    record["tables_referenced"] = sorted(tables_referenced)
    record["table_roles"] = {
        "progression": class_table_id,
        "proficiency_bonus": "table:proficiency_bonus",
    }
    spell_slot_tables = [ref for ref in tables_referenced if "spell_slot" in ref]
    if spell_slot_tables:
        record["table_roles"]["spell_slots"] = spell_slot_tables[0]

    subclass_feature_refs = [
        f"feature:{simple_name}:{subclass.split(':', 1)[-1]}"
        for subclass in data.get("subclasses", [])
    ]
    if subclass_feature_refs:
        record["subclass_feature_refs"] = subclass_feature_refs

    return record


def _structure_progression(
    progression: list[dict[str, Any]], owner_simple: str, feature_ids: list[str]
) -> list[dict[str, Any]]:
    """Add resolving feature references and the SRD proficiency ladder to rows."""

    available = set(_qualify_feature_ids(feature_ids, owner_simple))
    rows: list[dict[str, Any]] = []
    for raw_row in progression:
        row = dict(raw_row)
        level = int(row["level"])
        row["proficiency_bonus"] = 2 + (level - 1) // 4
        resolved: list[str] = []
        for label in row.get("features", []):
            base_label = re.sub(r"\s*\([^)]*\)\s*$", "", label)
            candidate = f"feature:{owner_simple}:{normalize_id(base_label)}"
            if candidate in available and candidate not in resolved:
                resolved.append(candidate)
        if resolved:
            row["feature_ids"] = resolved
        rows.append(row)
    return rows


def _structure_proficiencies(proficiencies: dict[str, Any]) -> dict[str, Any]:
    """Preserve display proficiencies and add stable categories/item references."""

    structured = dict(proficiencies)
    armor = proficiencies.get("armor", [])
    armor_categories: list[str] = []
    for value in armor:
        mapped = ["light", "medium", "heavy"] if value == "all" else [value.rstrip("s")]
        for category in mapped:
            if category not in armor_categories:
                armor_categories.append(category)

    weapons = proficiencies.get("weapons", [])
    weapon_categories = [value for value in weapons if value in {"simple", "martial"}]
    weapon_refs = [
        _SPECIFIC_WEAPON_REFS[value] for value in weapons if value in _SPECIFIC_WEAPON_REFS
    ]

    if armor_categories:
        structured["armor_categories"] = armor_categories
    if weapon_categories:
        structured["weapon_categories"] = weapon_categories
    if weapon_refs:
        structured["weapon_refs"] = weapon_refs
    return structured


def _qualify_feature_ids(feature_ids: list[str], owner_simple: str) -> list[str]:
    """Rewrite ``feature:rage`` → ``feature:{owner_simple}:rage``.

    Leaves already-qualified IDs (two colons) unchanged.
    """
    qualified: list[str] = []
    for fid in feature_ids:
        parts = fid.split(":")
        if len(parts) >= 3:
            qualified.append(fid)
        elif len(parts) == 2 and parts[0] == "feature":
            qualified.append(f"feature:{owner_simple}:{parts[1]}")
        else:
            qualified.append(fid)
    return qualified
