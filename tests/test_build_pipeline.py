import hashlib
import json
from pathlib import Path

import jsonschema

from srd_builder.build import build
from srd_builder.constants import EXTRACTOR_VERSION
from srd_builder.utils.bundle_fingerprint import bundle_tree_sha256
from srd_builder.utils.metadata import read_schema_version


def test_build_pipeline(tmp_path, monkeypatch):
    class _DummyValidator:
        def __init__(self, _schema):
            pass

        def validate(self, _instance):
            return None

        def iter_errors(self, _instance):
            return iter(())

    monkeypatch.setattr(jsonschema, "Draft202012Validator", _DummyValidator)

    from srd_builder.utils import validate as validate_module

    ruleset = "srd_5_1"
    rulesets_root = tmp_path / "rulesets"
    ruleset_dir = rulesets_root / ruleset
    raw_dir = ruleset_dir / "raw"
    raw_dir.mkdir(parents=True)

    fixture_raw = Path("tests/fixtures/srd_5_1/raw/monsters.json")
    fixture_data = json.loads(fixture_raw.read_text(encoding="utf-8"))

    raw_dir.joinpath("monsters.json").write_text(
        json.dumps(fixture_data, indent=2),
        encoding="utf-8",
    )

    # Create a mock PDF in ruleset root (changed from raw_dir in v0.16.0)
    pdf_path = ruleset_dir / "test_srd.pdf"
    pdf_path.write_bytes(b"placeholder pdf data")

    # Mock extract_monsters to avoid PDF parsing issues with fake PDF
    from srd_builder import build as build_module

    def mock_extract_monsters(_pdf_path):
        # Return structure matching extract_monsters output
        # fixture_data is a list of monsters, but extract_monsters returns dict with metadata
        return {
            "monsters": fixture_data,  # The fixture is already a list
            "_meta": {
                "pdf_sha256": hashlib.sha256(pdf_path.read_bytes()).hexdigest(),
                "extractor_version": EXTRACTOR_VERSION,
                "pages_processed": 134,
                "monster_count": len(fixture_data),
                "total_warnings": 0,
                "extraction_warnings": [],
            },
        }

    monkeypatch.setattr(build_module, "extract_monsters", mock_extract_monsters)

    monkeypatch.chdir(tmp_path)

    out_dir = tmp_path / "dist"
    report_path = build(
        ruleset=ruleset,
        output_format="json",
        out_dir=out_dir,
        bundle=True,
    )
    assert report_path.exists()

    dist_ruleset_dir = out_dir / ruleset
    assert dist_ruleset_dir.exists()

    assert raw_dir.is_dir()

    # Check pdf_meta.json (input validation file)
    pdf_meta_path = raw_dir / "pdf_meta.json"
    assert pdf_meta_path.exists()
    pdf_meta = json.loads(pdf_meta_path.read_text(encoding="utf-8"))
    expected_hash = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
    assert pdf_meta["pdf_sha256"] == expected_hash

    # Check meta.json at package root (rich consumer metadata)
    dist_meta_path = dist_ruleset_dir / "meta.json"
    assert dist_meta_path.exists()
    dist_meta = json.loads(dist_meta_path.read_text(encoding="utf-8"))
    assert dist_meta["ruleset_version"] == "5.1"
    assert dist_meta["source"] == "SRD_CC_v5.1"
    assert "license" in dist_meta
    assert "page_index" in dist_meta
    assert "datasets" in dist_meta
    assert "builder_version" not in dist_meta
    # datasets block carries file/count/status per dataset
    monsters_entry = dist_meta["datasets"]["monsters"]
    assert monsters_entry["file"] == "monsters.json"
    assert monsters_entry["status"] == "complete"

    # Check data files at package root (flat structure)
    monsters_path = dist_ruleset_dir / "monsters.json"
    index_path = dist_ruleset_dir / "index.json"
    assert monsters_path.exists()
    assert index_path.exists()

    monsters_doc = json.loads(monsters_path.read_text(encoding="utf-8"))
    monsters_meta = monsters_doc["_meta"]
    assert monsters_meta["source"] == "SRD_CC_v5.1"
    assert monsters_meta["ruleset_version"] == "5.1"
    assert monsters_meta["game_system"] == "dnd5e"
    assert monsters_meta["schema_version"] == read_schema_version("monster")
    # As of v0.38.0 the sibling build_report pointer is gone from dataset _meta;
    # build_report.json lives one directory up (alongside the bundle).
    assert "build_report" not in monsters_meta
    assert monsters_meta["dataset"] == "monsters"
    assert monsters_meta["item_count"] == len(monsters_doc["items"])
    assert monsters_meta["extraction_warnings"] == []
    assert "generated_by" not in monsters_doc["_meta"]
    assert len(monsters_doc["items"]) > 0

    # build_report.json now lives at dist/build_report.json (one level above the
    # bundle directory) so the bundle stays byte-deterministic.
    sibling_report_path = dist_ruleset_dir.parent / "build_report.json"
    assert sibling_report_path.exists()
    sibling_report = json.loads(sibling_report_path.read_text(encoding="utf-8"))
    assert sibling_report["bundle"] == ruleset
    assert sibling_report["ruleset"] == ruleset
    assert "timestamp_utc" in sibling_report
    assert "builder_version" in sibling_report
    assert sibling_report["bundle_tree_sha256"] == bundle_tree_sha256(dist_ruleset_dir)

    index_doc = json.loads(index_path.read_text(encoding="utf-8"))
    assert index_doc["_meta"]["ruleset_version"] == "5.1"
    assert "conflicts" not in index_doc or index_doc["conflicts"]

    # The complete bundle must remain byte-identical even when only the
    # producer version changes. Producer identity belongs in build_report.json.
    first_pdf_meta_bytes = pdf_meta_path.read_bytes()
    bundle_snapshot = {
        path.relative_to(dist_ruleset_dir).as_posix(): path.read_bytes()
        for path in dist_ruleset_dir.rglob("*")
        if path.is_file()
    }
    monkeypatch.setattr(build_module, "__version__", "9.9.9")
    build(
        ruleset=ruleset,
        output_format="json",
        out_dir=out_dir,
        bundle=True,
    )
    assert first_pdf_meta_bytes == pdf_meta_path.read_bytes()
    rebuilt_snapshot = {
        path.relative_to(dist_ruleset_dir).as_posix(): path.read_bytes()
        for path in dist_ruleset_dir.rglob("*")
        if path.is_file()
    }
    assert bundle_snapshot == rebuilt_snapshot
    rebuilt_report = json.loads(report_path.read_text(encoding="utf-8"))
    assert rebuilt_report["builder_version"] == "9.9.9"
    assert rebuilt_report["bundle_tree_sha256"] == bundle_tree_sha256(dist_ruleset_dir)

    monkeypatch.setattr(validate_module, "DIST_DIR", out_dir)
    monkeypatch.setattr(validate_module, "RULESETS_DIR", rulesets_root)
    validate_module.validate_ruleset(ruleset)
