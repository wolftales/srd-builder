"""Deterministic fingerprints for complete bundle directory trees."""

from __future__ import annotations

import hashlib
from pathlib import Path


def bundle_tree_sha256(bundle_dir: Path) -> str:
    """Return a portable SHA-256 for the exact files in ``bundle_dir``.

    Files are sorted by POSIX relative path. Each contributes the UTF-8 path,
    a NUL separator, the lowercase SHA-256 of its bytes, and a newline. Empty
    directories and filesystem metadata are intentionally excluded.
    """
    if not bundle_dir.is_dir():
        raise NotADirectoryError(bundle_dir)

    paths = sorted(
        (path for path in bundle_dir.rglob("*") if path.is_file()),
        key=lambda path: path.relative_to(bundle_dir).as_posix(),
    )
    digest = hashlib.sha256()
    for path in paths:
        if path.is_symlink():
            raise ValueError(f"Bundle must not contain symbolic links: {path}")
        relative_path = path.relative_to(bundle_dir).as_posix()
        file_digest = hashlib.sha256(path.read_bytes()).hexdigest()
        digest.update(relative_path.encode("utf-8"))
        digest.update(b"\0")
        digest.update(file_digest.encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()
