# srd-builder

[![CI](https://github.com/wolftales/srd-builder/actions/workflows/ci.yml/badge.svg)](https://github.com/wolftales/srd-builder/actions/workflows/ci.yml)

A boring-by-design toolkit for rebuilding System Reference Document (SRD) rulebooks into
structured data. The repository focuses on reliable automation and validation pipelines so
you can reproduce datasets locally without shipping proprietary PDFs.

## Project scope

This project is a personal, reproducible SRD 5.1 builder. It is **not** a dataset mirror or a
promise of a universal RPG model. Broader document extraction and cross-ruleset research now
belong to the separate Scribe direction; this repository finishes and maintains the public SRD
5.1 producer contract.

## Getting started

```bash
git clone https://github.com/wolftales/srd-builder.git
cd srd-builder

# Create and activate a Python 3.14+ virtual environment
python3.14 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Editable install with dev extras
pip install -e ".[dev]"

# (Optional) Place the CC-BY SRD PDF at rulesets/srd_5_1/SRD_CC_v5.1.pdf
# to enable PDF-extracted datasets (monsters, spells, equipment, magic_items).

# Build the full bundle: data + schemas + docs + bundle README
make bundle
```

Output lands in [dist/srd_5_1/](dist/srd_5_1/). Use it from Python:

```python
import json
from pathlib import Path

monsters = json.loads(Path("dist/srd_5_1/monsters.json").read_text())
print(f"{len(monsters['items'])} monsters, schema {monsters['_meta']['schema_version']}")
```

A release-grade rebuild requires the source PDF. The `raw/` subdirectory under
`rulesets/srd_5_1/` is for build-generated `*_raw.json` intermediates, not the PDF itself.

See [Build & validate](#build--validate) below for variations (data-only build, smoke checks,
release verification).

## Datasets

<!-- AUTO-SYNC:readme:totals-prefix START -->
Latest build: **1,697 items across 16 datasets** (counts and schema versions are written to
`dist/srd_5_1/meta.json` on every build).
<!-- AUTO-SYNC:readme:totals-prefix END -->

<!-- AUTO-SYNC:readme:dataset-table START -->
| Dataset | Count | Schema |
|---|---:|---|
| Spells | 319 | 2.2.0 |
| Monsters | 317 | 2.3.0 |
| Equipment | 259 | 2.5.0 |
| Features | 245 | 4.1.0 |
| Magic Items | 240 | 3.1.0 |
| Rules | 168 | 3.4.0 |
| Tables | 44 | 3.2.0 |
| Skills | 18 | 1.0.0 |
| Conditions | 15 | 3.2.0 |
| Poisons | 14 | 3.0.0 |
| Damage Types | 13 | 1.2.0 |
| Lineages | 13 | 2.2.0 |
| Classes | 12 | 3.1.0 |
| Weapon Properties | 11 | 1.0.0 |
| Ability Scores | 6 | 1.0.0 |
| Diseases | 3 | 4.3.0 |
<!-- AUTO-SYNC:readme:dataset-table END -->

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full pipeline and schema-evolution
policy.

## Build & validate

**Build commands:**

```bash
make bundle             # Full bundle: data + schemas + docs + bundle README (default for releases)
make output             # Data-only: 16 JSON files + index.json + meta.json (faster, dev iteration)

# Or directly:
PYTHONPATH=src python -m srd_builder.build --ruleset srd_5_1 --out dist           # data only
PYTHONPATH=src python -m srd_builder.build --ruleset srd_5_1 --out dist --bundle  # full bundle
```

**Bundle output (`make bundle`):**

<!-- AUTO-SYNC:readme:bundle-tree START -->
```
dist/
├── build_report.json       # Adjacent build provenance; not part of deterministic bundle
├── data_quality_report.json # Adjacent release-audit report
└── srd_5_1/
    ├── ability_scores.json     # 6
    ├── classes.json            # 12
    ├── conditions.json         # 15
    ├── damage_types.json       # 13
    ├── diseases.json           # 3
    ├── equipment.json          # 259
    ├── features.json           # 245
    ├── lineages.json           # 13
    ├── magic_items.json        # 240
    ├── monsters.json           # 317
    ├── poisons.json            # 14
    ├── rules.json              # 168
    ├── skills.json             # 18
    ├── spells.json             # 319
    ├── tables.json             # 44
    ├── weapon_properties.json  # 11
    ├── index.json             # Cross-dataset lookup + terminology migration maps
    ├── meta.json              # Versions, license, dataset and schema manifests
    ├── README.md              # Auto-generated consumer-facing README
    ├── schemas/               # 16 record schemas + exemplars; 2 envelope schemas
    └── docs/                  # COMPATIBILITY, DATA_DICTIONARY, SCHEMAS
```
<!-- AUTO-SYNC:readme:bundle-tree END -->

`make output` produces the same JSON files but skips `schemas/`, `docs/`, the bundle README,
and the schema exemplars.

**Pipeline (per-dataset):**

1. **Extract** — `src/srd_builder/extract/` hosts both layers: the config-driven
   table-extraction engine ([engine.py](src/srd_builder/extract/engine.py),
   [patterns/](src/srd_builder/extract/patterns/) package, one module per pattern
   type; [extraction_metadata.py](src/srd_builder/extract/extraction_metadata.py))
   and the per-dataset PDF extractors under
   [extract/datasets/](src/srd_builder/extract/datasets/). Reusable PDF primitives
   live in [utils/pdf_probe.py](src/srd_builder/utils/pdf_probe.py) (text/dict
   helpers) and [utils/pdf_layout.py](src/srd_builder/utils/pdf_layout.py)
   (column-aware span extraction + bbox math).
2. **Parse** — `src/srd_builder/parse/parse_<dataset>.py` maps raw text into typed records.
3. **Postprocess** — `src/srd_builder/postprocess/engine.py` drives `DATASET_CONFIGS`
   (in `configs.py`) to normalize 12 of the 16 datasets declaratively (id stamping,
   whitespace polish, nested-field cleaning). The 4 remaining datasets — monsters,
   spells, equipment, rules — keep custom per-record cleaners because they carry
   real domain logic or take extra kwargs the engine cannot model.
4. **Assemble** — `src/srd_builder/assemble/` builds the cross-dataset `index.json`.
5. **Validate** — `src/srd_builder/utils/validate.py` runs every dataset against its JSON Schema
   (`schemas/<dataset>.schema.json`) using `Draft202012Validator`.

**Validation & smoke checks:**

```bash
make smoke              # Item counts + meta.json structure (data-only build)
make smoke MODE=bundle  # + schemas/, docs/, bundle README, exemplars present
make release-check      # Determinism: full rebuild + hash compare + counts
PYTHONPATH=src python -m srd_builder.utils.validate --ruleset srd_5_1  # Full schema validation
```

See [docs/VERIFICATION_CHECKLIST.md](docs/VERIFICATION_CHECKLIST.md) for the full release
checklist.

## Determinism

Same inputs → same bytes. Arrays are sorted where order isn't meaningful, and dataset files
contain no timestamps; only `build_report.json` records build time. `make release-check`
rebuilds twice and diffs the hashes.

## Identifier policy

Every record exposes an exact `id`; most also carry `simple_name` for search. Treat IDs as
opaque, source-local keys: some contain section paths or owner qualification, and the current
bundle deliberately retains multiple source taxonomies. Enumerate a dataset through its
`items` array and resolve cross-references by exact ID or `index.json`; never parse a prefix to
infer domain behavior.

## Use cases

- **VTT integrations** — Roll20, Foundry VTT, Fantasy Grounds
- **Companion apps** — character sheets, monster reference, DM tools
- **AI / LLM tooling** — D&D chatbots, rule assistants, content generation
- **Campaign tools** — encounter builders, initiative trackers
- **Analysis & research** — game balance studies, statistical modeling

Consumer-side validation example:

```python
import json
from jsonschema import Draft202012Validator

schema = json.load(open("dist/srd_5_1/schemas/monster.schema.json"))
data = json.load(open("dist/srd_5_1/monsters.json"))

validator = Draft202012Validator(schema)
for error in validator.iter_errors(data["items"][0]):
    print(error.message)
```

## Development

```bash
make pre-commit    # Run all pre-commit hooks
make lint          # ruff format + ruff check
make test          # pytest -q
make ci            # Full CI simulation (lint + test)
```

Direct commands when `make` isn't available (CI / containers):

```bash
ruff check .
ruff format --check .
pytest -q
```

**Tests:** 886 passing with 11 configured PDF/environment skips. Golden tests live in `tests/test_golden_<dataset>.py` and pin
parse + postprocess output against fixtures under `tests/fixtures/srd_5_1/`. PDF-extraction
provenance reproducer tests live in
[tests/test_pdf_provenance.py](tests/test_pdf_provenance.py); see
[AGENTS.md § PDF extraction discipline](AGENTS.md) for the rules around adding more.

## Versioning

srd-builder uses two version numbers:

- **Package version** (currently `v1.1.0`; read directly from `pyproject.toml`
  in a source checkout and from package metadata in an installed wheel) — the
  builder release.
- **Schema version** — each dataset schema in `schemas/*.schema.json` evolves independently
  <!-- AUTO-SYNC:readme:schema-range START -->
  (currently `1.0.0`–`4.3.0`). Schema versions are written into `dist/srd_5_1/meta.json`
  <!-- AUTO-SYNC:readme:schema-range END -->
  and each dataset's `_meta.schema_version`.

Bump the package version with:

```bash
python scripts/bump_version.py 0.27.6          # commit + tag locally
python scripts/bump_version.py 0.27.6 --no-commit   # preview only
```

See [docs/ARCHITECTURE.md § Version Management](docs/ARCHITECTURE.md) for the policy.

`0.40.1` is an immutable rejected checkpoint: independent review found
source-fidelity, reference, provenance, documentation, and publication-safety
blockers. `0.40.2` corrected those defects but shipped a stale schema-version
table in `docs/SCHEMAS.md`; it also remains immutable and rejected. `0.40.3`
added mechanical drift protection, but independent review found four remaining
producer-contract defects. `0.40.4` corrected those defects, but review found a
bare nested table ID, a stale bundled schema guide, and an overbroad provenance
claim. `0.40.5` corrected those findings, but a recursive serialization audit
found one escaped Unicode value in a nested schema and an inaccurate array
formatting example. `0.40.6` corrected that byte-format contract cluster, passed
the final independent review with no v1 blockers, and is promoted unchanged at
the consumer-contract level to `1.0.0`. Exact artifact `1.0.1` is preserved as
rejected: its data corrections were source-correct, but its PATCH classification
and disease-schema narrowing violated the ratified contract. Candidate `1.1.0`
retains those data improvements as an additive MINOR, restores the policy,
removes the narrowing, and repairs the ineffective Wizard row reproducer.

## Repository layout

```text
srd-builder/
├── src/srd_builder/
│   ├── build.py                  # CLI orchestrator (--ruleset, --out, --bundle)
│   ├── validate.py               # JSON Schema validation
│   ├── validate_references.py    # Cross-dataset reference auditor
│   ├── constants.py              # Versioned/static builder constants
│   ├── extract/                  # Table engine + bespoke per-dataset extractors
│   │   ├── engine.py             # Config-driven table-extraction engine
│   │   ├── patterns/             # One module per pattern type (9 engines + _shared)
│   │   ├── extraction_metadata.py # TABLES config registry
│   │   ├── table_targets.py      # Hand-curated table targets
│   │   ├── text_parser_utils.py  # Word/Y-grouping helpers for text_region patterns
│   │   └── datasets/             # Per-dataset PDF extractors (extract_*.py)
│   ├── parse/                    # parse_<dataset>.py
│   ├── postprocess/              # engine.py + DATASET_CONFIGS (12 datasets) + 4 custom modules
│   ├── assemble/                 # Cross-dataset indexer
│   ├── rulesets/srd_5_1/         # Per-ruleset hand-curated Python data (class/lineage/spell targets)
│   └── utils/                    # pdf_probe, pdf_layout, page_index, metadata, prose, helpers
├── rulesets/
│   └── srd_5_1/
│       ├── SRD_CC_v5.1.pdf       # (gitignored) Source PDF
│       └── raw/                  # (gitignored) Build-generated *_raw.json intermediates
├── schemas/                      # 16 JSON Schema definitions (source of truth)
├── tests/
│   ├── fixtures/srd_5_1/         # Raw + normalized golden fixtures
│   ├── test_golden_*.py          # End-to-end pipeline pins (one per dataset)
│   ├── test_pdf_provenance.py    # PDF-extractability reproducer tests
│   └── ...                       # ~80 unit + integration test files
├── docs/                         # ARCHITECTURE, ROADMAP, BACKLOG, PROVENANCE, etc.
├── scripts/                      # bump_version, smoke, quality_report, release_check
├── archive/                      # Historical snapshots + retired code
├── dist/                         # (gitignored) Build output
├── .github/workflows/ci.yml
├── AGENTS.md                     # Agent behavior guidelines
├── Makefile
├── pyproject.toml
└── .pre-commit-config.yaml
```

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) for the full history.

Key milestones:
- **v0.1.0** — Foundation (infrastructure & tooling)
- **v0.2.0** — End-to-End Pipeline (fixture-based validation)
- **v0.3.0–v0.7.x** — PDF extraction + structured field parsing
- **v0.9.x** — Equipment + reference tables + class progressions
- **v0.14.0** — Conditions, diseases, madness, poisons (deterministic prose pipeline)
- **v0.15.0** — Module reorganization + monster/spell refactor
- **v0.16.0** — Magic items dataset (240 items)
- **v0.17.0** — Rules dataset (172 rules, 7 chapters)
- **v0.18.0–v0.21.0** — Modular refactor, postprocess engine, cross-reference validation
- **v0.22.x** — Editable install fixes; dynamic package version
- **v0.23.0** — Bundle README auto-generation, schema coverage, inventory manifest
- **v0.24.0** — Data-quality audit; footer/control-char/damage-type fixes
- **v0.25.0** — Owner-qualified feature IDs; normalized equipment IDs
- **v0.26.x** — Schema exemplars in bundle; PROVENANCE registry; PDF reproducer framework; `extract/` consolidation
- **v0.27.x** — Hand-curated data retirement (lineages, spell-class lists, classes, poisons, equipment packs/descriptions); provenance hardening
- **v0.28.0** — Data-integrity foundation (exemplar CI gate, known-truths gate, hyphenation fixes, round-trip page audit)
- **v0.28.1** — Table id naming consistency (`table:adventuring_gear`)
- **v0.29.0** — Postprocess engine consolidation: 12 datasets migrated to config-driven engine; 4 keep custom cleaners
- **v0.29.1** — Cross-stage naming consistency: `extract/extractor.py` renamed to `extract/engine.py`
- **v0.29.2** — Assembly code-path unification: 14 of 16 datasets share one write path; 2 prose datasets keep their richer `_meta` path
- **v0.29.3** — `_meta` block normalization + multi-system extensibility seams: all 16 datasets share the same enriched `_meta` (adds `game_system`, `dataset`, `source_pages`, `description`, `pdf_sha256`, `item_count`, `extraction_warnings`); `RULESETS` gains `game_system` + optional `id_prefix` so a future Pathfinder/Cypher ruleset can be added additively
- **v0.30.0** — Schema-consistency sweep (single Blackmoor migration window, breaking): `features.json`/`conditions.json`/`diseases.json` flip from per-dataset top-level keys to the canonical `{"items": [...]}` envelope; legacy `{key}_count` aliases dropped from `_meta`; all 19 rule duplicate IDs resolved via section-namespacing (`rule:{section}/{name}`) + collection-level dedupe; 3 appendix-duplicate tables (`lifestyle_expenses`, `food_drink_lodging`, `services`) suppressed; `assemble_prose_dataset` collapsed onto the single write path; audit goes 22 critical → 0 (0 critical / 0 warning / 0 info)
- **v0.31.0** — `extract_pdf_metadata.py` switched from raw `fitz.open()` to `pdf_probe.open_pdf()` + `page_text()`; output byte-identical. Small structural win; did NOT advance engine binding.
- **v0.32.0** — `extract_rules.py` switched to `pdf_probe.open_pdf()` + new `pdf_probe.page_dict()` helper (font/bbox/span metadata). Output byte-identical (3086 span blocks unchanged). The `page_dict()` helper is a genuine shared primitive; did NOT advance engine binding.
- **v0.33.0–v0.37.0** — ⚠️ Five tags of lifecycle-only swaps (`fitz.open` → `open_pdf`) in `extract_equipment`, `extract_magic_items`, `extract_features`, `extract_spells`, `extract_monsters`. **No behavioral change; engine binding not advanced.** Durable artifact: five parity tests pinning each extractor's byte output against the shipped SRD PDF. The five tags are retained for honesty.
- **v0.37.1** — (a) Three real engine bindings landed: `extract_features` and `extract_magic_items` onto a new `font_fingerprint_walk` pattern (span-mode and line-mode), `extract_spells` onto a new `font_stateful_walk` pattern. Total bespoke logic replaced: ~450 lines across the three extractors. `extract_monsters` declined at the 2-caller threshold (bbox+column-aware spans, cross-page pre-accumulation, lookahead validation). Bound: 3/13. (b) `extract/patterns.py` (1648 lines) split into `extract/patterns/` package, one module per pattern engine plus `_shared.py`/`_types.py`/`_dispatch.py`; public surface unchanged. (c) Bbox/column primitives lifted from `extract_monsters` into `utils/pdf_layout.py` (`extract_columnar_spans`, `merge_spans_into_lines`, `determine_column`, `merge_bboxes`, `color_to_rgb`); monsters shrunk 631 → 442 lines. (d) Producer-side strict validator (`src/srd_builder/utils/validate.py`) overhauled: all 16 datasets validated against the bundled schemas, every error collected via `iter_errors` and categorized by `<validator>@<json-path>`, machine-readable JSON report via `--report PATH`, strict-by-default with `--report-only` for iteration. Surfaced (and pinned) the 491-item schema-validation gap reported in the Blackmoor v0.37.0 integration review. (e) FIX(classes): `spellcasting.ability` now emits `charisma`/`wisdom`/`intelligence` (full names matching `class.schema.json` enum) instead of `Cha`/`Wis`/`Int`; closes 8/491. Full design pass + outcomes recorded in [docs/BACKLOG.md](docs/BACKLOG.md).
- **v0.37.2** — Drives the 491-failure schema burden surfaced by v0.37.1's validator to **0** across all 16 datasets. Seven targeted commits, each addressing one dataset's root cause; bundle now passes strict validation against its own shipped schemas with no `--report-only` flag. (a) `rules` 167→0 (`202996d`): `rule.schema.json` id/parent_id patterns relaxed to accept slash-namespaced IDs (`rule:making_an_attack/attack_rolls`) the v0.30.0 disambiguation has been emitting since release — schema was never updated; 3.0.0→3.1.0. (b) `equipment` 257→0 (`165c804`): five schema gaps — `simple_name` pattern was forbidding underscores every record uses (114 items), `category` enum was missing `vehicle`/`consumable`/`service` (34 items), `source_table`/`proficiency`/`capacity` were unschemed (291 items combined); plus `item:knife_small` missing `damage.type_id` patched at the source (`equipment_extended.py`); 2.2.0→2.3.0. (c) `tables` 24→0 (`e33900c`): added `class_progression`+`hazards` to `category` enum and defined the equipment-table `metadata.categories` cross-reference structure; 3.0.0→3.1.0. (d) `poisons` 14→0 (`f86527a`): renamed schema `type`→`poison_type`, added `source_table`/`row_index` as optional, allowed `page` as int-or-array, fixed `damage.type_id` pattern; 2.0.0→2.1.0. (e) `damage_types` 13→0 (`47f8d28`): id pattern `^damage_type:`→`^damage:[a-z_]+$` to match the 1,097 cross-references in the bundle; 1.0.0→1.1.0. (f) `monsters` 8→0 (`012aa2e`): tightened `polish_text_fields` to drop empty paragraphs (was producing `description: ['valid text', '']`) and relaxed damage dice pattern to accept negative modifiers (`1d4-1` jackal bite); 2.0.0→2.1.0. (g) `classes` 8→0 already in v0.37.1 (`d3a4bf0`). Total: 7 schema bumps (all additive: relaxed patterns, expanded enums, new optional properties — strict supersets of previously-valid records), 1 postprocess bug fix, 1 data fix. 698 tests passing. Bundle still byte-deterministic across runs (`build_report.json` excluded as before). Next: wire validator into `make verify-ci`, then v0.38.0 envelope work (relocate `build_report.json`, normalize PDF hash representation, add `schemas/meta.schema.json` + envelope contract test + `builder_version` compatibility policy).
- **v0.38.0** — Envelope contract: pins the consumer-visible shape of `meta.json` against silent renames (the `files`→`inventory`→`datasets` history Blackmoor flagged in v0.37.0 integration review). Five deliverables: (a) `build_report.json` moved out of the bundle to `dist/build_report.json` so the bundle directory is now byte-deterministic with no exclusions; `_meta.build_report` pointer dropped from every dataset; new `bundle` field on the report so consumers still link it back. (b) `meta.json.build.pdf_hash` normalized to raw hex (no `sha256:` prefix) matching the form used in all 16 dataset `_meta.pdf_sha256` sites — one representation across the whole envelope. (c) New `schemas/meta.schema.json` (1.0.0) pins envelope shape: top-level keys, the schemas map, the datasets manifest, license, build, page_index. New `schemas/build_report.schema.json` (1.0.0) pins report shape with `additionalProperties: false`. Both copied into the shipped bundle. (d) New `tests/test_meta_envelope_contract.py` (5 cases): validates both files against their schemas, guards against the legacy `files`/`inventory` manifest names, asserts `build_report.json` is NOT inside the bundle, asserts `pdf_hash` is raw hex. (e) `docs/COMPATIBILITY.md` documents the `builder_version` policy: MAJOR = envelope or schema breaking change (manifest renames qualify); MINOR = additive (new optional properties, new datasets, relaxed patterns); PATCH = bug fix (data-only, no contract change). Strict validator now runs as 5/5 of `make verify-ci`. Test count 698 → 703 (+5 envelope contract).
- **v0.38.1** — Fixes a workflow wart that bit the v0.37.2 release. `src/srd_builder/__init__.py` was reading `__version__` via `importlib.metadata.version("srd-builder")`, which reads from the INSTALLED `.dist-info` directory (only refreshed by `pip install -e .`). A plain edit to `pyproject.toml` therefore left the runtime stale — and `make bundle` stamped that stale value into `meta.json.builder_version`, every dataset's `_meta.generated_by`, and `dist/build_report.json`. The v0.37.2 bundle has `builder_version: 0.37.1` for this reason, and v0.38.0 only got the right stamp because of an explicit `pip install -e .` step. Now `__init__.py` reads `pyproject.toml` directly with `tomllib`; editing the version is the entire act. Falls back to `importlib.metadata` when running from an installed wheel (where pyproject.toml is not shipped). New regression test `test_runtime_version_matches_pyproject` fails CI if the runtime ever drifts from pyproject again. 707 tests passing.
- **v0.39.0** — Closes Blackmoor's v0.38.1 consumer review (nine findings, one release). (a) **6 dangling table cross-references resolved**: new `src/srd_builder/postprocess/derive_reference_tables.py` ships `table:proficiency_bonus`, `table:spell_slots_full_caster`, `table:paladin_spell_slots`, `table:ranger_spell_slots`, `table:warlock_spell_slots` (all derived from already-extracted class progressions; pure transformation, no PDF re-extraction) and a hand-curated `table:draconic_ancestry` (PROVENANCE `pdf_missing`). Table count 35→41. (b) **`index.json` math fixed**: `stats.total_entities` now correctly sums all 16 entity buckets (previously dropped `creatures`, `npcs`, `weapon_properties`); `weapon_properties` parameter added to `build_indexes()`. (c) **`by_name_all` siblings** added on the `features` and `rules` index blocks: list-valued `dict[str, list[str]]` map alongside the existing scalar `by_name` so consumers can resolve ambiguous display names to all matching IDs instead of just the first one written. (d) **`meta.schema.json` 1.0.0→1.1.0**: top-level `additionalProperties: false` + explicit `not` block rejecting the retired `files`/`inventory`/`extraction_status` keys; `build` subobject tightened to `{pdf_hash}` only (removed `extracted_at` from the schema; `extracted_at` was never deterministic and the build is reproducible from `pdf_hash` alone). (e) **`docs/COMPATIBILITY.md` shipped inside the bundle**; new "Pre-1.0 status" section documents four carve-outs: bundle artifact relocations + envelope-shape tightenings remain MINOR pre-1.0; manifest renames + removing required schema fields remain MAJOR; all carve-outs expire at v1.0.0. (f) **Bundle README rewrite**: "Plus:" block now correctly describes `build_report.json` as an *adjacent* artifact at `dist/build_report.json` (moved out of bundle in v0.38.0) rather than implying it ships inside `dist/srd_5_1/`. (g) **`docs/releases/MIGRATION_v0.18.1_to_v0.37.0.md` reconciled** against archived v0.18.1/v0.23.0/v0.37.0 bundles per Blackmoor's 8-row table: `inventory` was a real top-level manifest key in v0.20–v0.23.x (not a phantom); 16 distinct repeated feature IDs / 86 duplicate records / 246→245 records (not "39 duplicates eliminated"); 125 equipment IDs renamed + 1 added (not "126 renamed"); 4 new dataset files + `rules.json` newly manifest-declared (not "5 new datasets"); v0.18.1 declared 11 schemas but shipped 8 files; `quality_report.json` was never in the bundle; `docs/DATA_DICTIONARY.md` and `docs/SCHEMAS.md` predate v0.18.1. New §10 enumerates the omissions Blackmoor caught: removed `summary` fields, `lineage:lightfoot_halfling`→`lineage:lightfoot` rename, rule count/ID-shape changes, table count/ID changes. Exemplars characterized as "shape reference, not proof of bundle conformance" — strict validation is the shipped data + shipped schema. PROVENANCE entry added for `derive_reference_tables.py`. Total items 1,687→1,693.
- **v0.39.1** — Closes Blackmoor's v0.39.0 consumer review (two data blockers + two doc findings, one patch release). (a) **Paladin L2 row corrected**: `table:paladin_progression` row 2 had `Features = "Fighting Style, Spellcasting,"` and `1st-slot = "Divine Smite 2"` because our `split_column` extractor's column boundaries mis-place the wrapped "Divine Smite" token into the 1st-slot column. Now correctly `Features = "Fighting Style, Spellcasting, Divine Smite"` and `1st-slot = "2"`. (b) **All 20 ranger rows corrected**: `table:ranger_progression` had 19 of 20 rows with Spells Known + spell-slot columns drifting (rows 1-16 lost Spells Known and shifted slot values left; rows 17-20 had Spells Known but lost the 1st-slot column and shifted 2nd-5th values left, dropping the 5th-slot value). Now byte-for-byte canonical SRD 5.1 half-caster progression. (c) **Derived spell-slot tables fixed**: `table:paladin_spell_slots` and `table:ranger_spell_slots` (added in v0.39.0) now read corrected source progressions, so both ship canonical SRD values. (d) **Bundle README claim fixed**: "build_report.json contains a bundle hash" was wrong (the report has no hash field; just builder/python version, ruleset, timestamp, output format); description corrected. (e) **COMPATIBILITY.md ROADMAP links portable**: relative `[docs/ROADMAP.md](ROADMAP.md)` links broke in the shipped bundle (ROADMAP.md is not copied into `dist/srd_5_1/docs/`); replaced with canonical GitHub URLs. New module `src/srd_builder/postprocess/correct_class_progressions.py` (runs between `clean_records` and `derive_reference_tables` in `build.py`); each correction backed by a reproducer in `tests/test_pdf_provenance.py` and a parity test in `tests/test_canonical_spell_slots.py`. PROVENANCE entry added (`reason_code: pdf_corruption`; removal trigger: re-tune `column_boundaries` in `extraction_metadata.py` and confirm reproducers fail).
- **v1.0.0** — Frozen schema + stable consumer API 🚀

## License

Code is MIT licensed (see [LICENSE](LICENSE)). Generated datasets inherit the license of the
source documents (e.g. CC-BY 4.0 for Wizards of the Coast SRDs); document attribution in any
outputs you share.
