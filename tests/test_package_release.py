from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

from srd_builder.utils.bundle_fingerprint import bundle_tree_sha256

_SPEC = importlib.util.spec_from_file_location(
    "package_release_script", Path(__file__).parent.parent / "scripts" / "package_release.py"
)
assert _SPEC is not None and _SPEC.loader is not None
package_release = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(package_release)


def _make_dist(tmp_path: Path) -> Path:
    dist_dir = tmp_path / "dist"
    bundle_dir = dist_dir / "srd_5_1"
    bundle_dir.mkdir(parents=True)
    (bundle_dir / "meta.json").write_text('{"source": "example"}\n', encoding="utf-8")
    report = {
        "bundle": "srd_5_1",
        "ruleset": "srd_5_1",
        "builder_version": "0.40.2",
        "output_format": "json",
        "python_version": "3.14.0",
        "timestamp_utc": "2026-08-18T00:00:00+00:00",
        "bundle_tree_sha256": bundle_tree_sha256(bundle_dir),
    }
    (dist_dir / "build_report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return dist_dir


def test_release_archive_is_canonical_and_deterministic(tmp_path: Path) -> None:
    dist_dir = _make_dist(tmp_path)

    first = tmp_path / "first.tar.gz"
    second = tmp_path / "second.tar.gz"
    command = [
        sys.executable,
        "scripts/package_release.py",
        "--dist",
        str(dist_dir),
        "--output",
    ]
    subprocess.run([*command, str(first)], check=True, capture_output=True, text=True)
    subprocess.run([*command, str(second)], check=True, capture_output=True, text=True)

    assert (
        hashlib.sha256(first.read_bytes()).digest() == hashlib.sha256(second.read_bytes()).digest()
    )
    with tarfile.open(first, "r:gz") as archive:
        assert archive.getnames() == [
            "build_report.json",
            "srd_5_1",
            "srd_5_1/meta.json",
        ]


def test_release_archive_refuses_to_overwrite_existing_output(tmp_path: Path) -> None:
    dist_dir = _make_dist(tmp_path)
    output = tmp_path / "release.tar.gz"
    output.write_bytes(b"keep me")

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        package_release.create_release_archive(dist_dir, output)

    assert output.read_bytes() == b"keep me"


def test_release_archive_rejects_build_report_overlap(tmp_path: Path) -> None:
    dist_dir = _make_dist(tmp_path)
    report = dist_dir / "build_report.json"

    with pytest.raises(ValueError, match="overlap build_report"):
        package_release.create_release_archive(dist_dir, report)


def test_release_archive_rejects_output_inside_bundle(tmp_path: Path) -> None:
    dist_dir = _make_dist(tmp_path)
    output = dist_dir / "srd_5_1" / "release.tar.gz"

    with pytest.raises(ValueError, match="inside the input bundle"):
        package_release.create_release_archive(dist_dir, output)


def test_release_archive_cleans_temporary_file_when_publish_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    dist_dir = _make_dist(tmp_path)
    output = tmp_path / "release.tar.gz"
    before = set(tmp_path.iterdir())

    def fail_publish(_source: Path, _destination: Path) -> None:
        raise FileExistsError("simulated publication race")

    monkeypatch.setattr(package_release.os, "link", fail_publish)

    with pytest.raises(FileExistsError, match="publication race"):
        package_release.create_release_archive(dist_dir, output)

    assert not output.exists()
    assert set(tmp_path.iterdir()) == before
