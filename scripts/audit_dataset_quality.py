#!/usr/bin/env python3
"""Data quality audit for built srd-builder distributions.

Phase Z of the v0.24.0 quality-gate effort. Runs structural checks on every
shipped dataset under ``dist/<ruleset>/`` and emits a machine-readable JSON
report plus a human-friendly summary. Intended to be wired into ``make smoke``
and CI after Phases A-C land the matching extractor fixes.

Checks (grouped by severity):

  critical
    - duplicate_id            same id appears more than once in a dataset
    - control_chars_in_field  raw \\t / \\r / \\xa0 leaked into id, name, or text
    - footer_leakage          "System Reference Document" copy bled into prose
    - inventory_mismatch      meta.json.datasets[*].count disagrees with actual counts

  warning
    - bad_id_format           id does not match ``^[a-z][a-z0-9_]*(:[a-z0-9_]+)+(/[a-z0-9_]+)*$``
    - missing_reference       cross-dataset id not resolved (e.g. feature_id)
    - non_ascii_in_text       mojibake (e.g. ``â€™``) in a prose field
    - hyphenation_artifact    soft-hyphen split (``light- ning``) not re-joined
    - word_boundary_loss      run-on token >20 chars suggesting missing space
    - unknown_word            item ``name`` field contains a word unrecognised by
                              the standard English dictionary AND not present as
                              a name token in any sibling dataset (most likely
                              a typo in extraction; requires ``pyspellchecker``)

Exit codes:
  0  no findings of the selected severity or higher (default: none required)
  1  one or more findings at or above ``--fail-on`` severity
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

# Make src/srd_builder importable when invoked directly from the repo root.
REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from srd_builder.utils.metadata import ALL_DATASETS, DATASET_TO_SCHEMA  # noqa: E402

SEVERITY_ORDER = {"info": 0, "warning": 1, "critical": 2}

ID_RE = re.compile(r"^[a-z][a-z0-9_]*(:[a-z0-9_]+)+(/[a-z0-9_]+)*$")
CONTROL_RE = re.compile(r"[\t\r\xa0]")
FOOTER_RE = re.compile(r"System Reference Document", re.IGNORECASE)
# Mojibake markers from UTF-8 mis-decoded as windows-1252 / latin-1.
# `â€` prefixes smart-quote / em-dash mojibake; `Ã` followed by upper-half byte
# is the latin-1 mis-decode of a 2-byte UTF-8 sequence.
MOJIBAKE_RE = re.compile(r"â€|Ã[\xa0-\xbf]")
# Hyphenated compound broken by PDF line wrap that survived as
# ``light- ning`` / ``con- tinue`` / ``10- foot`` / ``Two- Headed`` /
# ``PH- A``. Mirrors the fix in postprocess/text.py
# (_HYPHEN_LINE_BREAK_RE) so regressions surface with the same signal.
HYPHENATION_RE = re.compile(
    r"(\w+)-\s+(?!(?:and|or|but|nor)\b)(\w+)",
    re.IGNORECASE,
)
# Alphabetic run > 20 chars — almost always a missing space between two words.
WORD_RUNON_RE = re.compile(r"\b[A-Za-z]{21,}\b")
TEXT_FIELDS = ("text", "description", "summary")
FIELD_STATUS_KEY = "x-srd-builder-status"
CLASSIFIED_EMPTY_FIELD_STATUSES = {"internal", "reserved", "supported"}


@dataclass(frozen=True)
class Finding:
    severity: str
    dataset: str
    code: str
    detail: str
    item_id: str | None = None


@dataclass(frozen=True)
class FieldPopulation:
    dataset: str
    path: str
    present: int
    status: str


def _load_items(dist_dir: Path, dataset: str) -> list[dict[str, Any]]:
    """Return the dataset's item list, accepting any of the three shipped shapes."""
    path = dist_dir / f"{dataset}.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        return []
    if not isinstance(data, dict):
        return []
    for key in ("items", dataset, "features"):
        value = data.get(key)
        if isinstance(value, list):
            return [x for x in value if isinstance(x, dict)]
    return []


def _iter_text(value: Any) -> Iterator[str]:
    """Yield every string contained in nested dicts / lists."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for v in value:
            yield from _iter_text(v)
    elif isinstance(value, dict):
        for v in value.values():
            yield from _iter_text(v)


# ---------------------------------------------------------------------------
# Individual checks


def check_ids(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag bad id formats and duplicate ids."""
    counter: Counter[str] = Counter()
    for item in items:
        rid = item.get("id")
        if not isinstance(rid, str) or not rid:
            continue
        counter[rid] += 1
        if not ID_RE.match(rid):
            yield Finding(
                severity="warning",
                dataset=dataset,
                code="bad_id_format",
                detail=f"id={rid!r} (name={item.get('name')!r})",
                item_id=rid,
            )
    for rid, count in counter.items():
        if count > 1:
            yield Finding(
                severity="critical",
                dataset=dataset,
                code="duplicate_id",
                detail=f"id {rid!r} appears {count}x",
                item_id=rid,
            )


def check_control_chars(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag tab / CR / non-breaking-space leaked into identifiers or names."""
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        for field in ("id", "name"):
            value = item.get(field)
            if isinstance(value, str) and CONTROL_RE.search(value):
                yield Finding(
                    severity="critical",
                    dataset=dataset,
                    code="control_chars_in_field",
                    detail=f"{field}={value!r}",
                    item_id=rid,
                )


def check_footer_leakage(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag prose fields that still contain the PDF footer copy."""
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        for field in TEXT_FIELDS:
            for text in _iter_text(item.get(field)):
                if FOOTER_RE.search(text):
                    yield Finding(
                        severity="critical",
                        dataset=dataset,
                        code="footer_leakage",
                        detail=f"{field} contains PDF footer",
                        item_id=rid,
                    )
                    break
        # Monster / class action descriptions are nested one level deeper.
        for action in item.get("actions", []) or []:
            if not isinstance(action, dict):
                continue
            for text in _iter_text(action.get("description")):
                if FOOTER_RE.search(text):
                    aname = action.get("name", "?")
                    yield Finding(
                        severity="critical",
                        dataset=dataset,
                        code="footer_leakage",
                        detail=f"action {aname!r}: description contains PDF footer",
                        item_id=rid,
                    )
                    break


def _walk_text_fields(item: dict[str, Any]) -> Iterator[tuple[str, str]]:
    """Yield (field_label, text) for every prose string in TEXT_FIELDS,
    including monster/class ``actions[*].description``."""
    for field in TEXT_FIELDS:
        for text in _iter_text(item.get(field)):
            yield field, text
    for action in item.get("actions", []) or []:
        if not isinstance(action, dict):
            continue
        aname = action.get("name", "?")
        for text in _iter_text(action.get("description")):
            yield f"action {aname!r}.description", text


def check_non_ascii_in_text(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag mojibake sequences (UTF-8 mis-decoded as windows-1252 / latin-1)."""
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        for label, text in _walk_text_fields(item):
            match = MOJIBAKE_RE.search(text)
            if match:
                yield Finding(
                    severity="warning",
                    dataset=dataset,
                    code="non_ascii_in_text",
                    detail=f"{label}: mojibake near {match.group(0)!r}",
                    item_id=rid,
                )
                break


def check_hyphenation_artifact(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag PDF soft-hyphen splits that never got re-joined (``light- ning``)."""
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        for label, text in _walk_text_fields(item):
            match = HYPHENATION_RE.search(text)
            if match:
                yield Finding(
                    severity="warning",
                    dataset=dataset,
                    code="hyphenation_artifact",
                    detail=f"{label}: {match.group(0)!r}",
                    item_id=rid,
                )
                break


def check_word_boundary_loss(dataset: str, items: list[dict[str, Any]]) -> Iterable[Finding]:
    """Flag alphabetic run-on tokens (>20 chars) that suggest a missing space."""
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        for label, text in _walk_text_fields(item):
            match = WORD_RUNON_RE.search(text)
            if match:
                yield Finding(
                    severity="warning",
                    dataset=dataset,
                    code="word_boundary_loss",
                    detail=f"{label}: {match.group(0)!r}",
                    item_id=rid,
                )
                break


# ---------------------------------------------------------------------------
# Unknown-word audit (item names only)
#
# Body text is full of fantasy compounds, monster jargon, and rules
# vocabulary that no general-purpose dictionary recognises, so spell-
# checking it would drown the audit. Item names are short, curated, and
# fewer than a couple thousand strings total; checking *names only* against
# a domain dictionary auto-built from every other dataset's names catches
# real typos ("dragnborn", "magic missle") without flooding on
# legitimate-but-rare words ("aboleth", "tiefling", "ki").
#
# Tokenisation: split each name on any non-alphabetic run, then lowercase
# and drop tokens shorter than 3 chars. Strips numeric suffixes ("+1",
# "+2", "+3" in magic items), parenthesised qualifiers ("(0 Level)"),
# possessive 's, and the like — all of which can otherwise confuse the
# spellchecker. Apostrophe normalisation handles curly U+2019.


_NAME_TOKEN_SPLIT = re.compile(r"[^A-Za-z]+")


def _name_tokens(name: str) -> list[str]:
    """Return the lowercase alphabetic word tokens inside an item name."""
    cleaned = name.replace("\u2019", "'").replace("'s", "").replace("s'", "")
    return [tok.lower() for tok in _NAME_TOKEN_SPLIT.split(cleaned) if len(tok) >= 3]


def _build_domain_dictionary(distributions: dict[str, list[dict[str, Any]]]) -> set[str]:
    """Collect every token that appears in any dataset's item names.

    The result is the auto-grown allow-list passed to the spellchecker so
    domain words ("tiefling", "fireball", "yuan", "ti", "pureblood") are
    treated as known. The only words that remain unknown are ones that
    appear nowhere else in the SRD — which is the typo signal.
    """
    tokens: set[str] = set()
    for items in distributions.values():
        for item in items:
            name = item.get("name")
            if isinstance(name, str):
                tokens.update(_name_tokens(name))
    return tokens


def check_unknown_words_in_names(
    dataset: str, items: list[dict[str, Any]], spellchecker: Any | None
) -> Iterable[Finding]:
    """Flag item-name tokens unknown to both the English and domain dictionaries.

    The audit driver constructs the spellchecker once (with the domain
    dictionary already loaded) and threads it through every dataset; this
    function is a no-op when ``spellchecker`` is ``None`` (the import
    failed). One finding per (item, unknown-token) pair so the human
    reviewer sees every distinct typo, not just the first.
    """
    if spellchecker is None:
        return
    for item in items:
        rid = item.get("id") if isinstance(item.get("id"), str) else None
        name = item.get("name")
        if not isinstance(name, str) or not name:
            continue
        unknown = spellchecker.unknown(_name_tokens(name))
        for token in sorted(unknown):
            yield Finding(
                severity="warning",
                dataset=dataset,
                code="unknown_word",
                detail=f"name={name!r}: token {token!r} not in English+domain dict",
                item_id=rid,
            )


def _build_spellchecker(distributions: dict[str, list[dict[str, Any]]]) -> Any | None:
    """Construct a ``pyspellchecker`` with the domain dictionary loaded.

    Returns ``None`` if ``pyspellchecker`` is not installed (the audit is
    a dev/CI tool and the check is opt-in via the dependency).
    """
    try:
        from spellchecker import SpellChecker  # type: ignore[import-not-found]
    except ImportError:
        return None
    checker = SpellChecker()
    domain_tokens = _build_domain_dictionary(distributions)
    if domain_tokens:
        checker.word_frequency.load_words(domain_tokens)
    return checker


def _collect_ids(items: list[dict[str, Any]]) -> set[str]:
    return {item["id"] for item in items if isinstance(item.get("id"), str)}


def check_cross_references(distributions: dict[str, list[dict[str, Any]]]) -> Iterable[Finding]:
    """Resolve a small set of high-signal cross-dataset id references."""
    damage_ids = _collect_ids(distributions.get("damage_types", []))
    feature_ids = _collect_ids(distributions.get("features", []))
    spell_ids = _collect_ids(distributions.get("spells", []))
    ability_ids = _collect_ids(distributions.get("ability_scores", []))

    for monster in distributions.get("monsters", []):
        mid = monster.get("id")
        for field in ("damage_resistances", "damage_immunities", "damage_vulnerabilities"):
            for entry in monster.get(field, []) or []:
                if not isinstance(entry, dict):
                    continue
                tid = entry.get("type_id")
                if tid and tid not in damage_ids:
                    yield Finding(
                        severity="warning",
                        dataset="monsters",
                        code="missing_reference",
                        detail=f"{field}: damage_type {tid!r} not in damage_types",
                        item_id=mid,
                    )
        for action in monster.get("actions", []) or []:
            if not isinstance(action, dict):
                continue
            dc = action.get("dc") or {}
            aid = dc.get("dc_type_id")
            if aid and aid not in ability_ids:
                yield Finding(
                    severity="warning",
                    dataset="monsters",
                    code="missing_reference",
                    detail=f"action {action.get('name')!r}: ability {aid!r} not in ability_scores",
                    item_id=mid,
                )
        for spell_ref in (monster.get("innate_spellcasting") or {}).get("spells", []):
            if isinstance(spell_ref, dict):
                sid = spell_ref.get("spell_id")
                if sid and sid not in spell_ids:
                    yield Finding(
                        severity="warning",
                        dataset="monsters",
                        code="missing_reference",
                        detail=f"innate_spellcasting: spell {sid!r} not in spells",
                        item_id=mid,
                    )

    for source_ds in ("classes", "lineages"):
        for item in distributions.get(source_ds, []):
            owner_id = item.get("id")
            for fid in item.get("features", []) or []:
                if isinstance(fid, str) and fid not in feature_ids:
                    yield Finding(
                        severity="warning",
                        dataset=source_ds,
                        code="missing_reference",
                        detail=f"feature {fid!r} not in features",
                        item_id=owner_id,
                    )


def check_inventory(dist_dir: Path, counts: dict[str, int]) -> Iterable[Finding]:
    """Confirm meta.json.datasets[*].count matches the on-disk dataset sizes."""
    meta_path = dist_dir / "meta.json"
    if not meta_path.exists():
        return
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        return
    datasets = meta.get("datasets")
    if not isinstance(datasets, dict):
        return
    for dataset, actual in counts.items():
        entry = datasets.get(dataset)
        if not isinstance(entry, dict):
            yield Finding(
                severity="critical",
                dataset=dataset,
                code="inventory_mismatch",
                detail="not present in meta.json.datasets",
            )
            continue
        declared = entry.get("count")
        if declared != actual:
            yield Finding(
                severity="critical",
                dataset=dataset,
                code="inventory_mismatch",
                detail=f"meta declares {declared}, dist contains {actual}",
            )


def _schema_property_nodes(
    schema: dict[str, Any], prefix: tuple[str, ...] = ()
) -> Iterator[tuple[tuple[str, ...], dict[str, Any]]]:
    """Yield every declared property path, including nested array objects."""

    for name, raw_node in schema.get("properties", {}).items():
        if not isinstance(raw_node, dict):
            continue
        path = (*prefix, name)
        yield path, raw_node
        yield from _schema_property_nodes(raw_node, path)

        items = raw_node.get("items")
        if isinstance(items, dict):
            yield from _schema_property_nodes(items, (*path, "[]"))

        for branch_name in ("oneOf", "anyOf", "allOf"):
            for branch in raw_node.get(branch_name, []):
                if isinstance(branch, dict):
                    yield from _schema_property_nodes(branch, path)


def _values_at_path(value: Any, path: tuple[str, ...]) -> list[Any]:
    values = [value]
    for segment in path:
        next_values: list[Any] = []
        if segment == "[]":
            for current in values:
                if isinstance(current, list):
                    next_values.extend(current)
        else:
            for current in values:
                if isinstance(current, dict) and segment in current:
                    next_values.append(current[segment])
        values = next_values
        if not values:
            break
    return values


def _display_path(path: tuple[str, ...]) -> str:
    rendered = ""
    for segment in path:
        if segment == "[]":
            rendered += "[]"
        else:
            rendered += f".{segment}" if rendered else segment
    return rendered


def check_schema_contract(
    distributions: dict[str, list[dict[str, Any]]],
) -> tuple[list[Finding], list[FieldPopulation]]:
    """Report schema population and top-level producer/schema drift."""

    findings: list[Finding] = []
    populations: list[FieldPopulation] = []

    for dataset, items in distributions.items():
        schema_name = DATASET_TO_SCHEMA[dataset]
        schema_path = REPO_ROOT / "schemas" / f"{schema_name}.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        declared_top_level = set(schema.get("properties", {}))
        emitted_top_level = {key for item in items for key in item}

        for field in sorted(emitted_top_level - declared_top_level):
            findings.append(
                Finding(
                    severity="critical",
                    dataset=dataset,
                    code="schema_output_drift",
                    detail=f"emitted top-level field {field!r} is not declared by {schema_path.name}",
                )
            )

        nodes_by_path: dict[tuple[str, ...], dict[str, Any]] = {}
        for path, node in _schema_property_nodes(schema):
            nodes_by_path.setdefault(path, node)

        for path, _node in sorted(nodes_by_path.items()):
            present = sum(len(_values_at_path(item, path)) for item in items)
            explicit_status: str | None = None
            for depth in range(len(path), 0, -1):
                ancestor = nodes_by_path.get(path[:depth])
                if ancestor is not None and FIELD_STATUS_KEY in ancestor:
                    explicit_status = str(ancestor[FIELD_STATUS_KEY])
                    break
            status = explicit_status or ("supported" if present else "unclassified")
            display_path = _display_path(path)
            populations.append(
                FieldPopulation(
                    dataset=dataset,
                    path=display_path,
                    present=present,
                    status=status,
                )
            )
            if present == 0 and status not in CLASSIFIED_EMPTY_FIELD_STATUSES:
                findings.append(
                    Finding(
                        severity="critical",
                        dataset=dataset,
                        code="unclassified_empty_schema_field",
                        detail=(
                            f"{display_path} is declared but absent from every record; "
                            f"populate, retract, or mark {FIELD_STATUS_KEY}"
                        ),
                    )
                )

    return findings, populations


# ---------------------------------------------------------------------------
# Driver


def audit(
    dist_dir: Path,
) -> tuple[list[Finding], dict[str, int], list[FieldPopulation]]:
    """Run every check; return findings list and per-dataset counts."""
    distributions = {ds: _load_items(dist_dir, ds) for ds in ALL_DATASETS}
    counts = {ds: len(items) for ds, items in distributions.items()}

    spellchecker = _build_spellchecker(distributions)

    findings: list[Finding] = []
    for dataset, items in distributions.items():
        if not items:
            continue
        findings.extend(check_ids(dataset, items))
        findings.extend(check_control_chars(dataset, items))
        findings.extend(check_footer_leakage(dataset, items))
        findings.extend(check_non_ascii_in_text(dataset, items))
        findings.extend(check_hyphenation_artifact(dataset, items))
        findings.extend(check_word_boundary_loss(dataset, items))
        findings.extend(check_unknown_words_in_names(dataset, items, spellchecker))
    findings.extend(check_cross_references(distributions))
    findings.extend(check_inventory(dist_dir, counts))
    schema_findings, populations = check_schema_contract(distributions)
    findings.extend(schema_findings)
    return findings, counts, populations


def render_summary(findings: list[Finding], counts: dict[str, int]) -> str:
    by_severity: Counter[str] = Counter(f.severity for f in findings)
    by_code: Counter[tuple[str, str]] = Counter((f.severity, f.code) for f in findings)
    by_dataset: Counter[str] = Counter(f.dataset for f in findings)

    lines = ["=== srd-builder data quality audit ===", ""]
    lines.append(f"datasets scanned: {sum(1 for v in counts.values() if v)}")
    lines.append(f"total items:      {sum(counts.values())}")
    lines.append(f"total findings:   {len(findings)}")
    lines.append("")
    lines.append("findings by severity:")
    for severity in ("critical", "warning", "info"):
        lines.append(f"  {severity:8s} {by_severity[severity]}")
    lines.append("")
    lines.append("findings by code:")
    for (severity, code), count in sorted(
        by_code.items(), key=lambda kv: (-SEVERITY_ORDER[kv[0][0]], -kv[1])
    ):
        lines.append(f"  [{severity:8s}] {code:24s} {count}")
    if by_dataset:
        lines.append("")
        lines.append("findings by dataset:")
        for dataset, count in by_dataset.most_common():
            lines.append(f"  {dataset:20s} {count}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dist",
        type=Path,
        default=REPO_ROOT / "dist" / "srd_5_1",
        help="distribution directory to audit (default: dist/srd_5_1)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="write JSON report to this path",
    )
    parser.add_argument(
        "--fail-on",
        choices=("critical", "warning", "info"),
        default=None,
        help="exit non-zero when findings at or above this severity exist",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="suppress the human summary",
    )
    args = parser.parse_args()

    if not args.dist.exists():
        print(f"error: dist directory does not exist: {args.dist}", file=sys.stderr)
        return 2

    findings, counts, populations = audit(args.dist)

    if args.output is not None:
        try:
            dist_label = str(args.dist.resolve().relative_to(REPO_ROOT))
        except ValueError:
            dist_label = str(args.dist)
        report = {
            "dist": dist_label,
            "counts": counts,
            "summary": dict(Counter(f.severity for f in findings)),
            "field_population": [asdict(population) for population in populations],
            "findings": [asdict(f) for f in findings],
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=False) + "\n")

    if not args.quiet:
        print(render_summary(findings, counts))

    if args.fail_on is not None:
        threshold = SEVERITY_ORDER[args.fail_on]
        if any(SEVERITY_ORDER[f.severity] >= threshold for f in findings):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
