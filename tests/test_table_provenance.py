"""Regression tests for source-grounded table page provenance."""

from __future__ import annotations

from srd_builder.extract.extraction_metadata import get_table_metadata
from srd_builder.extract.table_targets import TARGET_TABLES
from srd_builder.postprocess.derive_reference_tables import (
    _derive_proficiency_bonus,
    _derive_spell_slot_table,
    _derive_warlock_spell_slots,
)


def _page_list(value: int | list[int]) -> list[int]:
    return [value] if isinstance(value, int) else sorted(value)


def test_table_targets_match_extraction_config_pages() -> None:
    mismatches = []
    for target in TARGET_TABLES:
        config = get_table_metadata(target["simple_name"])
        if config and "pages" in config:
            target_pages = _page_list(target["page"])
            config_pages = sorted(config["pages"])
            if target_pages != config_pages:
                mismatches.append((target["simple_name"], target_pages, config_pages))

    assert mismatches == []


def test_derived_tables_inherit_their_source_progression_page() -> None:
    proficiency_source = {
        "id": "table:barbarian_progression",
        "page": 8,
        "columns": [{"name": "Level"}, {"name": "Proficiency Bonus"}],
        "rows": [["1st", "+2"]],
    }
    proficiency = _derive_proficiency_bonus([proficiency_source])
    assert proficiency["page"] == 8
    assert proficiency["section"] == "Chapter 1: Characters"

    paladin_source = {
        "id": "table:paladin_progression",
        "page": 30,
        "columns": [
            {"name": "Level"},
            {"name": "1st"},
            {"name": "2nd"},
            {"name": "3rd"},
            {"name": "4th"},
            {"name": "5th"},
        ],
        "rows": [["1st", "0", "0", "0", "0", "0"]],
    }
    paladin = _derive_spell_slot_table(
        [paladin_source],
        table_id="table:paladin_spell_slots",
        simple_name="paladin_spell_slots",
        display_name="Paladin Spell Slots",
        progression_id="table:paladin_progression",
        slot_levels=["1st", "2nd", "3rd", "4th", "5th"],
        section="Chapter 3: Classes - Paladin",
        notes="Derived for test.",
    )
    assert paladin["page"] == 30

    warlock_source = {
        "id": "table:warlock_progression",
        "page": 46,
        "columns": [
            {"name": "Level"},
            {"name": "Spell Slots"},
            {"name": "Slot Level"},
        ],
        "rows": [["1st", "1", "1st"]],
    }
    warlock = _derive_warlock_spell_slots([warlock_source])
    assert warlock["page"] == 46
