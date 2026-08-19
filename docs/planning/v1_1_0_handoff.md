# v1.1.0 Dataset Review Handoff

**Checkpoint:** 2026-08-19
**Status:** released and tagged `v1.1.0`
**Scope:** srd-builder-owned SRD datafiles and producer contract only

## Exact artifact

Review:

`dist/srd-builder-1.1.0.tar.gz`

Archive SHA-256:

`8ba1fbdfd9b1822334847ae99d542728e46bb8448e00ef25ec825f3d08b4fc14`

Bundle-tree SHA-256:

`873a4da3d1863f90fe74e48ac5ead7b7b01090fcd056241c56d62598e428e51f`

The archive contains one adjacent `build_report.json` and one portable
`srd_5_1/` tree. The byte-identical persistent snapshot is
`archive/dist_versions/srd_5_1_20260819_v1.1.0/`.

## Baselines

- Ratified `1.0.0`: archive
  `06acc16beefce527d89b3a3dfc168bf083c5e27224e507b1612fe9d31db6ad7f`,
  tree `a7564430a928ca6b6222ae45d4571b08d1bc8acf96acb2f5b63af3f590210b62`.
- Rejected immutable `1.0.1`: archive
  `853215e8b97503ea6c32bea297bc2ff2e0727139c49c376c9eadaeec7c67c9b2`,
  tree `4c97e2a2ced21771ba52e296596e7d170c59f575aef66daf862421c6f1efb0fc`.

Do not move or replace the pushed `v1.0.1` tag. It identifies rejected
historical evidence.

## Review focus

The source-correct Cackle Fever and nine-spell data changes are identical to
the values already validated in `1.0.1`. Relative to that exact artifact, the
substantive contract changes are:

1. `docs/COMPATIBILITY.md` restores the operative MINOR/PATCH section
   byte-for-byte to the ratified `1.0.0` policy and corrects stale pre-1.0
   wording without altering the policy.
2. `schemas/disease.schema.json` advances from rejected `4.2.0` to corrected
   `4.3.0` and removes the narrowing
   `checks[].on_failure.minProperties` constraint. Disease schema remains
   additive relative to ratified `4.1.0` and accepts that compatibility
   boundary. Generated envelope, dataset metadata, exemplar, and schema
   documentation files reflect the unambiguous new schema identity.

Producer-source corrections outside the bundle make the Wizard reproducer
inspect its actual L20 row and add backward-schema coverage. Release notes now
enumerate all nine spell links: Black Tentacles, Charm Person, Color Spray,
Command, Contagion, Entangle, Holy Aura, Sleep, and Telekinesis.

Exactly seven bundle files differ from rejected `1.0.1`: `README.md`,
`diseases.json`, `docs/COMPATIBILITY.md`, `docs/DATA_DICTIONARY.md`,
`docs/SCHEMAS.md`, `meta.json`, and `schemas/disease.schema.json`. The disease
record items themselves and all spell records are byte-equivalent in value;
the `diseases.json` delta is its schema-version envelope metadata.

## Evidence

- 897 tests collected: 886 passed, 11 configured skips;
- all three archived `1.0.0` disease records validate under schema `4.3.0`;
- the `4.1.0`-valid `on_failure: {}` counterexample is regression-tested;
- 1,697 emitted records, zero schema failures;
- zero reference or quality findings;
- generated documentation and exemplars are synchronized;
- bundle smoke and deterministic release checks pass; and
- two packaging runs are byte-identical.

## Ownership boundary

Accept or reject this release only for producer-owned data, schema,
provenance, documentation, deterministic packaging, or stable-contract
findings. Blackmoor importer, replacement, rollback, runtime/session, and
consumer-adapter behavior remain out of scope. No PDF-inspection shortcut was
used to augment data.
