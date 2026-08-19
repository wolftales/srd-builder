#!/usr/bin/env python3
"""Sync count/schema tables in docs + release_check.sh from dist/srd_5_1/meta.json.

ARCHITECTURE.md declares meta.json the authoritative source for item counts and
schema versions. This script makes that mechanical: each managed region is
bracketed by ``AUTO-SYNC:<region> START`` / ``AUTO-SYNC:<region> END`` sentinels,
and the renderer for that region regenerates the content between them from
``meta.json``.

Run without args to rewrite files in place. ``--check`` exits 1 on drift without
writing — wire that into CI / pre-commit.

Curated free-text columns (Description, Notes) live in the dicts at the top of
this file. Edit them here when you want the docs to say something different;
the counts/schemas always come from meta.json.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_META = REPO_ROOT / "dist" / "srd_5_1" / "meta.json"
DEFAULT_BUILD_REPORT = REPO_ROOT / "dist" / "build_report.json"

# ---------------------------------------------------------------------------
# Curated text — edit when you want the human-facing prose to change.
# Keys must match the dataset names in meta.json.datasets.
# ---------------------------------------------------------------------------

DATASET_DISPLAY_NAME: dict[str, str] = {
    "ability_scores": "Ability Scores",
    "classes": "Classes",
    "conditions": "Conditions",
    "damage_types": "Damage Types",
    "diseases": "Diseases",
    "equipment": "Equipment",
    "features": "Features",
    "lineages": "Lineages",
    "magic_items": "Magic Items",
    "monsters": "Monsters",
    "poisons": "Poisons",
    "rules": "Rules",
    "skills": "Skills",
    "spells": "Spells",
    "tables": "Tables",
    "weapon_properties": "Weapon Properties",
}

DATASET_DESCRIPTION: dict[str, str] = {
    "ability_scores": "Atomic reference: STR/DEX/CON/INT/WIS/CHA",
    "classes": "Character classes with progression",
    "conditions": "Status conditions (poisoned, stunned, etc.)",
    "damage_types": "Atomic reference: damage type vocabulary",
    "diseases": "Cackle Fever, Sewer Plague, Sight Rot",
    "equipment": "Weapons, armor, adventuring gear",
    "features": "Class features and lineage traits",
    "lineages": "Races/lineages with traits",
    "magic_items": "Magic items with descriptions",
    "monsters": "Monsters, creatures, and NPCs",
    "poisons": "Poison gear entries + descriptions",
    "rules": "Core mechanics from 7 chapters",
    "skills": "Atomic reference: skill vocabulary",
    "spells": "Spell list with effects, components, casting",
    "tables": "Reference tables (equipment, expenses, services, madness)",
    "weapon_properties": "Atomic reference: weapon property vocabulary",
}

DATASET_NOTE: dict[str, str] = {
    "monsters": "Pages 261\u2013394; 27 fields, 100% required coverage",
    "spells": "Cantrip through 9th, all 8 schools",
    "equipment": "Weapons, armor, adventuring gear (11 weapon properties)",
    "features": "Class features and lineage traits",
    "magic_items": "Magic items with descriptions",
    "rules": "7 chapters of core mechanics",
    "tables": "Equipment, expenses, services, madness, etc.",
    "skills": "Atomic reference",
    "conditions": "Status conditions",
    "poisons": "Poison gear + descriptions",
    "damage_types": "Atomic reference",
    "lineages": "9 base + 4 subraces",
    "classes": "Full progression tables (levels 1\u201320)",
    "weapon_properties": "Atomic reference",
    "ability_scores": "STR/DEX/CON/INT/WIS/CHA",
    "diseases": "Cackle Fever, Sewer Plague, Sight Rot",
}

SCHEMA_FOR_DATASET: dict[str, str] = {
    "ability_scores": "ability_score",
    "classes": "class",
    "conditions": "condition",
    "damage_types": "damage_type",
    "diseases": "disease",
    "equipment": "equipment",
    "features": "features",
    "lineages": "lineage",
    "magic_items": "magic_item",
    "monsters": "monster",
    "poisons": "poison",
    "rules": "rule",
    "skills": "skill",
    "spells": "spell",
    "tables": "table",
    "weapon_properties": "weapon_property",
}

PRIMARY_NAMESPACE: dict[str, str] = {
    "ability_scores": "`ability:`",
    "classes": "`class:`",
    "conditions": "`condition:`",
    "damage_types": "`damage:`",
    "diseases": "`disease:`",
    "equipment": "`item:`",
    "features": "`feature:`",
    "lineages": "`lineage:`",
    "magic_items": "`magic_item:`",
    "monsters": "`monster:`, `creature:`, `npc:`",
    "poisons": "`poison:`",
    "rules": "`rule:`",
    "skills": "`skill:`",
    "spells": "`spell:`",
    "tables": "`table:`",
    "weapon_properties": "`weapon_property:`",
}

# ---------------------------------------------------------------------------
# Meta loading
# ---------------------------------------------------------------------------


def load_meta(path: Path) -> dict:
    if not path.exists():
        sys.exit(f"error: {path} not found. Run `make bundle` first so meta.json exists.")
    return json.loads(path.read_text())


def load_builder_version(path: Path) -> str:
    if not path.exists():
        sys.exit(f"error: {path} not found. Run `make bundle` first.")
    report = json.loads(path.read_text())
    return report["builder_version"]


def schema_for(meta: dict, dataset: str) -> str:
    return meta["schemas"][SCHEMA_FOR_DATASET[dataset]]


def total_items(meta: dict) -> int:
    return sum(entry["count"] for entry in meta["datasets"].values())


def dataset_count(meta: dict, dataset: str) -> int:
    return meta["datasets"][dataset]["count"]


def all_datasets(meta: dict) -> list[str]:
    return sorted(meta["datasets"].keys())


def datasets_by_count_desc(meta: dict) -> list[str]:
    return sorted(
        meta["datasets"].keys(),
        key=lambda d: (-meta["datasets"][d]["count"], d),
    )


# ---------------------------------------------------------------------------
# Renderers — each returns the content (without sentinel lines).
# Markdown renderers return content suitable for embedding between
# ``<!-- AUTO-SYNC:... START -->`` and ``<!-- AUTO-SYNC:... END -->``.
# Shell renderers return content suitable for embedding between
# ``# AUTO-SYNC:... START`` and ``# AUTO-SYNC:... END``.
# ---------------------------------------------------------------------------


def render_readme_totals(meta: dict) -> str:
    return (
        f"Latest build: **{total_items(meta):,} items across "
        f"{len(meta['datasets'])} datasets** (counts and schema versions "
        f"are written to\n"
        f"`dist/srd_5_1/meta.json` on every build)."
    )


def render_readme_dataset_table(meta: dict) -> str:
    lines = [
        "| Dataset | Count | Schema |",
        "|---|---:|---|",
    ]
    for dataset in datasets_by_count_desc(meta):
        lines.append(
            f"| {DATASET_DISPLAY_NAME[dataset]} | "
            f"{dataset_count(meta, dataset)} | "
            f"{schema_for(meta, dataset)} |"
        )
    return "\n".join(lines)


def render_readme_bundle_tree(meta: dict) -> str:
    name_width = max(len(f"{d}.json") for d in meta["datasets"]) + 1
    body_lines = [
        f"├── {f'{d}.json':<{name_width}} # {dataset_count(meta, d)}" for d in all_datasets(meta)
    ]
    return "\n".join(
        [
            "```",
            "dist/",
            "├── build_report.json       # Adjacent build provenance; not part of deterministic bundle",
            "├── data_quality_report.json # Adjacent release-audit report",
            "└── srd_5_1/",
            *[f"    {line}" for line in body_lines],
            "    ├── index.json             # Cross-dataset lookup + terminology migration maps",
            "    ├── meta.json              # Versions, license, dataset and schema manifests",
            "    ├── README.md              # Auto-generated consumer-facing README",
            "    ├── schemas/               # 16 record schemas + exemplars; 2 envelope schemas",
            "    └── docs/                  # COMPATIBILITY, DATA_DICTIONARY, SCHEMAS",
            "```",
        ]
    )


def render_readme_schema_range(meta: dict) -> str:
    versions = sorted(
        meta["schemas"].values(), key=lambda version: tuple(map(int, version.split(".")))
    )
    return f"(currently `{versions[0]}`\u2013`{versions[-1]}`). Schema versions are written into `dist/srd_5_1/meta.json`"


def render_architecture_version(meta: dict) -> str:
    return f"**Version:** v{meta['_builder_version']}"


def render_architecture_total_line(meta: dict) -> str:
    return (
        f"SRD-Builder extracts structured JSON datasets from the SRD 5.1 PDF. "
        f"The v{meta['_builder_version']} build ships "
        f"**{len(meta['datasets'])} datasets** containing "
        f"**{total_items(meta):,} items**:"
    )


def render_architecture_overview_table(meta: dict) -> str:
    lines = [
        "| File | Count | Schema | Description |",
        "|------|------:|--------|-------------|",
    ]
    for dataset in all_datasets(meta):
        filename = f"`{dataset}.json`"
        lines.append(
            f"| {filename} | "
            f"{dataset_count(meta, dataset)} | "
            f"v{schema_for(meta, dataset)} | "
            f"{DATASET_DESCRIPTION[dataset]} |"
        )
    return "\n".join(lines)


def render_architecture_stats_table(meta: dict) -> str:
    lines = [
        "| Dataset | Count | Notes |",
        "|---------|------:|-------|",
    ]
    for dataset in datasets_by_count_desc(meta):
        lines.append(f"| {dataset} | {dataset_count(meta, dataset)} | {DATASET_NOTE[dataset]} |")
    lines.append(f"| **Total** | **{total_items(meta):,}** | |")
    return "\n".join(lines)


def render_architecture_stats_header(meta: dict) -> str:
    return f"### Dataset Statistics (v{meta['_builder_version']})"


def render_integration_bundle_header(meta: dict) -> str:
    return f"## Bundle Layout (v{meta['_builder_version']})"


def render_integration_bundle_tree(meta: dict) -> str:
    name_width = max(len(f"{d}.json") for d in meta["datasets"]) + 5
    body_lines = [
        f"├── {f'{d}.json':<{name_width}}# "
        f"{dataset_count(meta, d):<5} (schema v{schema_for(meta, d)})"
        for d in all_datasets(meta)
    ]
    return "\n".join(
        [
            "```",
            "dist/",
            "├── build_report.json           # Adjacent, non-deterministic build report",
            "├── data_quality_report.json    # Adjacent release-audit report",
            "└── srd_5_1/                    # Byte-deterministic consumer bundle",
            "    ├── README.md               # Generated from meta.json",
            "    ├── meta.json               # Dataset + schema manifests",
            "    ├── index.json              # Cross-dataset lookup maps",
            *[f"    {line}" for line in body_lines],
            "    ├── schemas/                # Record/envelope schemas + exemplars",
            "    └── docs/                   # COMPATIBILITY, DATA_DICTIONARY, SCHEMAS",
            "```",
        ]
    )


def render_integration_totals(meta: dict) -> str:
    return f"**Totals shipped:** {len(meta['datasets'])} datasets, {total_items(meta):,} items."


def render_schemas_wrapper_example(meta: dict) -> str:
    return "\n".join(
        [
            "```json",
            "{",
            '  "_meta": {',
            '    "source": "SRD_CC_v5.1",',
            '    "ruleset_version": "5.1",',
            '    "game_system": "dnd5e",',
            f'    "schema_version": "{schema_for(meta, "spells")}",',
            '    "dataset": "spells",',
            '    "source_pages": "114-193",',
            '    "description": "Spell descriptions",',
            '    "pdf_sha256": "<64 lowercase hex characters>",',
            '    "item_count": 319,',
            '    "extraction_warnings": []',
            "  },",
            '  "items": []',
            "}",
            "```",
        ]
    )


def _schema_document_version(filename: str) -> str:
    schema_path = REPO_ROOT / "schemas" / filename
    return json.loads(schema_path.read_text())["version"]


def render_schemas_current_table(meta: dict) -> str:
    lines = [
        "| Dataset | Record schema | Version | Primary namespace |",
        "| --- | --- | ---: | --- |",
    ]
    for dataset in all_datasets(meta):
        schema_name = SCHEMA_FOR_DATASET[dataset]
        lines.append(
            f"| `{dataset}.json` | `{schema_name}.schema.json` | "
            f"{schema_for(meta, dataset)} | {PRIMARY_NAMESPACE[dataset]} |"
        )
    lines.extend(
        [
            "",
            f"Envelope schemas are `meta.schema.json` {_schema_document_version('meta.schema.json')} and",
            f"`build_report.schema.json` {_schema_document_version('build_report.schema.json')}. Producer/run identity appears only in the",
            "adjacent build report; `meta.json` and dataset wrappers remain independent of",
            "the producer release number.",
        ]
    )
    return "\n".join(lines)


def render_release_check_expected(meta: dict) -> str:
    datasets = all_datasets(meta)
    lines = ["EXPECTED_FILES=("]
    for dataset in datasets:
        lines.append(f'  "{dataset}.json"')
    lines.append(")")
    lines.append("EXPECTED_COUNTS=(")
    for dataset in datasets:
        lines.append(f"  {dataset_count(meta, dataset)}")
    lines.append(")")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Sentinel-driven replacement
# ---------------------------------------------------------------------------

# Each managed region: (file relative to repo root, sentinel name, renderer)
# Sentinel syntax is inferred from file extension: .md -> HTML comments,
# .sh / .py -> shell-style ``# ...`` comments.

Region = tuple[str, str, Callable[[dict], str]]

REGIONS: list[Region] = [
    ("README.md", "readme:totals-prefix", render_readme_totals),
    ("README.md", "readme:dataset-table", render_readme_dataset_table),
    ("README.md", "readme:bundle-tree", render_readme_bundle_tree),
    ("README.md", "readme:schema-range", render_readme_schema_range),
    ("docs/ARCHITECTURE.md", "arch:version", render_architecture_version),
    ("docs/ARCHITECTURE.md", "arch:total-line", render_architecture_total_line),
    ("docs/ARCHITECTURE.md", "arch:overview-table", render_architecture_overview_table),
    ("docs/ARCHITECTURE.md", "arch:stats-header", render_architecture_stats_header),
    ("docs/ARCHITECTURE.md", "arch:stats-table", render_architecture_stats_table),
    ("docs/INTEGRATION.md", "int:bundle-header", render_integration_bundle_header),
    ("docs/INTEGRATION.md", "int:bundle-tree", render_integration_bundle_tree),
    ("docs/INTEGRATION.md", "int:totals", render_integration_totals),
    ("docs/SCHEMAS.md", "schemas:wrapper-example", render_schemas_wrapper_example),
    ("docs/SCHEMAS.md", "schemas:current-table", render_schemas_current_table),
    ("scripts/release_check.sh", "check:expected", render_release_check_expected),
]


def _sentinel_pair(file_path: Path, region: str) -> tuple[str, str]:
    suffix = file_path.suffix
    if suffix == ".md":
        return (
            f"<!-- AUTO-SYNC:{region} START -->",
            f"<!-- AUTO-SYNC:{region} END -->",
        )
    if suffix in (".sh", ".py", ".bash", ".zsh", ".yaml", ".yml", ".toml"):
        return (f"# AUTO-SYNC:{region} START", f"# AUTO-SYNC:{region} END")
    raise ValueError(f"unknown comment style for {file_path}")


def _replace_region(text: str, start: str, end: str, new_content: str) -> str:
    pattern = re.compile(
        r"^(?P<indent>[ \t]*)" + re.escape(start) + r"\n.*?\n[ \t]*" + re.escape(end),
        re.DOTALL | re.MULTILINE,
    )

    def _repl(match: re.Match[str]) -> str:
        indent = match.group("indent")
        if indent:
            body = "\n".join((indent + line) if line else "" for line in new_content.split("\n"))
        else:
            body = new_content
        return f"{indent}{start}\n{body}\n{indent}{end}"

    return pattern.sub(_repl, text, count=1)


def _find_region(text: str, start: str, end: str) -> bool:
    return start in text and end in text


def sync_file(path: Path, regions: list[Region], meta: dict) -> tuple[bool, list[str]]:
    """Apply every region for ``path``. Return ``(changed, problems)``."""
    original = path.read_text()
    updated = original
    problems: list[str] = []
    for _, region_name, renderer in regions:
        start, end = _sentinel_pair(path, region_name)
        if not _find_region(updated, start, end):
            problems.append(f"{path}: sentinels for '{region_name}' not found")
            continue
        new_content = renderer(meta)
        updated = _replace_region(updated, start, end, new_content)
    if updated != original:
        path.write_text(updated)
        return True, problems
    return False, problems


def check_file(path: Path, regions: list[Region], meta: dict) -> tuple[bool, list[str]]:
    """Return ``(drift, problems)`` without writing."""
    original = path.read_text()
    updated = original
    problems: list[str] = []
    for _, region_name, renderer in regions:
        start, end = _sentinel_pair(path, region_name)
        if not _find_region(updated, start, end):
            problems.append(f"{path}: sentinels for '{region_name}' not found")
            continue
        updated = _replace_region(updated, start, end, renderer(meta))
    return updated != original, problems


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync count/schema tables from meta.json.")
    parser.add_argument(
        "--meta",
        type=Path,
        default=DEFAULT_META,
        help=f"Path to meta.json (default: {DEFAULT_META.relative_to(REPO_ROOT)})",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if any managed region is out of sync; do not write.",
    )
    parser.add_argument(
        "--build-report",
        type=Path,
        default=DEFAULT_BUILD_REPORT,
        help="Path to the adjacent build_report.json used for producer version labels.",
    )
    args = parser.parse_args()

    meta = load_meta(args.meta)
    meta["_builder_version"] = load_builder_version(args.build_report)

    # Group regions by file so we open each file once.
    by_file: dict[str, list[Region]] = {}
    for region in REGIONS:
        by_file.setdefault(region[0], []).append(region)

    any_drift = False
    any_problem = False
    for rel_path, regions in by_file.items():
        path = REPO_ROOT / rel_path
        if not path.exists():
            print(f"skip: {rel_path} not found", file=sys.stderr)
            any_problem = True
            continue
        if args.check:
            drift, problems = check_file(path, regions, meta)
            for p in problems:
                print(p, file=sys.stderr)
                any_problem = True
            if drift:
                print(f"drift: {rel_path}", file=sys.stderr)
                any_drift = True
        else:
            changed, problems = sync_file(path, regions, meta)
            for p in problems:
                print(p, file=sys.stderr)
                any_problem = True
            if changed:
                print(f"rewrote: {rel_path}")

    if args.check and (any_drift or any_problem):
        print(
            "\nDocs are out of sync with meta.json. "
            "Run `python scripts/sync_doc_tables.py` to fix.",
            file=sys.stderr,
        )
        sys.exit(1)
    if any_problem:
        sys.exit(1)


if __name__ == "__main__":
    main()
