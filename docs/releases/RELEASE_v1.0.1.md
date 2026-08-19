# srd-builder v1.0.1

**Status:** complete local release artifact (2026-08-19)

`1.0.1` is a source-fidelity patch over the ratified `1.0.0` SRD 5.1
producer contract. It keeps the same archive layout, 16 datasets, 1,697
records, entity identifiers, and consumer-owned integration boundary.

## Corrections

1. Black Tentacles now emits `condition:restrained`. The generic condition
   parser no longer treats an `until the spell ends` duration clause as if it
   negated the condition applied earlier in the same sentence.
2. Cackle Fever now emits its complete long-rest recovery check: DC 13
   Constitution, end-of-long-rest repetition, `1d6` reduction of both relevant
   DCs, recovery when the DC reaches zero, and indefinite madness after three
   failed recovery saves.
3. The Wizard progression extraction-quality reproducer now probes PDF index
   51, the actual progression page, instead of index 52. This changes the test,
   not emitted class data.

All data corrections flow through the existing extracted prose and generic
parsers. No visual PDF transcription, record-name override, external data, or
consumer adapter is involved.

## Compatibility

The package remains a PATCH because these changes complete mechanics in
existing records and do not add a ruleset profile, dataset, entity type, or
broad consumer capability. The independently versioned disease schema moves
from `4.1.0` to additive `4.2.0` to describe optional recovery-check terms.
Previously valid disease records remain valid. Package `1.1.0` remains
available for a material compatible expansion such as SRD 5.2.1 support.

## Exact artifact

- Archive: `dist/srd-builder-1.0.1.tar.gz`
- Archive SHA-256:
  `853215e8b97503ea6c32bea297bc2ff2e0727139c49c376c9eadaeec7c67c9b2`
- Bundle-tree SHA-256:
  `4c97e2a2ced21771ba52e296596e7d170c59f575aef66daf862421c6f1efb0fc`
- Persistent snapshot:
  `archive/dist_versions/srd_5_1_20260819_v1.0.1/`

The preserved `1.0.0` archive remains byte-identical at SHA-256
`06acc16beefce527d89b3a3dfc168bf083c5e27224e507b1612fe9d31db6ad7f`.

## Verification

- 896 tests collected: 885 passed and 11 configured PDF/environment skips;
- all 1,697 records validate against the shipped schemas with zero failures;
- reference validation and the data-quality audit report zero findings;
- pre-commit, live-PDF provenance tests, bundle smoke, and the seven-stage
  producer gate pass;
- deterministic release validation passes; and
- two independent packaging runs produce the archive digest above.

No commit, tag, push, publication, or Blackmoor change is part of this local
release checkpoint.
