# v1.0.1 Dataset Review Handoff

**Checkpoint:** 2026-08-19
**Status:** packaged and locally verified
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

## Intended delta

Ten bundle files differ from `1.0.0`. The substantive data changes are:

- `spells.json`: Black Tentacles gains the resolving
  `condition:restrained` effect;
- `diseases.json`: Cackle Fever gains its structured long-rest recovery check;
- `schemas/disease.schema.json`: additive `4.2.0` recovery terms; and
- `index.json`: recomputed relationships for the added spell condition.

The remaining changed files are regenerated envelope, exemplar, README, and
documentation consequences of those source changes and the clarified package
PATCH/schema-MINOR policy. The Wizard page correction is test-only and does
not change bundle class records.

## Producer evidence

- 896 tests collected: 885 passed, 11 configured skips;
- 1,697 records, zero schema failures;
- zero reference or quality findings;
- all generated documentation and exemplars in sync;
- complete bundle smoke and deterministic release checks pass; and
- two packaging runs are byte-identical.

## Review boundary

Accept or reject this artifact only for producer-owned findings: incorrect or
missing source data, schema/output disagreement, unresolved references,
misleading provenance, nondeterminism, unsafe archive shape, or undocumented
consumer requirements on the stable datafile surface.

Do not assign Blackmoor importer, replacement, rollback, runtime/session, or
consumer-adapter behavior to srd-builder. No PDF-inspection shortcut was used:
the new values are parsed from the existing extracted source prose through the
normal production pipeline.
