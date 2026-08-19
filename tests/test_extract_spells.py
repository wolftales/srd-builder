"""Pin extract_spells output against the shipped SRD 5.1 PDF.

Parity gate for the v0.36.0 pdf_probe migration of
src/srd_builder/extract/datasets/extract_spells.py. The byte hash is
computed over the canonical JSON form of the full result (excluding
pdf_sha256 and extractor_version, which would otherwise rebaseline on
every PDF or release bump). If any spell entry, page assignment,
header block, or description block drifts, the test fails loudly.

Skips on container / CI builds where the source PDF isn't bundled.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SRD_5_1_PDF = REPO_ROOT / "rulesets" / "srd_5_1" / "SRD_CC_v5.1.pdf"

EXPECTED_SHA256 = "014f95b30ffc1c7c8dd67312e9d35f96bc8fe07396eceadfde349aec900aea0c"


def _require_pdf_and_fitz() -> None:
    if not SRD_5_1_PDF.exists():
        pytest.skip(f"PDF not present at {SRD_5_1_PDF}")
    try:
        import fitz  # noqa: F401
    except ImportError:
        pytest.skip("pymupdf not installed")


def test_extract_spells_srd_5_1_shape() -> None:
    _require_pdf_and_fitz()
    from srd_builder.extract.datasets.extract_spells import (
        SPELL_END_PAGE,
        SPELL_START_PAGE,
        extract_spells,
    )

    result = extract_spells(SRD_5_1_PDF)

    assert sorted(result.keys()) == ["_meta", "spells"]
    assert len(result["spells"]) == 319

    meta = result["_meta"]
    assert meta["pdf_filename"] == "SRD_CC_v5.1.pdf"
    assert meta["spell_count"] == 319
    assert meta["pages_processed"] == SPELL_END_PAGE - SPELL_START_PAGE + 1
    assert meta["total_warnings"] == 0
    assert meta["extraction_warnings"] == []

    sample = result["spells"][0]
    assert set(sample.keys()) >= {
        "name",
        "page",
        "pages",
        "level_and_school",
        "header_blocks",
        "description_blocks",
    }
    assert sample["name"] == "Acid Arrow"
    assert SPELL_START_PAGE <= sample["page"] <= SPELL_END_PAGE

    # All spells live in the spell-descriptions chapter.
    for spell in result["spells"]:
        assert SPELL_START_PAGE <= spell["page"] <= SPELL_END_PAGE
        assert spell["name"]


def test_extract_spells_srd_5_1_byte_parity() -> None:
    _require_pdf_and_fitz()
    from srd_builder.extract.datasets.extract_spells import extract_spells

    result = extract_spells(SRD_5_1_PDF)
    stable = {k: v for k, v in result.items() if k != "_meta"}
    stable["_meta"] = {
        k: v for k, v in result["_meta"].items() if k not in {"pdf_sha256", "extractor_version"}
    }
    blob = json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8")
    digest = hashlib.sha256(blob).hexdigest()
    assert digest == EXPECTED_SHA256, (
        f"extract_spells output drifted; got {digest}, expected {EXPECTED_SHA256}"
    )


def test_extract_spells_preserves_ordered_multipage_prose_and_headers() -> None:
    _require_pdf_and_fitz()
    from srd_builder.extract.datasets.extract_spells import extract_spells
    from srd_builder.parse.parse_spells import parse_spell_records
    from srd_builder.postprocess.text import clean_text

    raw_spells = extract_spells(SRD_5_1_PDF)["spells"]
    parsed_by_name = {spell["name"]: spell for spell in parse_spell_records(raw_spells)}

    for raw in raw_spells:
        header = clean_text(" ".join(block["text"] for block in raw["header_blocks"]))
        source_description = clean_text(
            " ".join(block["text"] for block in raw["description_blocks"])
        )
        emitted_description = clean_text(
            " ".join(parsed_by_name[clean_text(raw["name"])]["description"])
        )
        assert "System Reference Document" not in header
        assert "System Reference Document" not in source_description
        assert emitted_description == source_description, raw["name"]

    raw_by_name = {spell["name"]: spell for spell in raw_spells}
    assert raw_by_name["Arcane Lock"]["pages"] == [118, 119]
    assert raw_by_name["Contagion"]["pages"] == [129, 130]

    contagion = parsed_by_name["Contagion"]
    assert contagion["casting"]["range"] == {"type": "touch"}
    assert contagion["components"] == {
        "verbal": True,
        "somatic": True,
        "material": False,
    }
    assert "Slimy Doom" in " ".join(contagion["description"])
