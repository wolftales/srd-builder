from __future__ import annotations

import importlib.util
from pathlib import Path

_SCRIPT = Path("scripts/generate_data_dictionary.py")
_SPEC = importlib.util.spec_from_file_location("generate_data_dictionary", _SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)


def test_universal_fields_are_the_actual_entity_schema_intersection() -> None:
    schema_files = sorted(Path("schemas").glob("*.schema.json"))
    shared, entity_count = _MODULE.entity_schema_property_intersection(schema_files)
    rendered = "\n".join(_MODULE.generate_universal_fields_section(schema_files))

    assert entity_count == 16
    assert shared == {"id", "name", "simple_name"}
    assert "`aliases`" not in rendered
    for field in shared:
        assert f"- `{field}`" in rendered
