# srd-builder v1.0.1

**Status:** rejected exact artifact; preserved as immutable history (2026-08-19)

`1.0.1` contains source-correct data improvements, but it is not a valid
release under the compatibility policy ratified with `1.0.0`. Do not promote
or ratify this exact artifact. Its archive and Git tag remain immutable.

## Corrections

1. The generic spell-condition correction adds nine source-grounded links:
   Black Tentacles (`restrained`), Charm Person (`charmed`), Color Spray
   (`blinded`), Command (`prone`), Contagion (`stunned`, alongside its existing
   `blinded` link), Entangle (`restrained`), Holy Aura (`blinded`), Sleep
   (`unconscious`), and Telekinesis (`restrained`).
2. Cackle Fever now emits its complete long-rest recovery check: DC 13
   Constitution, end-of-long-rest repetition, `1d6` reduction of both relevant
   DCs, recovery when the DC reaches zero, and indefinite madness after three
   failed recovery saves.
3. The Wizard progression extraction-quality reproducer probes PDF index 51,
   the actual progression page, instead of index 52. The exact `1.0.1` test
   still uses an incorrect `y < 500` row filter and therefore does not exercise
   the actual hit at `y=543.3`. Emitted class data is unaffected.

All data corrections flow through the existing extracted prose and generic
parsers. No visual PDF transcription, record-name override, external data, or
consumer adapter is involved.

## Rejection reason

The ratified policy assigns optional schema additions to a package MINOR and
requires PATCH releases to retain identical schema shape. `1.0.1` added
disease recovery vocabulary while rewriting that policy to allow the same
change in a PATCH. A release cannot retroactively weaken the rule used to
classify itself.

The disease `4.2.0` schema also added `minProperties: 1` to the existing
`checks[].on_failure` object. Schema `4.1.0` accepted `on_failure: {}` while
the exact `4.2.0` artifact rejected it, so the change was narrowing rather than
strictly additive. Both defects are corrected in the subsequent `1.1.0`
candidate.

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

The pushed `v1.0.1` tag identifies this rejected artifact's source checkpoint;
it must not be moved or silently replaced. No Blackmoor change belongs to this
producer finding.
