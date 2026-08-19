"""Tests for the class extractor (PDF -> raw structured data).

These tests pin the extractor's behavior against the actual SRD 5.1 PDF
by comparing it to a JSON snapshot of the (DISPUTED) hand-curated
``CLASS_DATA`` list (see
``tests/fixtures/srd_5_1/class_targets_snapshot.json``). The snapshot
is the safety net the retirement cutover for
``rulesets/srd_5_1/class_targets.py`` is being built against; do not
introduce new consumers of it.

The extractor is grown incrementally (one field group per commit), so
each test marked ``# step N`` only runs once the extractor reaches that
field. Earlier tests must keep passing as later commits land.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from srd_builder.extract.datasets.extract_classes import extract_classes

PDF_PATH = Path("rulesets/srd_5_1/SRD_CC_v5.1.pdf")
_SNAPSHOT_PATH = Path("tests/fixtures/srd_5_1/class_targets_snapshot.json")
CLASS_DATA: list[dict] = json.loads(_SNAPSHOT_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def extracted_classes(srd_5_1_pdf: Path) -> list[dict]:
    return extract_classes(srd_5_1_pdf)["classes"]


# ---------------------------------------------------------------------------
# Step 1 — class discovery
# ---------------------------------------------------------------------------


def test_extracts_twelve_classes_in_pdf_order(extracted_classes: list[dict]) -> None:
    assert [c["name"] for c in extracted_classes] == [c["name"] for c in CLASS_DATA]


def test_each_class_has_expected_simple_name(extracted_classes: list[dict]) -> None:
    expected = {c["name"]: c["simple_name"] for c in CLASS_DATA}
    actual = {c["name"]: c["simple_name"] for c in extracted_classes}
    assert actual == expected


def test_each_class_has_expected_page(extracted_classes: list[dict]) -> None:
    expected = {c["name"]: c["page"] for c in CLASS_DATA}
    actual = {c["name"]: c["page"] for c in extracted_classes}
    assert actual == expected


def test_each_class_has_exact_inclusive_source_pages(extracted_classes: list[dict]) -> None:
    expected = {
        "Barbarian": list(range(8, 11)),
        "Bard": list(range(11, 15)),
        "Cleric": list(range(15, 19)),
        "Druid": list(range(19, 24)),
        "Fighter": list(range(24, 26)),
        "Monk": list(range(26, 30)),
        "Paladin": list(range(30, 35)),
        "Ranger": list(range(35, 39)),
        "Rogue": list(range(39, 42)),
        "Sorcerer": list(range(42, 46)),
        "Warlock": list(range(46, 52)),
        "Wizard": list(range(52, 56)),
    }
    assert {entry["name"]: entry["source_pages"] for entry in extracted_classes} == expected


def test_source_pages_label(srd_5_1_pdf: Path) -> None:
    assert extract_classes(srd_5_1_pdf)["source_pages"] == "8-55"


# ---------------------------------------------------------------------------
# Step 2 — hit_die / primary_abilities / saving_throws / proficiencies
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_hit_die_matches_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["hit_die"] == expected["hit_die"]


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_primary_abilities_matches_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["primary_abilities"] == expected["primary_abilities"]


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_saving_throws_match_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["saving_throw_proficiencies"] == expected["saving_throw_proficiencies"]


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_proficiencies_match_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["proficiencies"] == expected["proficiencies"]


# ---------------------------------------------------------------------------
# Step 3 — features + subclasses
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_features_match_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert set(ex["features"]) == {
        *expected["features"],
        "feature:ability_score_improvement",
    }


def test_every_class_preserves_ability_score_improvement_heading(
    extracted_classes: list[dict],
) -> None:
    for entry in extracted_classes:
        assert entry["features"].count("feature:ability_score_improvement") == 1


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_subclasses_match_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["subclasses"] == expected["subclasses"]


# ---------------------------------------------------------------------------
# Step 4 — spellcasting block (8 caster classes; absent on the other 4)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_spellcasting_matches_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    if "spellcasting" in expected:
        assert ex.get("spellcasting") == expected["spellcasting"]
    else:
        assert "spellcasting" not in ex, (
            f"{expected['name']} should NOT have a spellcasting block, got "
            f"{ex.get('spellcasting')!r}"
        )


# ---------------------------------------------------------------------------
# Step 5 — progression (per-class first-page progression table walk)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("expected", CLASS_DATA, ids=lambda c: c["name"])
def test_progression_matches_snapshot(extracted_classes: list[dict], expected: dict) -> None:
    ex = next(c for c in extracted_classes if c["name"] == expected["name"])
    assert ex["progression"] == expected["progression"]


def test_progression_covers_all_20_levels_for_every_class(
    extracted_classes: list[dict],
) -> None:
    for c in extracted_classes:
        levels = [row["level"] for row in c["progression"]]
        assert levels == list(range(1, 21)), f"{c['name']} progression missing levels: got {levels}"
