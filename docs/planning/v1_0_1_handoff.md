# v1.0.1 Dataset Review Handoff

**Checkpoint:** 2026-08-19
**Status:** rejected exact artifact; preserved and superseded by `1.1.0`
**Scope:** srd-builder-owned SRD datafiles and their producer contract only

## Exact candidate

Review this archive:

`dist/srd-builder-1.0.1.tar.gz`

Archive SHA-256:

`853215e8b97503ea6c32bea297bc2ff2e0727139c49c376c9eadaeec7c67c9b2`

Bundle-tree SHA-256:

`4c97e2a2ced21771ba52e296596e7d170c59f575aef66daf862421c6f1efb0fc`

The archive contains one adjacent `build_report.json` and one portable
`srd_5_1/` tree. Its persistent byte-identical snapshot is
`archive/dist_versions/srd_5_1_20260819_v1.0.1/`.

## Baseline

The ratified `1.0.0` baseline remains available as
`dist/srd-builder-1.0.0.tar.gz`:

- archive SHA-256:
  `06acc16beefce527d89b3a3dfc168bf083c5e27224e507b1612fe9d31db6ad7f`;
- bundle-tree SHA-256:
  `a7564430a928ca6b6222ae45d4571b08d1bc8acf96acb2f5b63af3f590210b62`.

## Actual delta

Ten bundle files differ from `1.0.0`. The substantive data changes are:

- `spells.json`: nine spells gain source-correct condition links: Black
  Tentacles, Charm Person, Color Spray, Command, Contagion, Entangle, Holy
  Aura, Sleep, and Telekinesis;
- `diseases.json`: Cackle Fever gains its structured long-rest recovery check;
- `schemas/disease.schema.json`: additive `4.2.0` recovery terms; and
- `index.json`: recomputed relationships for the added spell condition.

The remaining changed files are regenerated envelope, exemplar, README, and
documentation consequences of those source changes and an invalid attempt to
weaken the ratified PATCH/schema-MINOR policy. The Wizard page correction is
test-only, but its exact `1.0.1` row filter still misses the real row at
`y=543.3`; bundle class records are unchanged.

## Rejection

This exact artifact violates the `1.0.0` compatibility contract: it adds
optional schema vocabulary in a PATCH and rewrites the policy governing that
classification. Its disease schema also narrows the previously valid
`on_failure: {}` shape. Preserve the hashes above as rejected evidence; do not
ratify, replace, or move the `v1.0.1` tag.

## Producer evidence

- 896 tests collected: 885 passed, 11 configured skips;
- 1,697 records, zero schema failures;
- zero reference or quality findings;
- all generated documentation and exemplars in sync;
- complete bundle smoke and deterministic release checks pass; and
- two packaging runs are byte-identical.

## Review boundary

This artifact has been rejected for producer-owned compatibility findings.
Any later audit should treat the verdict as historical evidence rather than a
new candidate review.

Do not assign Blackmoor importer, replacement, rollback, runtime/session, or
consumer-adapter behavior to srd-builder. No PDF-inspection shortcut was used:
the new values are parsed from the existing extracted source prose through the
normal production pipeline.
