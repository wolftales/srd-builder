# v1.0.0 Release Handoff

**Checkpoint:** 2026-08-19
**Status:** `1.0.0` packaged from the exact ratified bundle contract
**Emitted builder version:** `1.0.0`

## Exact local artifact

Canonical archive:

`dist/srd-builder-1.0.0.tar.gz`

Archive SHA-256:

`06acc16beefce527d89b3a3dfc168bf083c5e27224e507b1612fe9d31db6ad7f`

Deterministic ruleset-bundle tree SHA-256:

`a7564430a928ca6b6222ae45d4571b08d1bc8acf96acb2f5b63af3f590210b62`

The archive has exactly two top-level entries: the complete `srd_5_1/`
ruleset bundle and its adjacent `build_report.json`. Producer version, Python
version, timestamp, and the tree fingerprint exist only in the adjacent report;
the ruleset bundle remains byte-deterministic and producer-version-neutral.

Two independent packaging runs produced the same archive digest. Verify before
review or import:

```sh
shasum -a 256 dist/srd-builder-1.0.0.tar.gz
```

The printed digest must match the recorded archive SHA-256. Never replace this
versioned archive with different contents.

## Scope boundary

This candidate changes SRD datafiles, schemas, producer validation, generated
documentation, and canonical release packaging only. It does not change a
Blackmoor importer, adapter, runtime, session shape, or installed ruleset.

There is no Blackmoor-shaped overlay archive. Blackmoor owns the mapping from
the canonical producer package to its installed ruleset layout. Do not unpack
the archive directly under `rulesets/` or merge individual JSON files by hand.

## Why the earlier candidates were rejected

Independent review found producer blockers in the supposedly complete data
contract. `0.40.1` remains immutable historical evidence and must not be
promoted. `0.40.2` corrected the substantive findings below, but its shipped
`docs/SCHEMAS.md` table still listed the five superseded schema versions. It
also remains immutable and rejected. `0.40.3` added the documentation correction
and drift gate, but independent review found four remaining producer-contract
defects. It remains immutable and rejected. `0.40.4` corrected those findings,
but its exact review found a bare nested lineage table reference, a stale schema
guide inside the canonical bundle, and an overbroad provenance-policy claim. It
also remains immutable and rejected. `0.40.5` corrected those three findings,
but recursive review found one escaped Unicode value in a nested schema and
inaccurate serialization examples. It also remains immutable and rejected.
`0.40.6` corrects that byte-format contract cluster.

The corrected line includes:

1. **Spell source fidelity.** Page-spanning spells were split at page boundaries;
   continuation prose could move into header blocks and disappear from emitted
   descriptions. The extractor now carries complete spell state across pages,
   filters structural footers, requires all header fields, and proves all 319
   emitted descriptions equal their ordered source spans.
2. **Spell mechanics honesty.** Source units and shapes now preserve miles,
   spheres, hemispheres, and `Special`. Component codes are parsed only from
   the component-code segment. Optional damage/save facts are emitted only when
   the bounded schema can represent the source without conflating outcomes.
3. **Attunement completeness.** `rule:magic_items/attunement` now contains all
   five source paragraphs from page 206, with live-PDF parity coverage.
4. **Canonical references.** Equipment weapon damage uses `damage:*` IDs;
   schema patterns require them; reference validation checks equipment and no
   longer accepts bare-ID fallback forms.
5. **Exact provenance.** Conditions, diseases, poison prose, merged poison
   records, extracted tables, and progression-derived tables now report the
   actual page or pages that supplied each record.
6. **Unambiguous bounded mechanics.** Cackle Fever separates its stress-triggered
   symptom check from the repeated recovery check. Damage at zero hit points
   expresses one failure for noncritical damage and two for a critical hit as
   mutually exclusive outcomes.
7. **Generated-contract and publication safety.** `DATA_DICTIONARY.md` is
   regenerated and drift-checked. Release packaging rejects existing outputs,
   build-report/bundle overlap, and publication races; incomplete temporary
   archives are cleaned up.
8. **Consumer documentation.** The integration guide no longer claims that
   equipment records embed weapon-property IDs; they contain normalized tokens.
9. **Shipped schema guide.** The wrapper example and complete current-version
   table in `docs/SCHEMAS.md` are generated from `meta.json`; envelope versions
   come from their schema files. Pre-commit and CI now reject drift in this
   shipped document.
10. **Reviewed spell mechanics.** Symbol now records successful-save half damage
    despite the source sentence's earlier `or`; Calm Emotions, Dispel Evil and
    Good, Protection from Evil and Good, Magnificent Mansion, and Scrying no
    longer claim condition applications they only suppress, prevent, reference,
    or apply to non-creature objects.
11. **Closed class feature graph.** Ability Score Improvement is preserved in
    every class extract, allowing all 63 progression occurrences to resolve to
    their existing class-owned feature records.
12. **Honest class provenance.** Each class carries its exact inclusive source
    span (Wizard reaches page 55), the classes wrapper covers pages 8–55, and
    `primary_abilities` is marked and documented as a registered SRD-profile
    inference rather than source-authored data. The derived proficiency-bonus
    table inherits the page and section of its extracted source table.
13. **Accurate universal-field documentation.** The generated dictionary now
    computes the real intersection of all 16 entity schemas (`id`, `name`, and
    `simple_name`) and no longer claims that `aliases` is universal.
14. **Canonical lineage table references.** The Dragonborn trait and its
    top-level reference both emit `table:draconic_ancestry`. The lineage schema
    constrains both surfaces to complete table IDs, and build-time validation
    rejects unresolved class or lineage table references.
15. **Fresh bundled documentation.** Bundle assembly runs again after generated
    documentation synchronization so copied docs and the adjacent fingerprint
    identify the same final tree. Tests and the release gate compare all three
    shipped documents byte-for-byte with their source copies.
16. **Accurate provenance policy.** Structured `_provenance` is promised only
    for the equipment cross-reference-glue representation. Registered
    `pdf_missing` transcriptions use registry entries plus their ordinary
    source/page/section/notes fields.
17. **Recursive JSON serialization stability.** Every bundled JSON file,
    including nested schemas and exemplars, must round-trip byte-identically
    through the documented `json.dumps(..., indent=2, ensure_ascii=False)`
    serializer. The sole escaped em dash is now literal, and consumer guidance
    accurately describes indented array output.

Affected record-schema versions are:

- condition `3.2.0`;
- class `3.1.0`;
- disease `4.1.0`;
- equipment `2.5.0`;
- lineage `2.2.0`;
- rule `3.4.0`; and
- spell `2.2.0`.

## Producer evidence

- 894 tests collected: 883 passed and 11 configured PDF/environment skips;
- all 1,697 records validate against the shipped schemas with 0 failures;
- build-time reference validation and the data-quality audit report 0 findings;
- live-PDF parity covers all spells, exact prose pages, poison pages, and all
  five Attunement paragraphs;
- production-bundle smoke checks pass;
- the deterministic two-build release check passes; and
- two independent canonical packaging runs produced the archive SHA-256 above.

## Ratification

Blackmoor independently reviewed the exact `0.40.6` archive and found no v1
blockers. Its recomputed archive and tree hashes matched, all producer and
installed files were byte-identical, all 1,697 records and 11,883 recursive ID
occurrences passed, and no hidden package-boundary transformation was required.

The final `1.0.0` build must preserve that ratified bundle contract. Producer
version and run identity may change only in the adjacent report; any bundle-tree
delta must be explained and revalidated before release.

## Instructions for final verification

Review the exact archive and report identified above. A producer finding blocks
this candidate only when it is:

1. wrong, missing, or reordered source data;
2. schema/output disagreement;
3. an unresolved internal reference;
4. incorrect or misleading source provenance; or
5. an undocumented compatibility requirement on the stable producer surface.

Consumer transformation, importer transaction behavior, runtime/session
behavior, and requests for a cross-ruleset abstraction are not producer gates.
They are outside this handoff; do not assign them to `srd-builder` or include
them in the candidate verdict.

## Publication boundary

Regenerate fixtures, exemplars, the complete bundle, and synchronized docs;
rerun pre-commit, the full suite, `make verify-ci`, bundle smoke, deterministic
release validation, and canonical packaging; then inspect the exact final
artifact and fingerprint. Commit, tag, and publish only with explicit
repository-release approval. The broader Scribe and cross-ruleset work remains
separate.
