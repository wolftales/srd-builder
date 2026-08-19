# srd-builder v1.1.0

**Status:** released (2026-08-19)

`1.1.0` is the correctly classified additive release for the source-correct
mechanics first packaged in rejected `1.0.1`. It preserves the ratified
`1.0.0` bundle layout, 16 datasets, 1,697 records, identifiers, and
consumer-owned integration boundary.

## Additive data changes from 1.0.0

- Cackle Fever structures its complete long-rest recovery procedure: DC 13
  Constitution, end-of-long-rest repetition, `1d6` reduction of the recovery
  and symptom-check DCs, recovery when the DC reaches zero, and indefinite
  madness after three failed recovery saves.
- Nine spells gain source-grounded condition links: Black Tentacles
  (`restrained`), Charm Person (`charmed`), Color Spray (`blinded`), Command
  (`prone`), Contagion (`stunned`, alongside its existing `blinded` link),
  Entangle (`restrained`), Holy Aura (`blinded`), Sleep (`unconscious`), and
  Telekinesis (`restrained`).
- Disease schema `4.3.0` adds optional recovery-check vocabulary for those
  mechanics.

All values flow from the existing extracted source prose through generic
parsers. No visual PDF transcription, record-name override, external data, or
consumer adapter is involved.

## Corrections from rejected 1.0.1

- The operative MINOR/PATCH policy is restored byte-for-byte to the section
  ratified with `1.0.0`: optional schema vocabulary is MINOR; PATCH retains
  identical schema shape.
- Rejected disease schema `4.2.0` remains bound to exact `1.0.1`. Corrected
  schema `4.3.0` removes `minProperties: 1`; the current schema
  therefore continues to accept the `on_failure: {}` shape valid under
  disease schema `4.1.0`.
- A regression test pins that compatibility boundary, and all three archived
  `1.0.0` disease records validate against schema `4.3.0`.
- The Wizard L20 extraction reproducer checks the actual row at `y≈543`, first
  proving the singular extraction is present and then proving the plural is
  absent.
- Release documentation discloses all nine spell-condition changes and marks
  exact `1.0.1` as rejected immutable history.

The source-correct record content is unchanged from exact `1.0.1`; additional
bundle deltas are limited to the restored compatibility guide and regenerated
schema-version consequences of disease `4.3.0`.

## Exact artifact

- Archive: `dist/srd-builder-1.1.0.tar.gz`
- Archive SHA-256:
  `8ba1fbdfd9b1822334847ae99d542728e46bb8448e00ef25ec825f3d08b4fc14`
- Bundle-tree SHA-256:
  `873a4da3d1863f90fe74e48ac5ead7b7b01090fcd056241c56d62598e428e51f`
- Persistent snapshot:
  `archive/dist_versions/srd_5_1_20260819_v1.1.0/`

## Verification

- 897 tests collected: 886 passed and 11 configured PDF/environment skips;
- all 1,697 records validate against the shipped schemas with zero failures;
- reference validation and the data-quality audit report zero findings;
- pre-commit, live-PDF provenance tests, bundle smoke, and all seven producer
  stages pass;
- deterministic release validation passes; and
- two independent packaging runs produce the archive digest above.

This release is committed and tagged `v1.1.0`. Exact `1.0.1` and its pushed
tag remain unchanged: `v1.0.1` continues to identify the rejected artifact.
No Blackmoor change is part of this release.
