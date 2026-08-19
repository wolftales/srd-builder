# Integration Guide for Bundle Consumers

`srd-builder` produces a self-contained SRD 5.1 data bundle for campaign
tools, game engines, VTTs, and analysis applications. Consumers should not need
to parse the PDF or duplicate producer corrections.

The producer guarantees deterministic bundle bytes for the same source,
schema-valid records, source provenance, resolving internal references, and a
documented compatibility policy. Consumers own application-specific behavior
and should preserve the imported bundle unchanged.

<!-- AUTO-SYNC:int:bundle-header START -->
## Bundle Layout (v1.0.1)
<!-- AUTO-SYNC:int:bundle-header END -->

<!-- AUTO-SYNC:int:bundle-tree START -->
```
dist/
├── build_report.json           # Adjacent, non-deterministic build report
├── data_quality_report.json    # Adjacent release-audit report
└── srd_5_1/                    # Byte-deterministic consumer bundle
    ├── README.md               # Generated from meta.json
    ├── meta.json               # Dataset + schema manifests
    ├── index.json              # Cross-dataset lookup maps
    ├── ability_scores.json        # 6     (schema v1.0.0)
    ├── classes.json               # 12    (schema v3.1.0)
    ├── conditions.json            # 15    (schema v3.2.0)
    ├── damage_types.json          # 13    (schema v1.2.0)
    ├── diseases.json              # 3     (schema v4.2.0)
    ├── equipment.json             # 259   (schema v2.5.0)
    ├── features.json              # 245   (schema v4.1.0)
    ├── lineages.json              # 13    (schema v2.2.0)
    ├── magic_items.json           # 240   (schema v3.1.0)
    ├── monsters.json              # 317   (schema v2.3.0)
    ├── poisons.json               # 14    (schema v3.0.0)
    ├── rules.json                 # 168   (schema v3.4.0)
    ├── skills.json                # 18    (schema v1.0.0)
    ├── spells.json                # 319   (schema v2.2.0)
    ├── tables.json                # 44    (schema v3.2.0)
    ├── weapon_properties.json     # 11    (schema v1.0.0)
    ├── schemas/                # Record/envelope schemas + exemplars
    └── docs/                   # COMPATIBILITY, DATA_DICTIONARY, SCHEMAS
```
<!-- AUTO-SYNC:int:bundle-tree END -->

<!-- AUTO-SYNC:int:totals START -->
**Totals shipped:** 16 datasets, 1,697 items.
<!-- AUTO-SYNC:int:totals END -->

`dist/srd_5_1/` is the consumer import and distribution unit. `dist/build_report.json` and
`dist/data_quality_report.json` are adjacent producer reports and are not part
of the deterministic bundle hash.

## Load `meta.json` first

`meta.json` is the authoritative manifest. Do not hard-code file names, item
counts, schema versions, or a list of datasets in a loader.

```python
import json
from pathlib import Path

bundle = Path("dist/srd_5_1")
meta = json.loads((bundle / "meta.json").read_text(encoding="utf-8"))

pdf_hash = meta["build"]["pdf_hash"]
schema_versions = meta["schemas"]

datasets = {}
for name, entry in meta["datasets"].items():
    document = json.loads((bundle / entry["file"]).read_text(encoding="utf-8"))
    items = document["items"]
    if len(items) != entry["count"]:
        raise ValueError(f"{name}: expected {entry['count']} records, got {len(items)}")
    datasets[name] = items
```

Every dataset has the same top-level shape: `_meta` plus `items`. The `_meta`
block records source identity, ruleset, record-schema version, source pages,
PDF hash, item count, and extraction warnings. Producer identity is deliberately
external to the bundle.

## Treat IDs as opaque

Every record has an exact `id`; most also expose `name` and `simple_name` for
display and search. Use `id` for references and equality. Do not split it to
infer type, ownership, or behavior.

The current bundle intentionally retains several source taxonomies:

- monster-family records may use `monster:`, `creature:`, or `npc:`;
- mundane equipment, magic items, and poisons use separate prefixes; and
- owner-qualified feature IDs contain more than one colon.

To enumerate a dataset, read its `items` array. To resolve a reference, look up
the exact ID. Prefix matching is appropriate only when the application truly
wants that source subset.

```python
entities_by_id = {
    record["id"]: record
    for records in datasets.values()
    for record in records
    if "id" in record
}

damage_type = entities_by_id["damage:fire"]
```

Changing IDs after v1 requires a MAJOR producer release and a migration note.

## Cross-references worth using

The bundle includes source-grounded references rather than requiring name
joins. Important examples include:

- `skill.ability_id`;
- `spell.effects.damage.type_id` and `spell.effects.conditions`;
- `class.table_roles`, `class.progression[].feature_ids`, and proficiency refs;
- disease, poison, spell, and rule condition IDs;
- equipment damage type IDs; and
- table and feature references on lineages/classes.

`equipment.properties` contains normalized weapon-property tokens such as
`finesse` and `light`, not typed IDs. Consumers may resolve those tokens against
`weapon_properties.items[].simple_name`, but must not assume an `id` field was
embedded in the equipment record.

The producer's release audit checks reference closure. Consumers should still
fail clearly if a required reference is missing rather than silently matching
by display name.

## Use `index.json` for discovery

`index.json` provides per-dataset lookup maps, one global `entities` registry,
cross-reference indexes, aggregate statistics, and a small `aliases` migration
map for terminology such as `race` → `lineage`.

Entity aliases are not emitted as alternate stable IDs. They support lookup and
terminology migration only. If a consumer needs a custom index, build it in
consumer storage and do not write it back into the producer bundle.

## Structured mechanics are opt-in

The source prose remains canonical context. Structured mechanics are additive
facts that a consumer may execute when it recognizes the schema version.

- spells carry bounded damage/save/area/condition effects;
- poisons and diseases carry typed saves, durations, conditions, infection,
  contagion, and recurring checks where supported;
- `rule.mechanics` initially covers falling, rests, death/dying,
  stabilization, and attunement; and
- Potion of Healing carries its four healing options as typed effects.

Unknown or unsupported mechanics are absent, not defaulted. Do not treat a
missing mechanics block as “the rule has no effect”; read the preserved prose or
decline execution.

## Validate against shipped schemas

Each dataset maps to a record-schema version in `meta.json.schemas`, and the
matching schema file ships under `schemas/`. The producer validates every item,
not the dataset wrapper, against these record schemas.

For full-bundle validation, use the producer command:

```bash
python -m srd_builder.utils.validate --ruleset srd_5_1
```

In a consumer, choose the schema named by the dataset-to-schema mapping in the
manifest/documentation, then validate every member of `items`. Validate
`meta.json` separately with `meta.schema.json`.

## Preserve producer-owned bytes

Do not reformat, normalize, or regenerate imported JSON, schemas, exemplars, or
bundle documentation. Exclude the imported path from tree-wide formatters.

```text
# Producer-owned bundle — preserve byte identity
rulesets/srd_5_1/data/**
rulesets/srd_5_1/build_report.json
```

Copy the adjacent `build_report.json` without placing it inside the data
directory. Verify its `bundle_tree_sha256` before installation; it binds the
reported producer version to the exact imported bytes.

## Versions and upgrades

Consumers should track:

| Version | Location | Meaning |
| --- | --- | --- |
| Producer | adjacent `build_report.json.builder_version` | Release that produced the bundle |
| Bundle bytes | adjacent `build_report.json.bundle_tree_sha256` | Exact portable tree fingerprint |
| Record schema | `meta.json.schemas`, dataset `_meta.schema_version` | Contract for one record type |
| Source identity | `meta.json.build.pdf_hash`, dataset `_meta.pdf_sha256` | Exact input PDF |

Upgrade workflow:

1. Import the new bundle without modifying it.
2. Compare the adjacent report's producer version/fingerprint, schema versions, and PDF hash.
3. Validate all records and manifest counts.
4. Run consumer tests against the exact imported bytes.
5. For any MAJOR change, follow the producer migration note.

The complete compatibility rules are in `docs/COMPATIBILITY.md`.

## Provenance and reporting defects

Normal extracted records carry `source` and `page`. Values transcribed or
derived outside the current extractor are registered in `docs/PROVENANCE.md`
with their reason, test, and removal trigger.

When reporting a producer defect, include:

- adjacent `build_report.json.builder_version` and `bundle_tree_sha256`;
- the dataset and record ID;
- the dataset `_meta.schema_version`;
- the relevant source page; and
- whether the failure is wrong data, missing structure, unresolved reference,
  or consumer-specific behavior.
