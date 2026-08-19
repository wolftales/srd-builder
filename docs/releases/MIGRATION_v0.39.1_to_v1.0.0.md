# Migration: v0.39.1 to v1.0.0

**Status:** final release guidance (2026-08-19)

This release finishes the public SRD 5.1 dataset promise. It is deliberately
not a universal RPG format and does not include the broader Scribe extraction
or cross-ruleset work.

## Consumer impact

The bundle layout and the existing 16 dataset files remain in place. Existing
entity identifiers are retained. Consumers should treat identifiers as opaque,
source-local keys and resolve them through exact records or `index.json`; an ID
prefix is not a portable type system.

Most v1 changes are additive structures or corrections to values that were
wrong in v0.39.1. Consumers that validate records against exact old schemas
must update to the schemas shipped with the candidate bundle.

Producer/run identity has moved completely out of the deterministic bundle.
Read `builder_version`, build time, Python version, and the exact
`bundle_tree_sha256` from the adjacent `build_report.json`. `meta.json` and
dataset `_meta` no longer duplicate producer versions, so a producer-only
version bump cannot perturb otherwise-identical bundle bytes.

## Corrected data

- Spell save outcomes now distinguish successful and failed saves correctly.
- Poison saves, conditions, durations, damage outcomes, and related condition
  references are structured consistently with their source prose.
- Sight Rot includes its infection save; diseases now expose infection,
  incubation, contagion, effects, checks, and save outcomes where the source
  provides them.
- Malformed derived IDs and invisible soft hyphens in display names are fixed.
- Monster, poison, and other records no longer emit fields outside their
  shipped schemas.

These are producer corrections. A consumer should not preserve a v0.39.1
value merely because it differs from v1.

## Additive structures

- Classes expose table roles, feature IDs, structured proficiency references,
  and subclass feature references.
- Magic items expose a category; Potion of Healing tiers expose structured
  healing effects.
- Spells expose source and condition references where applicable.
- Rules expose related conditions and an optional bounded `mechanics` object
  with tagged values, checks, durations, costs, effects, outcomes, limits,
  scaling, and thresholds.
- Falling, rests, instant death, death saves, stabilization, and attunement
  populate that mechanics vocabulary.
- Three source-grounded Control Weather lookup tables are added to
  `tables.json` while the spell's original prose remains intact.
- Disease, poison, rule, magic-item, class, table, and related schemas advance
  additively to describe these fields.

Optional structured mechanics are an additional view over preserved source
prose. Absence means "not structured by this producer version," not "the rule
has no effect." Consumers should fall back to prose when a structure is absent
or unsupported.

## Canonical schema identities

v0.39.1 schema `$id` values used several inconsistent hosts, including
`github.com`, `wolftales.github.io`, `srd-builder.github.io`, and placeholder
`example.com` URLs. Their titles also alternated between generic, D&D 5e, and
SRD 5.1 wording.

v1 gives the 16 record schemas and `meta.schema.json` one ruleset-qualified
identity base:

`https://wolftales.github.io/srd-builder/schemas/srd_5_1/`

Titles now consistently use `SRD 5.1 <Entity> Record`. The producer-level
`build_report.schema.json` remains outside that ruleset path. Consumers that
register schemas by `$id` must replace the old v0.39.1 registry keys with the
IDs shipped in v1. This is an explicit pre-v1 identity migration; after v1,
changing a schema `$id` requires a MAJOR release.

## No identifier migration

v1 retains the existing `monster:` / `creature:` / `npc:` and `item:` /
`magic_item:` / `poison:` namespace families. Renaming or consolidating those
families immediately before stability would impose a broad migration without
improving source correctness. Any future consolidation requires a separately
planned MAJOR release and an explicit map.

## Consumer checklist

1. Import the complete release bundle without reformatting its JSON.
2. Read and validate the adjacent `build_report.json`; do not infer a producer
   version from filenames.
3. Replace local schema copies with the schemas shipped in the bundle.
4. Replace any schema-registry keys that use the pre-v1 `$id` values.
5. Validate all imported records and the `meta.json` / `build_report.json`
   envelopes.
6. Resolve cross-references by exact ID, not parsed prefixes.
7. Treat optional mechanics as capability-gated and retain a prose fallback.
8. Recompute and compare `build_report.json.bundle_tree_sha256` before
   replacing the installed data directory.
9. Report producer-contract blockers before any local data transformation.

## Blackmoor release gate — satisfied

Blackmoor imported and independently reviewed the exact immutable `0.40.6`
candidate. The archive, producer tree, and installed tree were byte-identical;
the review found no v1 blockers. The final `1.0.0` build promotes that ratified
consumer contract through the same deterministic pipeline.

Future blocker classification remains:

- wrong or missing source data;
- schema/output disagreement;
- unresolved internal reference;
- undocumented compatibility requirement; or
- consumer behavior that belongs outside the producer contract.

Only the first four can block a producer release. All were closed for v1.

## Explicit non-goals

- SRD 5.2.1 support;
- BRP, Rivers of London, Cyberpunk, or other rulesets;
- a universal RPG entity or mechanics vocabulary;
- generalized extraction or Blackmoor module import;
- consumer session-state behavior; and
- a late v1 namespace consolidation.

Those investigations continue separately under Scribe. They will test this
stable producer contract rather than expanding v1 until it collapses under
future requirements.
