# srd-builder v1.0 Release Contract

**Status:** `1.0.0` ratified; exact `1.0.1` rejected and preserved; corrected `1.1.0` released and tagged

**Release objective:** Publish a trustworthy, documented, stable SRD 5.1
dataset bundle that a real consumer can import without private knowledge of the
builder.

## Decision

Finish the public `srd-builder` project at v1.0 before continuing the broader
Scribe work. The v1 release completes the existing SRD 5.1 promise. It does not
attempt to solve general RPG extraction or ratify a universal rules model.

The private Scribe work should inherit from the public v1 tag. Until a Scribe
repository is created, its research checkpoints live outside this repository
under `tome/work/scribe-research/`.

## Stable surface at v1

The v1 compatibility promise covers the generated SRD 5.1 bundle:

- bundle layout and deterministic serialization;
- `meta.json`, its dataset/schema manifests, and the adjacent producer report;
- the 16 shipped dataset envelopes and their schemas;
- entity identifiers and emitted cross-references;
- source identity and provenance represented in the bundle;
- generated consumer documentation and exemplars; and
- the compatibility and release-validation policies.

The stable surface does **not** include Python implementation modules, raw
intermediate extraction formats, tests, planning fixtures, or
`srd_builder.module_import`. Module import is an experimental prototype and has
no v1 consumer compatibility promise.

## In scope

### 1. Restore bundle trust

Resolve the source-grounded defects from the Blackmoor full-bundle audit:

- incorrect spell save outcomes;
- schema/output drift for poison damage and monster records;
- malformed slugs and invisible display-name hyphens;
- Sight Rot's missing infection save;
- incomplete poison save, condition, and duration extraction; and
- other exact-value defects found while verifying those paths.

Regression tests must assert semantic values, not only schema validity.

### 2. Finish the existing data contract

- Classify every schema property with 0% population as supported, reserved,
  internal, or retracted; no field may remain an unexplained promise.
- Keep one active producer path per dataset and retire replaced paths only when
  output, schema, fixtures, tests, and bundle agree.
- Decide known entity-identity splits and malformed derived identifiers before
  those identifiers become stable. The v1 decision is to fix malformed IDs but
  retain existing namespaces as opaque, source-local keys; consolidation is a
  future MAJOR migration. See [v1_data_decisions.md](v1_data_decisions.md).
- Resolve every emitted internal reference or explicitly identify it as
  external.
- Add the high-value links and types where the facts already ship, including
  class-table roles, class progression feature references, machine-readable
  proficiency references, magic-item categories, and the source's weather
  ladders.

### 3. Prove a bounded SRD 5.1 mechanics contract

Structured mechanics added for v1 are explicitly an SRD 5.1 contract. They are
not presented as a universal RPG vocabulary.

Use a small representative set to prove shared value, duration, check, outcome,
cost, and effect shapes without entity-specific escape hatches:

- Hold Person;
- Assassin's Blood, Crawler Mucus, and Torpor;
- Cackle Fever;
- falling;
- death and dying;
- short and long rests;
- unarmored armor class, if the supplied SRD contains source evidence;
- Potion of Healing; and
- attunement limits and timing.

Preserve source prose beside structured facts. Every structured value must be
traceable to SRD 5.1 text or marked as a ruleset default. Unknown values remain
absent rather than inferred.

### 4. Harden the release

- Perform the planned pre-v1 code-health audit, constrained to measured cleanup
  and release risk rather than new architecture.
- Rebuild deterministically and validate every dataset against its shipped
  schema.
- Bring version, roadmap, compatibility, integration, provenance, and generated
  bundle documentation into agreement.
- Publish a release candidate and have Blackmoor import that exact bundle.

## Explicitly out of scope

The following must not delay v1:

- SRD 5.2.1 extraction or migration;
- BRP, Rivers of London, SHIFT, World of Darkness, or Cyberpunk support;
- a universal cross-ruleset data model;
- generalized document or module extraction;
- AI-assisted ingestion and human-review workflows;
- Blackmoor-specific runtime or session-state behavior;
- a universal equipment capability ecosystem; and
- expanding the experimental module importer.

External-ruleset surveys may reveal a 5e assumption, but they cannot by
themselves add a v1 feature. A v1 change still needs SRD 5.1 evidence or a
consumer-contract correctness reason.

## Release work order

### Wave 1: correctness and trust

1. Fix Tier 1 wrong values and Tier 2 schema drift.
2. Complete the bounded poison and disease migrations.
3. Add build-time reports for schema population and drift.
4. Decide all currently unexplained 0%-population fields.

### Wave 2: identity, references, and bounded mechanics

1. Land the entity-identity decision and consumer guidance.
2. Add the already-shipped links and types selected above.
3. Prove and populate the representative mechanics records.
4. Verify reference closure and provenance.

### Wave 3: release hardening

1. Run and resolve the pre-v1 audit.
2. Cut immutable candidate `0.40.1` and review it unchanged with Blackmoor.
3. Preserve rejected `0.40.1`, address only release-blocking producer findings
   in `0.40.2`, and review that exact corrected archive.
4. Preserve rejected `0.40.2`, correct its stale shipped schema-version table
   and add a drift gate in `0.40.3`, then review that exact archive.
5. Preserve rejected `0.40.3`, correct its four remaining producer-contract
   findings in `0.40.4`, then review that exact archive.
6. Preserve rejected `0.40.4`, correct its lineage reference, bundled guide,
   and provenance-policy findings in `0.40.5`, then review that exact archive.
7. Preserve rejected `0.40.5`, correct its recursive JSON byte-format and
   serialization-documentation findings in `0.40.6`, then review that archive.
8. Re-run all release gates and publish `1.0.0`.

## Release gates

v1.0 is ready only when:

- all active code, schemas, fixtures, generated artifacts, exemplars, indexes,
  and docs describe the same contract;
- all classified correctness findings are fixed or explicitly rejected with
  source evidence;
- no schema field remains both 0%-populated and unclassified;
- all emitted internal references resolve;
- structured mechanics trace to source prose or a marked ruleset default;
- `pre-commit run -a`, the full test suite, `make verify-ci`, the smoke test,
  and the deterministic release check pass;
- Blackmoor imports the exact release-candidate bundle with no unresolved
  release-blocking producer-contract findings; and
- release notes state the stable surface, migrations, and non-goals.

### Ratified gate evidence (2026-08-19)

- 894 tests collected: 883 pass with 11 configured PDF/environment skips.
- `pre-commit run --all-files` passes, including Ruff and mypy.
- The CI-equivalent gate passes formatting, linting, documentation sync, tests,
  strict schema validation, and the data-quality audit.
- 1,697 records validate against the shipped schemas with 0 failures.
- The quality audit reports 0 critical, 0 warning, and 0 informational findings.
- The production-bundle smoke test passes with all expected schemas and docs.
- The deterministic release check passes on macOS Bash 3.2: two builds are
  byte-identical, item counts match, and known truths pass.

Blackmoor imported the exact `0.40.6` artifact and independently ratified it
with no unresolved producer-contract blocker. The final `1.0.0` work is a fresh
versioned rebuild and verification of that ratified contract.

Candidate versions are ordinary three-part versions. `0.40.0` identified the
first v1 candidate but exposed producer-version leakage inside the bundle;
`0.40.1` is an immutable rejected candidate. `0.40.2` corrected its producer
findings but retained stale versions in the shipped `docs/SCHEMAS.md` table, so
it is also rejected and immutable. `0.40.3` corrected that document and added a
drift gate, but review found four remaining producer-contract defects. `0.40.4`
corrected those findings, but review found one bare nested lineage reference,
one stale document copied into the bundle, and one false provenance-policy
claim. `0.40.5` corrected those findings, but recursive review found one escaped
Unicode value in a nested schema plus inaccurate serialization documentation.
`0.40.6` corrected that byte-format cluster without changing consumer-owned
import behavior and passed independent whole-artifact ratification. The final
rebuilt and revalidated artifact is `1.0.0`. The same version must never
identify two different reports or bundle contents.

## Post-v1 checkpoint

After the public tag:

1. Preserve `srd-builder` as the stable public SRD producer and maintenance
   line.
2. Create the private Scribe repository from the v1 tag or retain its history in
   another explicit, documented way.
3. Move generalized extraction, module integration, cross-ruleset formats, and
   the survey program into Scribe.
4. Decide separately whether SRD 5.2.1 is a public `srd-builder` follow-up, a
   Scribe profile, or a shared boundary project. It is not a v1 blocker.
