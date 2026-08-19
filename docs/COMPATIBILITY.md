# Compatibility policy

`srd-builder` ships a single semantic producer version (`builder_version`) in
the adjacent `build_report.json`. It carries both extraction behavior and
bundle-contract compatibility without becoming part of the deterministic
bundle bytes. The bundle itself records only source, ruleset, schema, dataset,
license, and provenance identity.

This separation means a producer-only version bump leaves `srd_5_1/`
byte-identical. A report's `bundle_tree_sha256` cryptographically binds its
producer/run identity to the exact bundle it describes.

## Pre-1.0 status

`srd-builder` is currently pre-1.0. Under semver, pre-1.0 explicitly allows
breaking changes to ship in any release including PATCH. We retain the
MAJOR/MINOR/PATCH framework below as the *intended* policy that will become
strict at v1.0.0, but pre-1.0 the rules carry the following carve-outs:

1. **Bundle artifact relocations** (e.g. moving `build_report.json` out of the
   bundle directory in v0.38.0) may ship in a MINOR release pre-1.0 with a
   release-note migration paragraph, instead of a MAJOR bump. This is the
   exception that applied to v0.38.0; it is recorded here explicitly so it
   is not a retroactive inference.
2. **Schema-tightening hardenings that close envelope shape** (e.g. setting
   `additionalProperties: false` on `meta.schema.json` top-level, removing
   `build.extracted_at` from the allowed properties, both shipped in v0.39.0)
   may ship in a MINOR release pre-1.0 with a release-note paragraph,
   because no producer or consumer is currently shipping those keys.
3. **Manifest renames** are still MAJOR, even pre-1.0. The cost to consumers
   of `files`\u2192`inventory`\u2192`datasets` is too high to silently absorb.
4. **Removing a required schema field** is still MAJOR even pre-1.0. A
   consumer reading the field will get a hard runtime error.

These carve-outs expire at v1.0.0. From v1.0.0 forward, the
MAJOR/MINOR/PATCH rules below are strict, and the only valid way to ship a
breaking change is a MAJOR bump.

Consumers integrating pre-1.0 SHOULD pin the exact `builder_version` from the
adjacent report and re-test before adopting a new release, even within a single
MINOR cycle.

Candidate artifacts use ordinary three-part versions, not prerelease suffixes.
A candidate version is immutable: any correction receives a new PATCH version.
Only a clean, fully revalidated promotion receives `1.0.0`.

## v1 stable surface

The v1 compatibility promise begins when the adjacent report's
`builder_version` reaches `1.0.0`.
It covers:

- the location and shape of the deterministic `dist/srd_5_1/` bundle;
- `meta.json`, its dataset/schema manifests, and the two envelope schemas;
- all 16 dataset wrappers and their shipped record schemas;
- entity IDs and emitted cross-references;
- source/provenance representation;
- generated consumer documentation and exemplars; and
- the validation and release policies documented here.

Python implementation modules, raw extraction intermediates, tests, planning
fixtures, and the experimental module importer are not part of the v1 consumer
surface.

### Identifiers are opaque

The existing SRD 5.1 IDs become stable at v1, including the current
`monster:`/`creature:`/`npc:` and `item:`/`magic_item:`/`poison:` namespace
families. Their prefixes reflect source taxonomy; they are not a portable type
system. Consumers MUST resolve exact IDs and MUST NOT split an ID to infer
entity behavior or ownership.

Changing an emitted ID, merging namespace families, or changing the meaning of
an existing ID is a MAJOR change after v1. A future identity consolidation may
still be worthwhile, but it requires an explicit migration rather than a silent
"cleanup."

### Optional structured mechanics

Structured fields such as `rule.mechanics`, spell/poison/disease effects, and
magic-item effects are additive views over preserved source prose. Absence means
"not structured in this bundle," not "the source rule has no effect."
Consumers should gate execution on the relevant record-schema version and
decline or fall back to prose for unsupported records.

### Schema identifiers are public identities

The `$id` of each shipped schema is a consumer-visible registry key. SRD 5.1
record and envelope schemas use the ruleset-qualified base
`https://wolftales.github.io/srd-builder/schemas/srd_5_1/`; the generic build
report uses the producer-level `schemas/build_report.schema.json` ID. Changing
an existing schema `$id` after v1 is a MAJOR change even when its validation
keywords are otherwise unchanged.

## Consumer handling of bundle artifacts

The bundle is a producer-owned artifact. Every file in it (JSON datasets,
schemas, this document, README, exemplars) is generated deterministically by
`srd-builder`. Producer version, Python version, and build time live only in
the adjacent report. Consumers SHOULD NOT reformat, normalize, or regenerate
any file after import. Doing so breaks the report's bundle fingerprint and
makes future drift undetectable.

If the importing repository has a tree-wide formatter (Prettier, Biome,
dprint, `json.tool`, etc.), the imported bundle directory and its adjacent
`build_report.json` MUST be excluded from automatic formatting. Example
`.prettierignore`:

```
# Producer-owned bundle — do not reformat
rulesets/srd_5_1/data/**
rulesets/srd_5_1/build_report.json
```

Adjust the paths to wherever the importing project keeps the bundle.

The shipped JSON uses 2-space indentation, Unicode literal characters
(no `\uXXXX` escapes), and a trailing newline at EOF. It is emitted by
`json.dumps(..., indent=2, ensure_ascii=False)`; indented arrays are rendered
with one item per line. External formatters may make different whitespace and
line-breaking decisions even when the parsed content is identical. The
exclusion above is therefore required, not optional. The producer does not
chase formatter-specific output — the contract is byte-for-byte preservation
of the released artifact, not cross-formatter compatibility.

Producer self-consistency invariant: every JSON file in the released
`srd_5_1/` directory round-trips byte-identically through
`json.dumps(obj, indent=2, ensure_ascii=False) + "\n"`. This is a check
on the producer's own output stability only; it does NOT imply
equivalence with any external formatter. Enforced by
`tests/test_bundle_json_format_stability.py`.

## Producer identity and bundle identity

| Location | Field |
| --- | --- |
| `dist/build_report.json` | `builder_version` |
| `dist/build_report.json` | `timestamp_utc`, `python_version` |
| `dist/build_report.json` | `bundle_tree_sha256` |

`builder_version` is written from `srd_builder.__version__`. In a source
checkout it reads `pyproject.toml` directly; an installed wheel falls back to
package metadata. `pyproject.toml` remains the producer source of truth.

Neither `meta.json` nor dataset `_meta` contains producer/run identity. Their
source and schema fields are intrinsic to the bundle and change only when the
bundle contract or content changes.

## What changes at each level

### MAJOR (`X.0.0`) — breaking change

A consumer that has been working against version `X-1.Y.Z` is expected to
need code changes when moving to `X.0.0`.

Examples that REQUIRE a MAJOR bump:

- **Manifest renames** in `meta.json`. The dataset manifest has been called
  `files` (early), `inventory` (mid), and `datasets` (current). Renaming it
  again — or moving it under a parent key, or changing per-dataset entry
  shape from `{file, count, status}` — is MAJOR.
- **Removing a required field** from any shipped schema. If consumers can
  rely on a field being present, taking it away is breaking.
- **Narrowing an enum** in any shipped schema. If `category: 'consumable'`
  was previously valid for `equipment`, removing `'consumable'` from the
  enum is breaking.
- **Tightening a regex pattern** in a schema such that previously-valid
  records would now fail. Example: changing `simple_name` from
  `^[a-z][a-z0-9_]*$` to `^[a-z][a-z0-9]*$` (no underscores) would invalidate
  every record currently shipping with an underscore.
- **Changing field types.** `count: integer` becoming `count: string`. `page:
  oneOf integer|array` collapsing back to `page: integer`.
- **Moving artifacts within the bundle layout.** Example: moving
  `dist/srd_5_1/meta.json` to `dist/srd_5_1/_meta/meta.json` would break any
  consumer hard-coded to the current path. From v1.0.0 forward, the v0.38.0
  relocation of `build_report.json` from inside the bundle to alongside it
  would qualify as MAJOR. Pre-1.0, it shipped as MINOR under the carve-out
  documented in the *Pre-1.0 status* section above.
- **Removing a dataset** from the 16 currently shipped, or merging two
  datasets into one.

When a MAJOR change ships, the release notes ([README.md](../README.md),
[docs/ROADMAP.md](https://github.com/wolftales/srd-builder/blob/main/docs/ROADMAP.md))
MUST include a migration note describing what
consumers need to change.

### MINOR (`X.Y.0`) — material compatible expansion

A consumer that has been working against version `0.Y-1.Z` should NOT need
code changes when moving to `0.Y.0`. New surface may be available, but
nothing the consumer was already using is removed or changed.

Package MINOR releases are reserved for intentional new consumer capability,
not for completing source data that an existing parser or dataset was already
meant to represent. Examples that fit MINOR:

- **Adding a new optional property** to a shipped schema. Example: v0.37.2
  adding `proficiency` and `capacity` as optional properties of
  `equipment.schema.json`.
- **Expanding an enum.** Example: v0.37.2 adding `vehicle`, `consumable`,
  `service` to `equipment.category`.
- **Relaxing a regex pattern** such that records valid under the old pattern
  remain valid under the new one (strict superset). Example: v0.37.2
  relaxing `rule.id` from `^rule:[a-z0-9_]+$` to
  `^rule:[a-z0-9_]+(/[a-z0-9_]+)*$`.
- **Adding a new dataset.** Existing 16 datasets unchanged; one new file
  appears in `meta.json.datasets` and the bundle directory. (Consumers
  iterating over `datasets` will see the new entry; consumers that ignore
  unknown datasets are unaffected.)
- **Adding a new ruleset profile.** For example, an SRD 5.2.1 bundle may reuse
  the stable package layout while materially expanding what the producer can
  build.
- **Renaming a schema field WHILE keeping the old one as a deprecated
  alias** for at least one MINOR cycle before removing in the next MAJOR.

### PATCH (`X.Y.Z`) — data or parser fix

A consumer moving between PATCH releases sees the same bundle and envelope
layout. Specific record content may change to correct extraction or parsing
bugs. When faithfully representing that correction requires new optional
vocabulary in one existing dataset schema, the package may remain PATCH while
that dataset's independently versioned schema receives a MINOR bump. This
narrow case must remain additive: previously valid records stay valid, no
existing field changes meaning, and no new ruleset profile or dataset appears.

Examples that fit PATCH:

- **Fixing a parser bug** that was dropping data. Records re-appear or
  fields get populated correctly.
- **Structuring previously omitted source mechanics** in an existing record,
  including additive optional schema terms needed only to express that fix.
- **Correcting a cross-reference** that pointed at the wrong target.
- **Re-running extraction against a corrected source PDF** (`pdf_sha256`
  changes; everything else is regenerated).

## Why this is enough

The four artifacts below, together, prevent the failure mode that motivated
this policy (silent envelope renames):

| Artifact | What it guards |
| --- | --- |
| `schemas/meta.schema.json` | Top-level envelope shape, manifest key name, schemas map completeness, dataset entry shape |
| `schemas/build_report.schema.json` | External producer/run identity and exact tree-fingerprint shape |
| `tests/test_meta_envelope_contract.py` | Validates both envelopes, guards manifest identity, and recomputes the report fingerprint |
| `tests/test_build_pipeline.py` | Proves a producer-version-only change leaves the complete bundle byte-identical |
| `docs/COMPATIBILITY.md` (this file) | Names the level a particular change must bump |

Any breaking change to the manifest, the envelope layout, or a shipped
schema MUST be accompanied by:

1. An update to `schemas/meta.schema.json` (or the relevant dataset schema)
   that reflects the new shape.
2. A MAJOR producer `builder_version` bump in `pyproject.toml`.
3. A migration note in the release section of [README.md](../README.md) and
   [docs/ROADMAP.md](https://github.com/wolftales/srd-builder/blob/main/docs/ROADMAP.md)
   describing what consumers must change.

The envelope contract test will fail until step 1 is done. Step 2 is
caught by `tests/test_version_consistency.py`. Step 3 is caught at code
review.

## What this policy does NOT cover

- **Source PDF integrity.** Whether the PDF a particular build was made
  from matches a prior build is recorded in `meta.json.build.pdf_hash` and
  per-dataset `_meta.pdf_sha256`, but a change to the source document is
  not, in itself, a `builder_version` event — it's a data-content change
  with the next eligible bump level (typically PATCH).
- **Implementation details inside `src/srd_builder/`.** Refactoring an
  extractor or postprocess module does not require a version bump as long
  as the shipped output is byte-identical. Behavioral changes that alter
  output qualify under the rules above.
- **Test scaffolding, dev-only scripts, internal fixtures.** Not part of
  the consumer contract.
