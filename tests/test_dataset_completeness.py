"""Test that all expected datasets are present and populated with expected counts.

This test catches issues like empty monsters.json or missing datasets that would
otherwise go unnoticed until a user reports it.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from srd_builder.postprocess.ids import normalize_id

DIST_DIR = Path("dist/srd_5_1")
PDF_PATH = Path("rulesets/srd_5_1/SRD_CC_v5.1.pdf")
PDF_AVAILABLE = PDF_PATH.exists()

# Expected minimum counts for each dataset
# These represent the known SRD 5.1 content
EXPECTED_COUNTS = {
    "monsters": 317,  # 201 monsters + 95 creatures (MM-A) + 21 NPCs (MM-B)
    "spells": 319,  # All SRD spells
    "equipment": 200,  # ~200+ equipment items (weapons, armor, gear, packs, etc.)
    "rules": 167,  # Game rules and mechanics (v0.30.0: dedupe + section-namespaced ids)
    "tables": 35,  # Reference tables (v0.30.0: dropped 3 appendix duplicates)
    "lineages": 9,  # Player character lineages (races)
    "classes": 12,  # Player character classes
    "conditions": 15,  # Standard game conditions
    "diseases": 3,  # Cackle Fever, Sewer Plague, Sight Rot
    "poisons": 14,  # Poison items from table
    "features": 245,  # Class features + lineage traits
    # Note: madness tables are in tables.json, not a separate madness.json file
}


@pytest.mark.parametrize("dataset_name,expected_min", EXPECTED_COUNTS.items())
def test_dataset_populated(dataset_name: str, expected_min: int) -> None:
    """Test that each dataset exists and has at least the expected number of items."""
    dataset_path = DIST_DIR / f"{dataset_name}.json"

    if not dataset_path.exists():
        pytest.skip(f"{dataset_name}.json not found - build may not have run")

    document = json.loads(dataset_path.read_text(encoding="utf-8"))

    # v0.30.0 phase 2 unified all prose datasets on the "items" envelope.
    items = document.get("items", [])

    assert isinstance(items, list), f"{dataset_name}.json 'items' should be a list"
    assert len(items) > 0, f"{dataset_name}.json should not be empty"
    assert len(items) >= expected_min, (
        f"{dataset_name}.json has {len(items)} items, expected at least {expected_min}"
    )


def test_all_datasets_have_standard_meta_fields() -> None:
    """Test that all datasets have the standard _meta fields in correct order."""
    # As of v0.38.0 the sibling `build_report` pointer has been removed from
    # each dataset's _meta; build_report.json lives outside the bundle.
    standard_fields = [
        "source",
        "ruleset_version",
        "game_system",
        "schema_version",
    ]

    for dataset_name in EXPECTED_COUNTS.keys():
        dataset_path = DIST_DIR / f"{dataset_name}.json"

        if not dataset_path.exists():
            continue  # Skip if not built yet

        document = json.loads(dataset_path.read_text(encoding="utf-8"))
        meta = document.get("_meta", {})

        # Check all standard fields are present
        for field in standard_fields:
            assert field in meta, f"{dataset_name}.json missing standard _meta field: {field}"

        # Check field order (Python 3.7+ dicts maintain insertion order)
        meta_keys = list(meta.keys())
        for i, expected_field in enumerate(standard_fields):
            assert meta_keys[i] == expected_field, (
                f"{dataset_name}.json _meta field order incorrect. "
                f"Expected {expected_field} at position {i}, got {meta_keys[i]}"
            )


def test_all_datasets_have_valid_schema_versions() -> None:
    """Schema versions are valid and producer versions stay outside the bundle."""

    for dataset_name in EXPECTED_COUNTS.keys():
        dataset_path = DIST_DIR / f"{dataset_name}.json"

        if not dataset_path.exists():
            continue

        document = json.loads(dataset_path.read_text(encoding="utf-8"))
        meta = document.get("_meta", {})

        schema_version = meta.get("schema_version")
        assert "generated_by" not in meta

        # Validate schema_version format (each dataset can have its own version)
        if schema_version:
            assert isinstance(schema_version, str), f"{dataset_name} schema_version must be string"
            parts = schema_version.split(".")
            assert len(parts) == 3, f"{dataset_name} schema_version must be MAJOR.MINOR.PATCH"
            assert all(p.isdigit() for p in parts), f"{dataset_name} parts must be numeric"


def test_reviewed_spell_mechanics_match_the_emitted_contract() -> None:
    spells = {
        item["name"]: item for item in json.loads((DIST_DIR / "spells.json").read_text())["items"]
    }

    assert spells["Symbol"]["effects"]["save"]["on_success"] == "half"
    for name in (
        "Calm Emotions",
        "Dispel Evil and Good",
        "Protection from Evil and Good",
        "Magnificent Mansion",
        "Scrying",
    ):
        assert "conditions" not in spells[name].get("effects", {})


def test_class_progression_feature_graph_is_closed() -> None:
    classes = json.loads((DIST_DIR / "classes.json").read_text())["items"]
    feature_ids = {
        item["id"] for item in json.loads((DIST_DIR / "features.json").read_text())["items"]
    }
    missing: list[tuple[str, int, str]] = []
    for class_record in classes:
        owner = class_record["simple_name"]
        for row in class_record["progression"]:
            resolved = set(row.get("feature_ids", []))
            for label in row.get("features", []):
                base_label = re.sub(r"\s*\([^)]*\)\s*$", "", label)
                candidate = f"feature:{owner}:{normalize_id(base_label)}"
                if candidate in feature_ids and candidate not in resolved:
                    missing.append((owner, row["level"], candidate))
    assert missing == []


def test_class_provenance_covers_exact_extracted_spans() -> None:
    document = json.loads((DIST_DIR / "classes.json").read_text())
    assert document["_meta"]["source_pages"] == "8-55"
    wizard = next(item for item in document["items"] if item["id"] == "class:wizard")
    assert wizard["page"] == 52
    assert wizard["extraction_metadata"]["source_pages"] == [52, 53, 54, 55]
    assert wizard["extraction_metadata"]["inferred_fields"] == ["primary_abilities"]


def test_dragonborn_table_references_are_complete_ids() -> None:
    lineages = json.loads((DIST_DIR / "lineages.json").read_text())["items"]
    dragonborn = next(item for item in lineages if item["id"] == "lineage:dragonborn")
    ancestry = next(trait for trait in dragonborn["traits"] if trait["name"] == "Draconic Ancestry")
    assert ancestry["references_table"] == "table:draconic_ancestry"
    assert dragonborn["tables_referenced"] == ["table:draconic_ancestry"]


def test_pdf_location() -> None:
    """Test that the PDF is in the expected location (local development only).

    The PDF should be at rulesets/srd_5_1/SRD_CC_v5.1.pdf (not in the raw/ subdirectory).
    This catches bugs where build.py looks in the wrong directory.

    Skipped if PDF not present (e.g., CI environment).
    """
    if not PDF_PATH.exists():
        pytest.skip("PDF not available - test only relevant when PDF is present")

    # Also check that it's NOT in the wrong location (raw/ subdirectory)
    wrong_location = Path("rulesets/srd_5_1/raw/SRD_CC_v5.1.pdf")
    if wrong_location.exists():
        pytest.fail(
            f"PDF found at {wrong_location} - it should be in the parent directory instead. "
            "Move it to rulesets/srd_5_1/SRD_CC_v5.1.pdf"
        )


def test_meta_json_extraction_status() -> None:
    """Test that meta.json marks all datasets as complete."""
    meta_path = DIST_DIR / "meta.json"

    if not meta_path.exists():
        pytest.skip("meta.json not found - build may not have run")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    datasets = meta.get("datasets", {})

    for dataset_name in EXPECTED_COUNTS.keys():
        entry = datasets.get(dataset_name) or {}
        status = entry.get("status")
        assert status == "complete", (
            f"meta.json shows {dataset_name} status as '{status}', expected 'complete'"
        )
