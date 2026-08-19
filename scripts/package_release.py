#!/usr/bin/env python3
"""Create a deterministic canonical srd-builder release archive."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import tarfile
import tempfile
from pathlib import Path

from srd_builder.utils.bundle_fingerprint import bundle_tree_sha256


def _tar_info(path: Path, arcname: str) -> tarfile.TarInfo:
    info = tarfile.TarInfo(arcname)
    info.mtime = 0
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    if path.is_dir():
        info.type = tarfile.DIRTYPE
        info.mode = 0o755
        info.size = 0
    else:
        info.type = tarfile.REGTYPE
        info.mode = 0o644
        info.size = path.stat().st_size
    return info


def create_release_archive(dist_dir: Path, output: Path | None = None) -> Path:
    report_path = dist_dir / "build_report.json"
    if not report_path.is_file():
        raise FileNotFoundError(f"Missing adjacent build report: {report_path}")

    report = json.loads(report_path.read_text(encoding="utf-8"))
    bundle_name = report["bundle"]
    builder_version = report["builder_version"]
    bundle_dir = dist_dir / bundle_name
    if not bundle_dir.is_dir():
        raise FileNotFoundError(f"Missing bundle directory: {bundle_dir}")

    actual_fingerprint = bundle_tree_sha256(bundle_dir)
    expected_fingerprint = report.get("bundle_tree_sha256")
    if actual_fingerprint != expected_fingerprint:
        raise ValueError(
            "build_report.json does not identify the current bundle tree: "
            f"expected {expected_fingerprint!r}, found {actual_fingerprint!r}"
        )

    output = output or dist_dir / f"srd-builder-{builder_version}.tar.gz"
    output_resolved = output.resolve(strict=False)
    report_resolved = report_path.resolve()
    bundle_resolved = bundle_dir.resolve()
    if output_resolved == report_resolved:
        raise ValueError("Release output must not overlap build_report.json")
    if output_resolved == bundle_resolved or bundle_resolved in output_resolved.parents:
        raise ValueError("Release output must not be created inside the input bundle")
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"Refusing to overwrite existing release output: {output}")

    output.parent.mkdir(parents=True, exist_ok=True)

    entries = [bundle_dir, *sorted(bundle_dir.rglob("*"))]
    with tempfile.NamedTemporaryFile(
        prefix=f".{output.name}.", suffix=".tmp", dir=output.parent, delete=False
    ) as temporary:
        temporary_path = Path(temporary.name)

    try:
        with temporary_path.open("wb") as raw_output:
            with gzip.GzipFile(fileobj=raw_output, mode="wb", filename="", mtime=0) as gzip_output:
                with tarfile.open(
                    fileobj=gzip_output,
                    mode="w",
                    format=tarfile.GNU_FORMAT,
                ) as archive:
                    report_info = _tar_info(report_path, "build_report.json")
                    with report_path.open("rb") as report_file:
                        archive.addfile(report_info, report_file)

                    for path in entries:
                        arcname = path.relative_to(dist_dir).as_posix()
                        info = _tar_info(path, arcname)
                        if path.is_dir():
                            archive.addfile(info)
                        else:
                            with path.open("rb") as source_file:
                                archive.addfile(info, source_file)

        # A hard-link publish is atomic within this directory and fails if a
        # competing process creates the versioned output first.
        os.link(temporary_path, output)
    finally:
        temporary_path.unlink(missing_ok=True)

    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist", type=Path, default=Path("dist"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    output = create_release_archive(args.dist, args.output)
    archive_sha256 = hashlib.sha256(output.read_bytes()).hexdigest()
    print(output)
    print(f"sha256={archive_sha256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
