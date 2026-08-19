# v1 Code-Health Audit — 2026-08-18

## Conclusion

No measured code-health issue blocks the SRD 5.1 release candidate. The audit
found and corrected two release-script defects: the bundle smoke test had a
stale documentation count, and the deterministic release check relied on Bash
4-only features while the supported local macOS shell is Bash 3.2. The latter
also scanned deterministic schema documentation for the word `timestamp`
instead of checking volatile fields in root dataset files.

This was intentionally a release-risk audit, not a pre-v1 architecture rewrite.

## Evidence

| Check | Result |
| --- | --- |
| Ruff formatting | 211 files formatted or already compliant |
| Ruff lint | Pass |
| mypy | Pass |
| Pre-commit | All configured hooks pass |
| Test collection | 816 tests; full suite passes with 11 configured skips |
| Strict bundle validation | 1,697 records, 0 schema failures |
| Cross-reference validation | 0 unresolved references |
| Dataset quality audit | 0 critical, 0 warning, 0 informational findings |
| Bundle smoke test | Pass; README, 18 schemas, and 3 named docs present |
| Deterministic release check | Pass; two builds byte-identical |
| Known-truths release gate | Pass |

The release check was executed by GNU Bash 3.2.57, the system Bash on the
development Mac. The repaired script now uses indexed arrays and falls back
from `sha256sum` to macOS `shasum -a 256`.

## Change-risk review

The candidate is a deliberately broad data-contract change: 76 tracked files
are modified across producer code, schemas, fixtures, tests, and documentation.
That breadth is expected for bringing all generated surfaces back into
agreement. Risk is reduced by regenerated fixtures/exemplars, exact known
truths, schema validation of every emitted record, and deterministic rebuilds.

The new bounded mechanics implementation is 303 lines and the shared condition
reference helper is 57 lines. Both are isolated post-processing surfaces with
focused tests. They do not introduce a generic rules engine or a cross-ruleset
abstraction.

## Deferred cleanup

Several large, pre-existing modules remain: `build.py` (1,543 lines),
`parse_monsters.py` (1,185), `assemble_equipment.py` (1,183),
`extraction_metadata.py` (1,082), and `indexer.py` (927). Their size raises
maintenance cost, but there is no failing gate or release defect that justifies
splitting them during the stability cut. Refactoring them should be separately
scoped and output-parity gated after v1.

One existing TODO remains in magic-item paragraph detection. It is a future
coverage improvement, not a known wrong-value or schema-contract failure in the
candidate.

The experimental module importer remains outside the stable v1 surface. Its
presence does not turn this release into Scribe or make its API a compatibility
promise.

## Remaining release risk

The unresolved risk is consumer fit, not local correctness: Blackmoor has not
yet imported this exact candidate bundle. That import must preserve the
producer-owned files byte-for-byte and classify any finding before changes are
made. The candidate should not be tagged `1.0.0` until that gate is complete.
