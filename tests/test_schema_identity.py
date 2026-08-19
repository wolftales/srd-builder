"""Pin the public identity metadata of every shipped schema."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

SCHEMA_DIR = Path(__file__).parent.parent / "schemas"
RULESET_SCHEMA_BASE = "https://wolftales.github.io/srd-builder/schemas/srd_5_1"
RULESET_SCHEMA_TITLES = {
    "ability_score.schema.json": "SRD 5.1 Ability Score Record",
    "class.schema.json": "SRD 5.1 Class Record",
    "condition.schema.json": "SRD 5.1 Condition Record",
    "damage_type.schema.json": "SRD 5.1 Damage Type Record",
    "disease.schema.json": "SRD 5.1 Disease Record",
    "equipment.schema.json": "SRD 5.1 Equipment Item Record",
    "features.schema.json": "SRD 5.1 Feature Record",
    "lineage.schema.json": "SRD 5.1 Lineage Record",
    "magic_item.schema.json": "SRD 5.1 Magic Item Record",
    "meta.schema.json": "SRD 5.1 Bundle Envelope (meta.json)",
    "monster.schema.json": "SRD 5.1 Monster Record",
    "poison.schema.json": "SRD 5.1 Poison Record",
    "rule.schema.json": "SRD 5.1 Rule Record",
    "skill.schema.json": "SRD 5.1 Skill Record",
    "spell.schema.json": "SRD 5.1 Spell Record",
    "table.schema.json": "SRD 5.1 Reference Table Record",
    "weapon_property.schema.json": "SRD 5.1 Weapon Property Record",
}


def _load(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def test_shipped_schema_identity_metadata_is_canonical() -> None:
    """Ruleset schemas name SRD 5.1; the build report remains producer-level."""
    expected_files = {*RULESET_SCHEMA_TITLES, "build_report.schema.json"}
    actual_files = {path.name for path in SCHEMA_DIR.glob("*.schema.json")}
    assert actual_files == expected_files

    for name, title in RULESET_SCHEMA_TITLES.items():
        schema = _load(name)
        assert schema["$id"] == f"{RULESET_SCHEMA_BASE}/{name}"
        assert schema["title"] == title
        date.fromisoformat(schema["last_modified"])

    build_report = _load("build_report.schema.json")
    assert build_report["$id"] == (
        "https://wolftales.github.io/srd-builder/schemas/build_report.schema.json"
    )
    assert build_report["title"] == "srd-builder Build Report (build_report.json)"
    date.fromisoformat(build_report["last_modified"])
