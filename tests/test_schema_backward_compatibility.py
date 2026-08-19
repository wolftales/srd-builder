"""Focused compatibility checks against accepted pre-change schema shapes."""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA = Path("schemas/disease.schema.json")


def test_disease_schema_preserves_v4_1_empty_on_failure_object() -> None:
    """The additive v4.2 vocabulary must not reject a v4.1-valid check."""

    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    record = {
        "id": "disease:compatibility_probe",
        "name": "Compatibility Probe",
        "simple_name": "compatibility_probe",
        "description": "Synthetic boundary record for schema compatibility.",
        "source": "schema_compatibility_test",
        "page": 1,
        "checks": [
            {
                "role": "symptom",
                "ability": "constitution",
                "ability_id": "ability:constitution",
                "dc": 10,
                "trigger": "when the compatibility boundary is exercised",
                "on_failure": {},
            }
        ],
    }

    errors = sorted(Draft202012Validator(schema).iter_errors(record), key=str)
    assert not errors, "disease schema narrowed a v4.1-valid record: " + "; ".join(
        error.message for error in errors
    )
