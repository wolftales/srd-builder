from pathlib import Path

import pytest


@pytest.mark.parametrize("name", ["COMPATIBILITY.md", "DATA_DICTIONARY.md", "SCHEMAS.md"])
def test_shipped_document_matches_source(name: str) -> None:
    source = Path("docs") / name
    shipped = Path("dist/srd_5_1/docs") / name
    assert shipped.read_bytes() == source.read_bytes()
