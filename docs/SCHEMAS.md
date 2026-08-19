# Schema and Data-Contract Guide

This guide describes the consumer-visible contract of the SRD 5.1 bundle.
The authoritative definitions are the JSON Schema files in `schemas/` and the
version manifest in `dist/srd_5_1/meta.json`. If this guide disagrees with
either, the shipped schema and manifest win.

## Bundle contracts

The release contains two kinds of schema:

- `meta.schema.json` and `build_report.schema.json` validate the bundle
  envelope and adjacent build report;
- the 16 entity schemas validate individual records inside their datasets.

Every dataset uses the same wrapper:

<!-- AUTO-SYNC:schemas:wrapper-example START -->
```json
{
  "_meta": {
    "source": "SRD_CC_v5.1",
    "ruleset_version": "5.1",
    "game_system": "dnd5e",
    "schema_version": "2.2.0",
    "dataset": "spells",
    "source_pages": "114-193",
    "description": "Spell descriptions",
    "pdf_sha256": "<64 lowercase hex characters>",
    "item_count": 319,
    "extraction_warnings": []
  },
  "items": []
}
```
<!-- AUTO-SYNC:schemas:wrapper-example END -->

There are no legacy dataset-named array keys. Consumers can load `items` from
all 16 files.

## Schema identity metadata

The 16 record schemas and `meta.schema.json` describe the **SRD 5.1 profile**,
not a ruleset-agnostic RPG contract. Their human-readable titles therefore use
`SRD 5.1 <Entity> Record`, and their canonical identifiers live below:

`https://wolftales.github.io/srd-builder/schemas/srd_5_1/`

For example, `class.schema.json` has the canonical `$id`:

`https://wolftales.github.io/srd-builder/schemas/srd_5_1/class.schema.json`

`title` is descriptive metadata; `$id` is the schema's public identity and may
be used as a registry key. Consumers should load the schema shipped with the
bundle rather than assuming that its `$id` is a local filename.

`build_report.schema.json` is the exception: it describes a producer-level
artifact that can apply to any ruleset, so its `$id` is not under `srd_5_1/`
and its title names `srd-builder` instead. `last_modified` records the last
contract edit to a schema; it is not regenerated on every dataset build.

Generic schema titles are reserved for a future shared layer only after more
than one ruleset demonstrates which fields are actually common.

## Current schema versions

Schemas version independently. A higher schema version for one dataset does
not imply that another dataset changed.

<!-- AUTO-SYNC:schemas:current-table START -->
| Dataset | Record schema | Version | Primary namespace |
| --- | --- | ---: | --- |
| `ability_scores.json` | `ability_score.schema.json` | 1.0.0 | `ability:` |
| `classes.json` | `class.schema.json` | 3.1.0 | `class:` |
| `conditions.json` | `condition.schema.json` | 3.2.0 | `condition:` |
| `damage_types.json` | `damage_type.schema.json` | 1.2.0 | `damage:` |
| `diseases.json` | `disease.schema.json` | 4.2.0 | `disease:` |
| `equipment.json` | `equipment.schema.json` | 2.5.0 | `item:` |
| `features.json` | `features.schema.json` | 4.1.0 | `feature:` |
| `lineages.json` | `lineage.schema.json` | 2.2.0 | `lineage:` |
| `magic_items.json` | `magic_item.schema.json` | 3.1.0 | `magic_item:` |
| `monsters.json` | `monster.schema.json` | 2.3.0 | `monster:`, `creature:`, `npc:` |
| `poisons.json` | `poison.schema.json` | 3.0.0 | `poison:` |
| `rules.json` | `rule.schema.json` | 3.4.0 | `rule:` |
| `skills.json` | `skill.schema.json` | 1.0.0 | `skill:` |
| `spells.json` | `spell.schema.json` | 2.2.0 | `spell:` |
| `tables.json` | `table.schema.json` | 3.2.0 | `table:` |
| `weapon_properties.json` | `weapon_property.schema.json` | 1.0.0 | `weapon_property:` |

Envelope schemas are `meta.schema.json` 2.0.0 and
`build_report.schema.json` 2.0.0. Producer/run identity appears only in the
adjacent build report; `meta.json` and dataset wrappers remain independent of
the producer release number.
<!-- AUTO-SYNC:schemas:current-table END -->

## Stable identity and references

An `id` is an opaque, source-local identifier. Do not derive entity kind,
ownership, or behavior by splitting it. The current namespace prefixes are
retained for v1 compatibility, including the three monster-family prefixes and
separate mundane, magic-item, and poison prefixes.

Resolve references by exact ID against the loaded records or `index.json`.
Examples include:

- `skill.ability_id` → `ability:wisdom`;
- `spell.effects.damage.type_id` → `damage:fire`;
- `class.table_roles.progression` → `table:wizard_progression`;
- `class.progression[].feature_ids[]` → an owner-qualified `feature:` ID;
- `disease.effects.conditions[]` → `condition:blinded`; and
- `rule.related_conditions[]` → `condition:prone`.

The release audit fails when an emitted internal reference does not resolve.
Terminology mappings in `index.json` help migrate category names; they are not
aliases for entity IDs.

## Field-status extension

Schemas use `x-srd-builder-status` to explain properties that are deliberately
not populated:

- `reserved`: valid future or source-authored surface, not emitted by SRD 5.1;
- `internal`: builder-only metadata, not part of normal records;
- `supported`: intentionally accepted when present even if the current source
  contains no example; and
- `retracted`: a retired promise retained only while migration completes.

The quality audit reports an unclassified property that is declared but never
populated. This prevents an empty field from masquerading as available data.

## Representative structured mechanics

The v1 candidate adds typed facts only where they are source-grounded. Source
prose is always retained beside these fields.

### Spells, poisons, and diseases

Spells use `effects` for bounded damage, save, area, and applied-condition
facts. A successful save is explicit (`half` or `negates`); it is never inferred
from the existence of a save.

Poisons use shared save, damage, condition, and duration shapes. Duration can
carry either an exact `value` or `dice`, so Torpor can represent `4d6 hours`
without converting it to prose.

Diseases separate the infection `save` from recurring symptom `checks`, and
may carry typed `incubation`, `contagion`, and condition effects.

### Rules

`rule.mechanics` is a tagged SRD 5.1 vocabulary, not a universal RPG ontology.
Each entry has `kind` and `name`, then only the shared components it needs:

```json
{
  "kind": "damage",
  "name": "falling_damage",
  "trigger": "at_the_end_of_a_fall",
  "value": {"dice": "1d6", "unit": "damage"},
  "effect": {
    "kind": "damage",
    "operation": "apply",
    "damage_type_id": "damage:bludgeoning"
  },
  "scaling": {
    "per": {"value": 10, "unit": "feet"},
    "maximum": {"dice": "20d6", "unit": "damage"}
  }
}
```

The initial populated set is falling, short and long rests, instant death,
death saving throws, stabilization, and attunement. Other rule records remain
prose-first until a source-grounded structured migration is deliberately added.

### Magic items

`category` maps display types onto the equipment vocabulary (`weapon`, `armor`,
`gear`, `consumable`). `effects` currently proves the shared effect/value shape
with the four source-authored Potion of Healing options. Unsupported magic-item
effects remain in `description` rather than being guessed.

## Tables and derived views

Tables use a column declaration plus row arrays. Each row must align with the
declared column order. The bundle includes extracted tables and documented
derived/source-transcribed reference views, including:

- shared proficiency and spell-slot tables derived from class progressions;
- Draconic Ancestry; and
- the three Control Weather stage ladders.

`docs/PROVENANCE.md` names the source, reason, test, and removal trigger for
every value not produced directly by the current PDF extractor.

## Schema evolution

The adjacent report has one public producer `builder_version`; the bundle's
meta and record schemas version independently.

- MAJOR: removing/renaming fields, changing types, narrowing enums or patterns,
  changing entity or schema IDs, or moving bundle artifacts;
- MINOR: optional fields, new enum members, new datasets, or relaxed patterns;
- PATCH: source-correctness fixes that do not change the schema contract.

The strict post-v1 policy and pre-v1 history are documented in
`docs/COMPATIBILITY.md`.

## Validation

After building the bundle, run:

```bash
python -m srd_builder.utils.validate --ruleset srd_5_1
python scripts/audit_dataset_quality.py --fail-on critical
python scripts/generate_exemplars.py --check
```

The deterministic release gate additionally runs semantic known truths, cross-
reference closure, formatting/lint checks, smoke tests, and a second-build hash
comparison. A schema-valid bundle is necessary, but semantic known truths are
what catch plausible-looking wrong values.

## Related documentation

- `docs/COMPATIBILITY.md` — consumer compatibility policy
- `docs/INTEGRATION.md` — bundle-loading guidance
- `docs/PROVENANCE.md` — curated and derived value registry
- `docs/planning/v1_data_decisions.md` — v1 boundary and rejected assumptions
- `schemas/exemplars/` — one complete valid record shape per entity schema
