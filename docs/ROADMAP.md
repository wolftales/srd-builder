# 🧭 SRD-Builder — Roadmap (PDF ➜ JSON)

As of **v0.1.0**, the builder guarantees a stable directory layout,
writes a deterministic `build_report.json`, and records an optional
`pdf_sha256` when a source PDF is present. Data extraction begins in v0.2.0,
but the long-term vision remains: ingest **source PDFs** under
`rulesets/<ruleset>/raw/*.pdf` and produce **deterministic JSON datasets** in
multiple stages.

```
PDF  ─►  text extraction  ─►  raw JSON (verbatim blocks)
        rulesets/<ruleset>/raw/extracted/monsters_raw.json
                       │
                       ▼
            parse_monsters.py (field mapping)
                       ▼
            postprocess/ (clean & normalize)
                       ▼
            dist/<ruleset>/data/monsters.json  ← clean, deterministic output
```

---

## 📊 Milestone Status

**Completed:**
- ✅ v0.1.0 — Foundation (infrastructure & tooling)
- ✅ v0.2.0 — End-to-End Pipeline (fixture-based validation)
- ✅ v0.3.0 — PDF Extraction (296 monsters from PDF)
- ✅ v0.4.0 — Structured Fields (AC, HP parsing)
- ✅ v0.5.0 — Equipment Dataset (111 items)
- ✅ v0.5.1 — Action Parsing & Ability Modifiers (structured combat)
- ✅ v0.6.2 — Spells Dataset (319 spells)
- ✅ v0.7.0 — Reference Tables (23 tables + indexer)
- ✅ v0.8.0 — Lineages Dataset (13 lineages)
- ✅ v0.8.1 — Alias System & PDF Metadata
- ✅ v0.8.2 — Classes Dataset (12 classes)
- ✅ v0.8.3 — Equipment Cleanup (proficiency field)
- ✅ v0.8.4 — Character Creation Blockers (ability modifiers, range structure)
- ✅ v0.8.5 — Spell Enhancements (healing 100%, AOE +43%)
- ✅ v0.8.6 — Spell Duration Restructure (concentration discoverability)
- ✅ v0.9.0 — Text-Based Table Extraction (coordinate breakthrough)
- ✅ v0.9.1 — Equipment Tables Expansion (adventure gear, tools, containers)
- ✅ v0.9.2 — Equipment Tables Complete (37 tables total)
- ✅ v0.9.3 — Text Parser Refactor & Migration Tools (utilities + migration guide)
- ✅ v0.9.4 — Migrate CALCULATED Tables (ability_scores_and_modifiers to PDF extraction)
- ✅ v0.9.5 — Pattern-Based Architecture Refactor (table_metadata + extraction engines)
- ✅ v0.9.6 — TOC & Page Index (PAGE_INDEX module with 23 sections, 24 reference tables)
- ✅ v0.9.7 — Migrate REFERENCE Tables (travel_pace, size_categories extracted; non-SRD tables removed)
- ✅ v0.9.8 — Migrate CLASS_PROGRESSIONS (12 class tables to PDF extraction)
- ✅ v0.9.9 — Equipment Assembly & Table Migration (Part 1: Table migration ✅ complete; Part 2: Equipment assembly ✅ complete; Part 3: Descriptions & enhancements ✅ complete)
- ✅ v0.10.0 — Conditions Dataset (15 conditions from Appendix PH-A, prose extraction framework)
- ✅ v0.11.0 — Features Dataset (246 class features + lineage traits extracted from PDF)
- ✅ v0.12.0 — Appendix MM-B: NPCs (21 nonplayer characters, indexed separately)
- ✅ v0.13.0 — Appendix MM-A: Misc Creatures (95 creatures, indexed separately)
- ✅ v0.14.0 — Architecture Refinement (deterministic metadata, modular postprocessing, code quality)
- ✅ v0.15.0 — Module Reorganization (assemble/, parse/, extract/ structure)
- ✅ v0.15.1 — Spell Refactoring (paragraph arrays, font metadata, complexity reduction)
- ✅ v0.15.2 — Monster Refactoring (paragraph arrays for traits/actions)
- ✅ v0.16.0 — Magic Items Dataset (240 items, schema v1.1.0 with full metadata)

**In Progress:**
- 🔄 v0.17.0 — Rules Dataset (next milestone)
- 🔍 **API Structure Research** — Analyzing dnd5eapi.co, 5e-bits, Open5e data models

**Planned:**
- 📖 v0.18.0 — Modular Refactor (7 datasets to modular pattern) ✅ **COMPLETE**
- 🛠️ v0.18.1 — Dependency Audit (update all dependencies to latest, verify versions) ✅ **COMPLETE**
- 🔗 v0.19.0 — Cross-Reference Enhancement (inline references with type_id fields)
- 📚 v0.20.0 — Atomic Reference Datasets (skills, damage_types, ability_scores)
- 🎨 v0.21.0 — Third-Party Review & Feedback (external validation before v1.0)
- 🧰 v0.22.0 — Python 3.14, dynamic versioning, dependency updates, README refresh
- 🩹 v0.22.1 — Editable install fix (packages.find for all subpackages, setuptools compat mode for Python 3.14)
- 🩹 v0.22.2 — macOS iCloud workaround (clear UF_HIDDEN on .venv during make init so editable .pth loads)
- 🧹 v0.23.0 — Pre-v1.0 audit & cleanup: dynamic bundle README, complete schema coverage (all 16), inventory manifest in meta.json, archive consolidation, repo cruft removal
- � v0.24.0 — Data-quality audit script; footer/control-char/damage-type fixes; meta.json datasets block
- 🆔 v0.25.0 — Owner-qualified feature IDs (`feature:{owner}:{name}` + `owner_id`); equipment ID normalization; clean cross-ref audit
- 🧬 v0.26.0 — Generated schema exemplars in bundle (replaces docs/templates/); `docs/PROVENANCE.md` registry; `tests/test_pdf_provenance.py` reproducer framework (lineage "PDF corrupted" claim DISPROVEN); dead `extraction/reference_data.py` removed
- 🔬 v0.26.1 — `utils/pdf_probe.py` shared PDF text-probe primitive; spell-class reproducer (`SPELL_CLASSES` corruption claim DISPROVEN); BACKLOG ticket for v0.26.2 structural cleanup of `extract/` vs `extraction/` and ruleset-data home
- 🧹 v0.26.2 — Structural cleanup of attempt #2: `extraction/` → `extract/` (table engine + bespoke per-dataset extractors unified under `extract/datasets/`); hand-curated ruleset Python data consolidated under `src/srd_builder/rulesets/srd_5_1/`; shared prose helpers moved to `utils/prose.py`; workspace dirname literals swept into constants; `RULESETS` registry replaces lone `DATA_SOURCE`; `ruleset` parameter threaded through every parser/assembler/extractor that stamps `"source"`; `source` field normalized to canonical `"SRD_CC_v5.1"` (was `"SRD 5.1"`); `stamp_source()` helper centralizes source stamping; `bump_version.py` fixed to thread `ruleset` through fixture regen
- 🪓 v0.27.0 — Hand-curated data retirement: `lineage_targets.py` (326 lines) replaced by live `extract_lineages.py` (P1); `spell_class_targets.py` (917 lines, largest hand-curated surface, byte-perfect 778-for-778 match against legacy lists) replaced by `extract_spell_classes.py` (P2); `class_targets.py` reproducer added — text fully extractable, **DISPUTED** in PROVENANCE, retirement deferred (richer structural payload) (P3); `clean_spell_record()` now takes explicit `spell_classes_map=` kwarg; ~1,244 lines of hand-curated data deleted; +62 new test assertions
- 🩹 v0.27.1 — Prose section splitter fix + poison probe: 4th "PDF corruption" claim (`poison_descriptions.py`) disproven with reproducer; fixed `utils.postprocess.text.clean_text` smart-quote substitution that had been a source-mangled no-op (visible in conditions/rules/monsters fixtures); added `start_marker=` kwarg to `utils.prose.split_by_known_headers` so the splitter can skip preamble tables (`malice`/`torpor` had been absorbing ~2000/~3700 extra chars from neighbouring sections); restored `"Assassin's Blood"` to `poison_descriptions` `known_headers`; renamed dead `POISON_DESCRIPTIONS["assassin's_blood"]` U+2019 key → `"assassins_blood"` to match `normalize_id` output; live poison-description extractor now returns clean 14/14; +2 new test assertions (358 passed)
- 🪓 v0.27.2 — `class_targets.py` retired (P3 cutover): five-step extractor `extract_classes.py` (discovery → hit_die+abilities+proficiencies → features+subclasses → spellcasting → bbox-aware progression walk) replaces the 763-line hand-curated `CLASS_DATA`; `parse_classes()` and `parse_features()` now take `class_data=` kwargs; `build.py` calls `extract_classes()` once and threads the result into both; progression step uses a Calibri-Bold-anchored Features column walk that handles barbarian's two-column newspaper layout, filters out warlock's "Slot Level" duplicate column, and heals hyphen/apostrophe split spans; 4 genuinely-unextractable cells (barbarian L11 "Relentless Rage", ranger L8 "Land's Stride", rogue L10 "Ability Score Improvement", wizard L20 "Signature Spells") filled by `_PROGRESSION_FIXES`, each pinned by a `page.search_for()` reproducer; Monk L4 features reordered to PDF source-of-truth order; PROVENANCE shrinks 8 → 5 active entries; ~763 lines deleted; +14 new test assertions (460 passed)
- 🪓 v0.27.3 — `poison_descriptions.py` retired (P4 cutover): 129-line hand-curated `POISON_DESCRIPTIONS` dict replaced by the live `parse_poison_descriptions.py` extractor; damage-formula regex extended from `takes?` to `tak(?:es?|ing)` to cover all three SRD phrasings ("takes …", "take …", "taking … on a failed save"), unblocking the 4 delayed-damage poisons (`midnight_tears`, `purple_worm_poison`, `serpent_venom`, `wyvern_poison`); leading `"Name (Type). "` section header stripped from description body; `type_id` field emitted; `parse_poisons_table.py` no longer imports the manual dict (merge consumes `descriptions_map` only); 14/14 byte-perfect parity vs. legacy on description/save/damage; PROVENANCE shrinks 5 → 4 active entries (closes the v0.27.x retirement line at ~2,135 lines deleted); 460 passed (unchanged)
- 🔧 v0.27.4 — Equipment page-constants drift fixed + cross-extractor audit: `extract_equipment.py` was 0-indexed where the other 3 per-dataset extractors (`extract_spells.py`, `extract_magic_items.py`, `extract_conditions.py`) were 1-indexed, and its `EQUIPMENT_END_PAGE = 72` was off by one — silently dropping PDF page 74 (Services / Lifestyle / Spellcasting Services tables) on every build, hidden because that page's content was hand-curated in `equipment_descriptions.py` `LIFESTYLE_DESCRIPTIONS`. Harmonized constants to 1-indexed (`62`–`74`, matching `PAGE_INDEX["equipment"]`); 8 silently-dropped rows now extracted (Bread loaf, Inn-stay tiers, Skilled hireling, Messenger, Ship's passage, etc.). New parametrized audit test `test_extractor_page_constants_agree_with_page_index` pins all 4 extractors against the canonical `PAGE_INDEX` so future drift fails CI; +4 new test assertions (464 passed). The originally-planned `Document.get_toc()` lookup was investigated and abandoned — the SRD PDF's TOC only exposes 2 file-level entries with no section anchors, so `PAGE_INDEX` is the source of truth instead.
- 🪓 v0.27.5 — `equipment_packs.py` retired (P6 cutover): 323-line hand-curated `EQUIPMENT_PACKS` literal replaced by live `extract_equipment_packs.py`. Parser walks PDF page 70 with a pack-header regex (`{Name}'s Pack (N gp).`) and a section-end sentinel ("Tools\nA tool helps"), splits each `Includes …` clause on `, ` / ` and ` boundaries, and resolves each token through a small typed `_PHRASE_TO_ITEM` table that maps the SRD's exact prose phrase to a stable `item_id` and a quantity rule (parsed leading digit, or `qty_override=1` for N-bound phrases like "10 feet of string"). Trailing "50 feet of hempen rope strapped to the side" sentence handled. Curly-apostrophe (U+2019) normalized to ASCII at output. 7-for-7 byte-perfect parity (name, cost_gp, description, contents item_id + quantity) vs. retired literal. `assemble_equipment_from_tables` now takes `equipment_packs=` kwarg; `build.py` calls `extract_equipment_packs()` once and threads the result. Closes the v0.27.x retirement line at ~2,458 lines deleted; PROVENANCE shrinks 4 → 3 active entries; +21 new test assertions (485 passed).
- 🪓 v0.27.6 — `equipment_descriptions.py` retired (P7 cutover): 398-line hand-curated `*_DESCRIPTIONS` literals (4 TypedDict lists across armor / adventure_gear / tools / lifestyle, 69 entries total) replaced by live `extract_equipment_descriptions.py`. Parser walks the four sections (armor p.63, adventure_gear pp.66–68, tools pp.70–71, lifestyle p.73) by concatenating each section's pages into a single normalized string, finding heading candidates with a Title-Case regex that allows lowercase glue words `and`/`or`/`of` in the middle (required to recover `block-and-tackle`, `case-map-or-scroll`, `potion-of-healing`), filtering through a 69-entry `_HEADING_TO_ITEM_ID` dispatch table, and slicing each item's body up to either the next resolving heading or one of four known subsection terminators (`Heavy Armor`, `Self-Sufficiency`, `Mounts and Vehicles`, `Adventuring Gear`). Normalization handles four PDF artifacts: soft-hyphen runs (`-\xad‐‑` → `-`) inside compound words, curly U+2019 → ASCII, page-footer text (`System Reference Document 5.1 N`) stripped to keep cross-page descriptions clean, and line-wrap em-dash spacing closed. 69-for-69 recovery; the new extractor surfaced 6 description-content phrases the curated literal had silently stripped (book "described later", gaming-set / holy-symbol / musical-instrument table refs, pouch "described earlier", artisans-tools table mention) and 2 incorrect curated `page` fields (`item:antitoxin-vial`, `item:arcane-focus` are p. 66, not p. 67). `assemble_equipment_from_tables` now takes an `equipment_descriptions=` kwarg; `build.py` calls `extract_equipment_descriptions()` via the new `_extract_equipment_pdf_data` helper alongside the v0.27.5 packs extractor. Pinned by 73 assertions including a 69-row parametrized per-item snapshot. PROVENANCE registry now down to 1 active entry (`equipment_extended.py` cross-reference glue, no SRD source); the v0.27.x retirement line totals ~2,856 lines deleted across 6 hand-curated modules.
- 🛡️ v0.28.0 — Data-integrity foundation (Phases A+B+C+D, four-phase release): (A) `scripts/generate_exemplars.py` now fills optional schema fields and is wired into CI as a safety net so a future schema change that breaks consumer-facing exemplars fails the build (commit `1dd0947`). (B) `tests/test_known_truths.py` ships a hand-curated release gate of ~30 cross-dataset facts (e.g. Fireball 3rd-level evocation 8d6 fire, Goblin AC 15, Barbarian d12 hit die, Acid damage type id) — a single test file that catches silent regressions on data humans actually look up (commit `3765dd9`). (C) `scripts/audit_dataset_quality.py` extended with three new codes — `non_ascii_in_text` (`MOJIBAKE_RE = â€|Ã[\xa0-\xbf]`), `hyphenation_artifact` (PDF soft-hyphen line breaks), `word_boundary_loss` (`\b[A-Za-z]{21,}\b` for run-on tokens like `fireballyou`). `non_ascii_in_text` and `word_boundary_loss` were already clean on shipped dist; `hyphenation_artifact` surfaced 151 real findings (commit `6efd10b`). (C-fix) `postprocess/text.py::_HYPHEN_LINE_BREAK_RE` then stitched those at fixed point in both `clean_text()` and `polish_text()` with a suspended-hyphen guard for `and`/`or`/`but`/`nor` (case-insensitive), covering letter-letter (`two-handed`), digit-letter (`10-foot`), Title-Case (`Two-Headed`, `Sure-Footed`), and single-letter appendix refs (`PH-A`); fix run to fixed point because `re.sub` doesn't rewind through chained dimensional expressions like `3- foot- by- 5- foot`. The audit `HYPHENATION_RE` was broadened to the same pattern so future regressions surface on the same signal. Post-fix audit: 0 hyphenation findings (commits `869098b`, `af75632`). (D) new `tests/test_round_trip_pdf.py` samples first 5 records per dataset (sorted by id) and asserts each record's `name` appears as a substring within ±1 page of its declared `page` field in the PDF via `utils.pdf_probe`; deterministic sampling for reproducible failures over breadth; 12 datasets pass cleanly, 3 ship `xfail(strict=False)` with documented reasons — `skills` (1/5 fails: Athletics declared p76, body on p78), `tables` (2/5: `Ability Scores and Modifiers` declared p7 but body on p76; `Adventure Gear` not findable by name), `weapon_properties` (5/5: all 11 records claim p147, looks like single hardcoded constant). These three drift cases become natural follow-on backlog (commit `1681542`). Total: 640 passed / 19 skipped / 3 xfailed.
- 🪶 v0.27.7 — `equipment_extended.py` provenance hardening (BACKLOG proposal 2): the last remaining hand-curated equipment module had each record's free-text `_note` field replaced with a typed `_provenance` block (`source`, `reason`, `referenced_by`, `module`, `estimates`). New `ExtendedProvenance` TypedDict pins the shape statically; new `_provenance` property on `equipment.schema.json` (bumped 2.1.0 → 2.2.0) pins it at the JSON layer; new `tests/test_equipment_extended_provenance.py` (5 tests) pins it at runtime including the 8-vs-1 split between pack and monster cross-references. The previous `_note` field was silently violating the schema's `additionalProperties: false` (caught only because per-item validation wasn't running on this path); downstream consumers can now programmatically filter inferred records (`item.get('_provenance', {}).get('source') == 'inferred'`) instead of grepping prose. Closes the last open follow-up in PROVENANCE / BACKLOG; the v0.27.x line is now complete.
- 🪪 v0.28.1 — Table id naming consistency: `table:adventure_gear` renamed to `table:adventuring_gear` so the id tracks the corrected display name "Adventuring Gear" (the v0.28.0 page-field drift fix renamed the table but left the id stale). Rename propagated through `extract/table_targets.py` (id + simple_name), `extract/extraction_metadata.py` (TABLES dict key), `assemble/assemble_equipment.py` (EQUIPMENT_TABLES list, dispatcher branch, `source_table` value on 103 equipment items), `extract/datasets/extract_equipment_descriptions.py` (internal `_SECTIONS`, terminator dict, `_meta.sections`), `scripts/validate_table_counts.py`, plus tests and fixtures. `schemas/table.schema.json` bumped 2.0.0 → 2.1.0. Reinforces the identifier policy: names → ids; cross-refs use ids; name change implies id change + schema bump. 643 passed / 19 skipped. Commit `b09793d`.
- ⚙️ v0.29.0 — Postprocess engine consolidation (Phase 1): the prototyped `postprocess/engine.py` + `configs.DATASET_CONFIGS` dispatcher (added in v0.21.0 but never wired in) is now the production normalization path for 12 of the 16 datasets — `ability_scores`, `classes`, `conditions`, `damage_types`, `diseases`, `features`, `lineages`, `magic_items`, `poisons`, `skills`, `tables`, `weapon_properties`. The 12 per-dataset `clean_*_record` modules (~470 lines of duplicated id-stamping + text-polishing boilerplate) deleted; `build.py` and `assemble/assemble_prose.py` now call `clean_records(records, dataset_name)` against `DATASET_CONFIGS`. Engine grew one knob (`normalize_existing_id`) to handle the 4 atomic-reference datasets whose ids are emitted upstream by the parse stage. The 4 keep-custom modules — `monsters` (real domain logic: ability modifiers, defense structuring, legendary splits), `rules` (chapter/section nesting), `spells` (takes `spell_classes_map=` kwarg), `equipment` (takes pack/description kwargs) — remain as bespoke per-record cleaners. 19 previously-skipped `test_engine_postprocess.py` tests unskipped and rewritten as 13 idempotency tests covering all 12 engine-driven datasets; the 12 `test_golden_*.py` golden tests updated to call `clean_records()` against the engine. 675 passed (was 643 + 19 skipped). Dist output byte-identical to v0.28.1 across all 19 dataset files; `audit_dataset_quality.py` reports identical counts (16 datasets / 1695 items / 22 critical / 0 warning / 0 info — the 22 critical findings are pre-existing duplicate-id issues unrelated to this change). Consumer-visible: removes 12 module-level `clean_*_record` imports from `srd_builder.postprocess` (`monsters`, `equipment`, `spells`, `rules` retained). Architectural ground laid in `docs/ARCHITECTURE.md § Config-Driven Engine Pattern` and `docs/BACKLOG.md § Active: v0.29.0` for Phase 2 (`spells`/`equipment` via richer `custom_transform`) and Phase 3 (apply the same pattern to `parse/`).
- � v0.29.1 — Cross-stage naming consistency: `extract/extractor.py` renamed to `extract/engine.py` (via `git mv` — history preserved) so the config-driven dispatcher has the same filename in every stage that uses the pattern (`extract/engine.py`, `postprocess/engine.py`, eventually `parse/engine.py`). One internal import site updated (`extract/__init__.py`); public re-exports (`TableExtractor`, `RawTable`, `extract_tables_to_json`) unchanged. README and `docs/ARCHITECTURE.md § Config-Driven Engine Pattern` references updated. Pure rename; no behavioral change. 675 passed.
- 🧹 v0.29.2 — Assembly code-path unification (partial): the inline construction of `poisons_doc` and `features_doc` in `build.py::build_dataset()` (`clean_records` + `wrap_with_meta` per-dataset before passing pre-built docs into `_write_datasets`) is moved into `_write_datasets` so 14 of the 16 datasets now share a single write path — `clean_records(records, key) → wrap_with_meta({"items"|"features": …}, …) → write`. The two prose datasets (`conditions`, `diseases`) stay on the `assemble_prose_dataset` path because they need PDF-section `_meta` (warnings, page anchors) the simple datasets don't carry; this is the principled split, not a leftover smell. `_write_datasets` parameters renamed `poisons` → `poison_records` and `features` → `feature_records` to reflect the shape change (pre-built dict → raw list). The remaining inconsistency — `features.json` ships `{"features": [...]}` while the other 13 simple datasets ship `{"items": [...]}` — is a consumer-visible breaking change, deferred to a v0.30.0 candidate (logged in BACKLOG). Pure refactor; dist output byte-identical (only the `generated_by` version string changes). 675 passed.
- 📦 v0.29.3 — `_meta` block normalization (additive; safe pre-Blackmoor) + Phase 5 multi-system extensibility seams (additive). All 16 datasets now ship the same enriched `_meta` block: the 14 simple datasets gained `dataset`, `source_pages`, `description`, `pdf_sha256`, `item_count`, `extraction_warnings` (previously only on the two prose datasets), and every dataset gained `game_system: "dnd5e"` (sourced from `RULESETS[ruleset].game_system`). Implementation: extended `utils.metadata.meta_block()` / `wrap_with_meta()` with keyword-only kwargs (`dataset`, `source_pages`, `description`, `pdf_sha256`, `item_count`, `extraction_warnings`) preserving the positional `(ruleset, schema_version)` signature so the 14 golden tests didn't have to change; added `derive_source_pages()` helper that handles the three record shapes (int `page`, list `page`, `extraction_metadata.source_pages` fallback for lineages); added `_DATASET_DESCRIPTIONS` registry in `build.py` and an `_enriched()` closure inside `_write_datasets` to wire it through for all 14 simple datasets; refactored `assemble_prose.py` to use the same extended `meta_block`. `pdf_hash` extraction hoisted above `_write_datasets` so the per-dataset blocks can stamp `pdf_sha256`. Prose datasets keep their legacy `{key}_count` alias (e.g. `conditions_count`) alongside the new canonical `item_count`; the legacy alias is removed in v0.30.0 Phase 2 when output keys normalize. Phase 5 seams: added `game_system: "dnd5e"` and `id_prefix: None` to `RULESETS["srd_5_1"]` (widened type annotation to `dict[str, Any]`); `postprocess/engine.py::clean_record` and `clean_records` gained an optional `ruleset_id_prefix` kwarg (default `None` preserves all current IDs, e.g. `spell:fireball` stays unchanged; a future Pathfinder ruleset can set `id_prefix="pf2e"` to emit `pf2e:spell:fireball`). New `docs/ARCHITECTURE.md § Schema Stability Tiers` table classifies all 15 schemas as Green (5: `condition`, `damage_type`, `weapon_property`, `rule`, `table`), Yellow (5: `equipment`, `magic_item`, `disease`, `poison`, `ability_score`), or Red (5: `spell`, `monster`, `class`, `lineage`, `skill`+`features`) so future multi-system maintainers know which reuse cleanly and which need forks. All 16 fixtures regenerated with `game_system` field injected between `ruleset_version` and `schema_version`. `test_dataset_completeness` and `test_build_pipeline` updated for the new field set. 675 passed. Audit unchanged (22 critical findings, same as v0.29.2 baseline). Purely additive; no consumer code breaks. Closes BACKLOG § v0.30.0 Phase 1 and Phase 5.
- 💥 v0.30.0 — Schema-consistency sweep (single Blackmoor migration window) — **SHIPPED**: bundles all consumer-visible breaking changes into one coordinated release. (a) **Output keys** (commit `ea4620c`): `features.json` / `conditions.json` / `diseases.json` flip from `{"features"|"conditions"|"diseases": [...]}` to `{"items": [...]}`, matching the other 13 datasets; legacy `{key}_count` aliases dropped from `_meta` (use `item_count`). (b) **Rules duplicate-id disambiguation** (commit `3dc9f81`): all 19 colliding rule IDs resolved by namespacing every rule with its parent section (`rule:{section}/{name}`, e.g. `rule:ability_checks/strength` vs `rule:using_each_ability/strength`); collection-level dedupe drops byte-identical extracts (Time, Movement, Speed, prose Travel Pace) and ordinal-suffixes the remaining intra-section collisions (Attack Rolls and Damage, Spellcasting Ability, Travel Pace table) the parser cannot distinguish because grandparent context (Strength vs Dexterity heading, casting class) is not tracked; rules count 172 → 167. (c) **Tables duplicate-id deduplication** (same commit): 3 appendix-duplicate table targets (`lifestyle_expenses` p157, `food_drink_lodging` p158, `services` p159) removed from `extract/table_targets.py`; the chapter copies (pp72-74) remain canonical and the dropped entries had byte-identical rows; tables count 38 → 35. `scripts/audit_dataset_quality.py::ID_RE` extended to accept `/` as a section separator. (d) **Code-path collapse** (commit `f046fd9`): `assemble_prose_dataset` renamed to `extract_prose_records` and returns `(records, warnings)` instead of a fully assembled doc; `_write_datasets._enriched()` becomes the single wrap path for all 16 datasets, so `_meta` is constructed exactly once across the entire build; closes the standing "Unify the two assembly code paths" item. Schema bumps: `condition` 2.0.0 → 3.0.0, `disease` 2.0.0 → 3.0.0, `features` 3.0.0 → 4.0.0, `rule` 2.0.0 → 3.0.0, `table` 2.1.0 → 3.0.0. Per-record shapes unchanged on conditions/diseases/features (bumps signal envelope contract). Audit goes from 22 critical → 0 critical / 0 warning / 0 info. 675 passed.
- 🧹 v0.31.0 — `extract_pdf_metadata.py` switched from raw `fitz.open()` to `pdf_probe.open_pdf()` + `page_text(normalize=False)`; regexes hoisted to module-level constants. New `tests/test_extract_pdf_metadata.py` pins the 15-key output. Output byte-identical. **Small structural win; did NOT advance engine binding.** Commit `8caa495`.
- 🧹 v0.32.0 — `extract_rules.py` switched to `pdf_probe.open_pdf()` + new `pdf_probe.page_dict()` helper (wraps PyMuPDF's structured "dict" output for font/bbox/span metadata). New `tests/test_extract_rules.py` pins 3086 span blocks across 7 sections / 30 pages. Output byte-identical. **Small structural win; the `page_dict()` helper is a genuine shared primitive. Did NOT advance engine binding.** Commit `eba9619`.
- ⚠️ v0.33.0–v0.37.0 — **Five tags of lifecycle-only swaps, no behavioral change.** Each release replaced a single `with fitz.open(pdf_path) as doc:` with `with open_pdf(pdf_path) as doc:` in one extractor (`extract_equipment`, `extract_magic_items`, `extract_features`, `extract_spells`, `extract_monsters`) — a one-line cosmetic change that produced byte-identical output because nothing was actually refactored. Each commit message wrote "engine binding deferred until a shared font-anchored pattern emerges" while never actually looking for that pattern. **The engine-binding work the BACKLOG calls for (slim declarative config + `extract_by_config()` binding for the 4 font-fingerprint-walk extractors) was not started in any of these releases.** The only durable artifacts are five parity tests (`tests/test_extract_equipment.py`, `…_magic_items.py`, `…_features.py`, `…_spells.py`, `…_monsters.py`) that pin each extractor's byte output against the shipped SRD PDF; those tests are kept. The five tags are retained for honesty; future work targets real engine binding. Commits `b7f9d27`, `b294449`, `56c18f9`, `8f07ae4`, `bd3782f`.
- �️ **v0.37.1** — Engine binding work the v0.33–v0.37 tags promised but never delivered, plus the architecture cleanup the resulting `patterns.py` growth forced, plus the producer-side strict validator surfaced by the Blackmoor v0.37.0 integration review. Behavior-preserving except for one schema-conformance fix:
  - **3 real engine bindings** (`9e9f06f`, `0badf2f`, `1689edc`). Two new pattern types added to the engine and three bespoke extractors rebuilt on them: `extract_features` (176→85 lines) and `extract_magic_items` (318→140 lines) onto `font_fingerprint_walk` (span-mode + line-mode, with `font_split_spans` body grouping and a `merge_short_records` post-pass); `extract_spells` (370→190 lines) onto a sibling `font_stateful_walk` (header + ordered span rules + intra-record state machine + cross-page record carry + `merge_nameless_into_previous` post-pass). Total bespoke logic replaced: ~450 lines across the three extractors. Each binding pinned to its byte-identical baseline. **`extract_monsters` declined at the 2-caller threshold** — bbox+column-aware spans, cross-page pre-accumulation, size/type lookahead validation, and stat-field reject list are all 1-caller needs at present. Bound: 3/13.
  - **Phase 1 — split `patterns.py` into `extract/patterns/` package** (`ce1d7ed`). 1648-line module with 9 engines + 30 helpers → 13-module package: one file per pattern engine plus `_shared.py` (cross-pattern helpers), `_types.py` (`RawTable`), `_dispatch.py` (routing), `__init__.py` (re-exports). Public surface (`RawTable`, `extract_by_config`, `extract_records_by_config`) unchanged. Largest file: `font_fingerprint_walk.py` 350 lines; average 135. Zero consumer-side changes.
  - **Phase 2 — lift bbox/column primitives to `utils/pdf_layout.py`** (`a74f017`). The column-aware span extraction and Y-tolerance line merging that lived inline in `extract_monsters` are domain-neutral PDF layout helpers. New module exposes `color_to_rgb`, `merge_bboxes`, `determine_column`, `extract_columnar_spans(page, page_num, *, column_midpoint, header_size_min)`, and `merge_spans_into_lines(spans, *, y_tolerance, size_tolerance)`. `extract_monsters` consumes these (631→442 lines, −189); primitives reusable by any future column-aware extractor.
  - **Phase 3 — re-evaluated monsters binding** (`dbcd034`). After `pdf_layout` extracted, binding still requires a new `lookahead_validation` engine action (~40 lines) for one caller only. 2-caller threshold holds; monsters stays bespoke. Documented in BACKLOG to prevent the next session re-asking the question.
  - **Verification at every phase:** 690 tests pass; `dist/srd_5_1` byte-identical to pre-refactor build (all data files; `build_report.json` excluded as it carries a run-nondeterministic id).
  - **Primitive-lift continuation (2026-06-22).** Orthogonal thread — explicitly *not* engine binding (3/13 stays put). Each lift removes one 2+ caller duplicate from the bespoke extractors and parks it in `utils/` or `postprocess/`, one commit per lift, dist byte-identical at every commit boundary. 11 commits total: `f61ff90` `span_matches_predicate` gains `font_exact`; `9a55633` `find_in_lookahead`; `d34ef71` `cluster_values_by_gap`; `5a55e0e` `concat_pages_with_offsets` + `offset_to_page`; `2fd5e8d` `clean_and_split_header`; `d1b713a` classes `_collect_spans` delegates to `iter_page_spans`; `82345c2` ARCHITECTURE.md 2-tier PDF primitives principle; `6b056b2` `strip_srd_page_footer` + `collapse_soft_hyphen_runs` lifted to `postprocess/text` (was triple-duplicated); `9add88f` `iter_normalized_spans` lifted (absorbs `get_text("dict") + normalize_whitespace + skip-empty` triplet from 3 extractors); `cc8fe2d` last 3 raw `fitz.open()` callers switched to `utils.pdf_probe.open_pdf` (AGENTS.md "no fresh fitz.open" discipline now fully enforced); `6d04ba9` `extract_spells` + `extract_magic_items` switched from inline `hashlib.sha256` to `utils.pdf_probe.pdf_sha256`. No clean 2+ caller duplicates remain in bespoke files; remaining cleanups are structural per-extractor work, single-caller (logged in BACKLOG § "chip-away-able structural targets").
  - **Font-fingerprint regression test (2026-06-22, `090b9ed`).** Six parametrized anchors in `tests/test_pdf_provenance.py::test_pdf_font_fingerprint_anchor_present` pin the `(font, size, flags)` tuples the bound extractors depend on (GillSans bold 18pt lineage race names; GillSans bold 14pt class feature headers; GillSans-SemiBold 12pt magic items + spells; Calibri-Bold 12pt monsters; Cambria bold+italic 10pt lineage traits). Uses the same `iter_normalized_spans` + `span_matches_predicate` primitives extractors use, so silent PDF or PyMuPDF font-rename / size-shift drift fails CI before it surfaces as empty datasets downstream.
  - **`unknown_word` audit code (2026-06-22, `6770785`).** Eighth check in `scripts/audit_dataset_quality.py`: runs `pyspellchecker` (offline; ships its own English dict; added as `pyspellchecker>=0.8.0` dev dependency) over item `name` fields only, with a domain dictionary auto-built from every other dataset's name tokens. Words like `tiefling`, `fireball`, `aboleth`, `yuan`, `pureblood` are self-recognised; only tokens that appear nowhere else in the SRD remain unknown — the typo signal. Body text is deliberately skipped (full of fantasy compounds and rules jargon no general dictionary will recognise). Coverage pinned by `tests/test_audit_dataset_quality.py` (5 cases). Current `dist/srd_5_1`: zero `unknown_word` findings. Closes the second of the three data-integrity follow-ups (`font_fingerprint` was the first; `Independent reference cross-check` remains as the only open item).
  - **Strict bundle validator + Blackmoor v0.37.0 integration response (2026-06-22, `d0fea8a`, `d3a4bf0`).** `src/srd_builder/utils/validate.py` overhauled: all 16 datasets validated against the bundled schemas (was 3), every error collected via `iter_errors` (was first-error-raise), categorized by `<validator>@<json-path>`, machine-readable JSON report via `--report PATH`. Strict by default (exits 1 on any failure); `--report-only` for iteration. Reproduces Blackmoor's 491 schema-validation failures across 7 datasets verbatim. FIX(classes): `spellcasting.ability` now emits `charisma`/`wisdom`/`intelligence` (full names matching `class.schema.json` enum) instead of `Cha`/`Wis`/`Int`; the `_ABILITY_ABBR` map was reversing the regex's already-correct full-name capture. Closes 8/491 (classes); remaining 483 tracked in [docs/BACKLOG.md](BACKLOG.md) by category.
  - **Test count progression:** 690 → 696 (font-fingerprint, +6) → 701 (`unknown_word`, +5). Full narrative in [docs/BACKLOG.md](BACKLOG.md) is now trimmed to open work only; history lives here.
- 🟢 **v0.37.2 (2026-06-22)** — Drives the 491 strict-validation failures surfaced by v0.37.1's validator to **0** across all 16 datasets. Each of the seven failing datasets fixed in one targeted commit; the bundle now passes `python -m srd_builder.utils.validate --ruleset srd_5_1` with zero failures.
  - `rules` 167 → 0 (`202996d`): `rule.schema.json` id/parent_id pattern relaxed to accept slash-namespaced IDs (`rule:making_an_attack/attack_rolls`) that v0.30.0 has been emitting since release; 3.0.0 → 3.1.0.
  - `equipment` 257 → 0 (`165c804`): five schema gaps fixed — `simple_name` pattern allowed underscores (the convention every record uses, 114 items), `category` enum gained `vehicle`/`consumable`/`service` (34 items), `source_table`/`proficiency`/`capacity` added as optional properties (291 items combined); plus `item:knife_small` patched in `equipment_extended.py` to emit the missing `damage.type_id`; 2.2.0 → 2.3.0.
  - `tables` 24 → 0 (`e33900c`): added `class_progression` + `hazards` to `category` enum and defined the equipment-table `metadata.categories` cross-reference structure (the grouped-rows index consumers use to render "Light Armor / Medium Armor / Heavy Armor" headings); 3.0.0 → 3.1.0.
  - `poisons` 14 → 0 (`f86527a`): renamed schema `type` → `poison_type` (matching what the data has always emitted), added `source_table`/`row_index` as optional, allowed `page` as int-or-array, fixed `damage.type_id` pattern to `^damage:[a-z_]+$`; 2.0.0 → 2.1.0.
  - `damage_types` 13 → 0 (`47f8d28`): id pattern flipped `^damage_type:` → `^damage:[a-z_]+$` to match the 1,097 cross-references already in the bundle (only 3 sites in the bundle used `damage_type:`, all auto-generated documentation artifacts); 1.0.0 → 1.1.0.
  - `monsters` 8 → 0 (`012aa2e`): `polish_text_fields` tightened to drop empty paragraphs (was producing `description: ['valid text', '']` because the `if polished is not None` check admitted empty strings); damage dice pattern relaxed to accept negative modifiers (`1d4-1` giant jackal bite); 2.0.0 → 2.1.0.
  - `classes` 8 → 0 was already shipped in v0.37.1 (`d3a4bf0`).
  - All seven schema bumps are **additive** (relaxed patterns, expanded enums, new optional properties — strict supersets of previously-valid records). One postprocess fix (`polish_text_fields`), one data fix (`equipment_extended.py::knife_small`). 698 tests passing, 3 deselected (package marker). Bundle still byte-deterministic across runs (`build_report.json` excluded as before). Acceptance: the strict validator's `--report-only` output shows `TOTAL 1687 0` across all 16 datasets, matching the verbatim Blackmoor v0.37.0 reproducer being driven to 0.
- 🟢 **v0.38.0 (2026-06-22)** — Envelope contract. Closes the gap surfaced by Blackmoor's v0.37.0 integration review where the `meta.json` manifest had been renamed twice (`files` → `inventory` → `datasets`) without any schema, test, or builder-version policy catching it.
  - **Build pipeline:** `build_report.json` relocated from `dist/srd_5_1/build_report.json` to `dist/build_report.json` so the bundle directory itself is byte-deterministic with no per-file exclusions in `scripts/release_check.sh`. Sibling pointer `_meta.build_report: './build_report.json'` dropped from every dataset's `_meta` block. New `bundle: 'srd_5_1'` field on the report so consumers still associate it with the bundle that produced it.
  - **PDF hash normalized:** `meta.json.build.pdf_hash` now emits raw hex (`2504d2a0...`) matching the form already used in every dataset's `_meta.pdf_sha256`; the legacy `'sha256:<hex>'` prefix is gone. One representation across the whole envelope.
  - **Envelope schemas:** new `schemas/meta.schema.json` (1.0.0) pins top-level keys, the schemas map (16 entries required), the datasets manifest with `minProperties: 16` and the `file`/`count`/`status` shape, license, build, page_index. New `schemas/build_report.schema.json` (1.0.0) pins `bundle`/`ruleset`/`builder_version`/`output_format`/`python_version`/`timestamp_utc` with `additionalProperties: false`. Both copied into the shipped bundle under `<bundle>/schemas/`.
  - **Contract test:** new `tests/test_meta_envelope_contract.py` (5 cases) validates `meta.json` + `build_report.json` against their schemas, guards specifically against the legacy `files`/`inventory` manifest keys being reintroduced, asserts `build_report.json` is NOT inside the bundle, and asserts the `pdf_hash` raw-hex form.
  - **Compatibility policy:** new `docs/COMPATIBILITY.md` writes down what `builder_version` actually carries: MAJOR = breaking envelope or schema change (manifest renames, removed required fields, narrowed enums); MINOR = additive (new optional properties, new datasets, relaxed patterns, expanded enums); PATCH = bug fix (data-only, no contract change). This is the explicit policy Blackmoor's followup asked for and the missing piece that lets `builder_version` carry the manifest contract instead of needing a separate `bundle_format_version`.
  - **CI gate:** `make verify-ci` step 5/5 now runs `python -m srd_builder.utils.validate --ruleset srd_5_1` so any regression of the v0.37.2 milestone (`TOTAL 1687 0`) breaks the build before push.
  - Test count: 698 → 703 (+5 envelope contract). All 16 dataset golden fixtures updated to drop the obsolete `_meta.build_report` field. All 16 exemplars regenerated. Bundle still byte-deterministic across runs (every JSON in `dist/srd_5_1/` is now part of the deterministic envelope).
- 🟢 **v0.38.1 (2026-06-22)** — Version-resolution fix. Closes a workflow wart that bit the v0.37.2 release.
  - **Before:** `src/srd_builder/__init__.py` resolved `__version__` via `importlib.metadata.version("srd-builder")`, which reads from the INSTALLED `.dist-info` directory. That directory is only refreshed when `pip install -e .` runs, so a plain edit to `pyproject.toml` left the runtime stale. `make bundle` would then stamp `meta.json.builder_version`, every dataset's `_meta.generated_by`, and `dist/build_report.json` with whatever version was last installed — not what pyproject says. The v0.37.2 commit's bundle stamps `builder_version: 0.37.1`; v0.38.0 only got the right stamps because the release flow included an explicit `pip install -e .` step.
  - **After:** `__init__.py` resolves the repo root's `pyproject.toml` with `Path(__file__).resolve().parent.parent.parent / "pyproject.toml"` and reads `project.version` directly via `tomllib`. The next Python process picks up the new version with no install step. Falls back to `importlib.metadata` only when running from an installed wheel (where pyproject.toml is not shipped) — production consumers see no change.
  - **Pinned:** new `tests/test_version_consistency.py::test_runtime_version_matches_pyproject` opens `pyproject.toml`, asserts `srd_builder.__version__ == data["project"]["version"]`. CI fails if the runtime ever drifts from pyproject again.
  - 706 → 707 tests passing (+1 consistency test). Empirically verified: temp-edited pyproject to `0.38.0-test`, ran `python -c "import srd_builder; print(srd_builder.__version__)"` with no reinstall, got `0.38.0-test`.
- 🟢 **v0.39.0 (2026-06-22)** — Blackmoor's v0.38.1 consumer review closed in a single release (9 findings, no piecemeal handoff).
  - **Data: 6 dangling table cross-references resolved.** `classes` and `lineages` records reference `table:proficiency_bonus`, `table:spell_slots_full_caster`, `table:paladin_spell_slots`, `table:ranger_spell_slots`, `table:warlock_spell_slots`, and `table:draconic_ancestry` — none of which existed in `tables.json` (35 tables shipped). New module `src/srd_builder/postprocess/derive_reference_tables.py` derives the 5 spell-slot/proficiency-bonus tables from already-extracted class progressions (pure transformation, no PDF re-extraction) and hand-curates `table:draconic_ancestry` (PROVENANCE entry: `pdf_missing` — the table exists on PDF page 5 but is not yet wired into `TARGET_TABLES`). All 6 go through the standard `clean_records` + sort + envelope pipeline. Table count 35 → 41; total bundle items 1,687 → 1,693.
   - **Indexing: `index.json` math fixed.** `stats.total_entities` was computed by re-summing a subset of `entities` after each dataset was added, which silently dropped `creatures`, `npcs`, and (since it was never a parameter) `weapon_properties`. Refactored to one final sum: `sum(len(bucket) for bucket in entities.values())`. Dataset-specific index inputs now use a keyword-only mapping, so adding a dataset does not expand the positional API.
  - **Indexing: `by_name_all` siblings on `features` and `rules`.** Existing scalar `by_name: dict[str, str]` is first-write-wins — when a display name resolves to multiple IDs (85 collisions in features, 17 in rules) consumers silently got just one. New sibling `by_name_all: dict[str, list[str]]` exposes the full ID list. Scalar `by_name` kept for backwards compatibility.
  - **Envelope: `meta.schema.json` 1.0.0 → 1.1.0.** Top-level `additionalProperties: false` + explicit `allOf` `not` block rejecting the retired manifest keys (`files`, `inventory`, `extraction_status`). `build` subobject closed to `{pdf_hash}` only — `extracted_at` removed from the schema (was never deterministic; build is reproducible from `pdf_hash`).
  - **Compatibility: `docs/COMPATIBILITY.md` now ships inside the bundle.** New "Pre-1.0 status" section documents four carve-outs: bundle artifact relocations + envelope-shape tightenings are MINOR pre-1.0; manifest renames + removing required schema fields remain MAJOR. All carve-outs expire at v1.0.0. Bundle README's "Plus:" block rewritten to describe `build_report.json` as an *adjacent* artifact at `dist/build_report.json` (moved out of bundle in v0.38.0) rather than implying it ships inside `dist/srd_5_1/`.
  - **Documentation: `docs/releases/MIGRATION_v0.18.1_to_v0.37.0.md` reconciled** against the archived v0.18.1, v0.23.0, and v0.37.0 bundles per Blackmoor's 8-row inaccuracy table. Corrections (each tagged "(corrected v0.39.0)" inline): (1) `inventory` was a real top-level manifest key in v0.20–v0.23.x, not a phantom; manifest evolution clarified as `files` → `files`+`inventory`+`extraction_status` → `datasets`. (2) "39 duplicate feature IDs" replaced with: 16 distinct repeated IDs / 86 duplicate records / 246 → 245 records. (3) "126 equipment IDs renamed" replaced with: 125 renamed + 1 added. (4) "5 new datasets" replaced with: 4 new files + `rules.json` newly manifest-declared (already shipped in v0.18.1 at 172 items, undeclared in `meta.files`). (5) v0.18.1 manifest declared 11 schemas but shipped 8 schema files (`disease`/`poison`/`magic_item` missing on disk). (6) `quality_report.json` was never in the bundle — claim removed. (7) `docs/DATA_DICTIONARY.md` + `docs/SCHEMAS.md` predate v0.18.1 — removed from "new artifacts" table. (8) Exemplars characterized as "shape reference, not proof of bundle conformance." New §10 enumerates the omissions Blackmoor caught: removed `summary` fields, `lineage:lightfoot_halfling` → `lineage:lightfoot` rename, rules count/ID-shape changes (172 → 167, flat → `rule:<section>/<subsection>`), tables count/ID changes (11 → 35 → 41).
  - **PROVENANCE entry** added for `derive_reference_tables.py` documenting both the 5 derived tables (`derived_lookup_table` reason code; never to be removed) and `table:draconic_ancestry` (`pdf_missing` reason code; removal trigger: add to `TARGET_TABLES` and confirm byte-perfect match against hand-curated literal).
- 🟢 **v0.39.1 (2026-06-22)** — Blackmoor's v0.39.0 consumer review closed in a single patch release (2 data blockers + 2 doc findings, no piecemeal handoff).
  - **Data: paladin L2 row corrected.** `table:paladin_progression` row 2 shipped with `Features = "Fighting Style, Spellcasting,"` and `1st-slot = "Divine Smite 2"` because our `split_column` extractor (configured in `src/srd_builder/extract/extraction_metadata.py` with hand-tuned `column_boundaries`) mis-places the wrapped "Divine Smite" token from the Features cell into the 1st-slot column. Now `Features = "Fighting Style, Spellcasting, Divine Smite"` and `1st-slot = "2"`.
  - **Data: all 20 ranger rows corrected.** `table:ranger_progression` shipped with 19 of 20 rows misaligned in two patterns. Rows 1-16 dropped Spells Known to empty and shifted spell-slot values left into adjacent positions; rows 17-20 populated Spells Known but dropped the 1st-slot column to empty, shifted slot values 2nd-5th left, and lost the 5th-slot value entirely. Now byte-for-byte canonical SRD 5.1 half-caster spell-slot progression for all 20 levels.
  - **Data: derived spell-slot tables fixed.** `table:paladin_spell_slots` and `table:ranger_spell_slots` (added in v0.39.0) faithfully inherited the source bugs because `derive_reference_tables.py` reads the same broken columns. With the source progressions corrected, both derived tables now ship canonical SRD values byte-for-byte.
  - **Docs: bundle README build_report.json claim fixed.** The shipped bundle README claimed `build_report.json` "contains a bundle hash" but the file has no such field — `schemas/build_report.schema.json` defines `{builder_version, bundle, output_format, python_version, ruleset, timestamp_utc}` with `additionalProperties: false`. Description corrected to enumerate the actual fields and link the schema.
  - **Docs: COMPATIBILITY.md ROADMAP links portable.** `docs/COMPATIBILITY.md` referenced `[docs/ROADMAP.md](ROADMAP.md)` as a relative link in two places. ROADMAP.md is NOT copied into `dist/srd_5_1/docs/` (only SCHEMAS.md, DATA_DICTIONARY.md, COMPATIBILITY.md ship), so the link broke in the bundle. Replaced with canonical `https://github.com/wolftales/srd-builder/blob/main/docs/ROADMAP.md` URLs that work both in-repo and in the shipped bundle.
  - **Architecture.** New module `src/srd_builder/postprocess/correct_class_progressions.py` runs in `build.py` between `clean_records(tables, "table")` and `derive_reference_tables(processed_tables)`. The paladin fix is surgical (2 cells on the L2 row only) with a guard predicate that bails if the broken format changes. The ranger fix is wholesale (all 120 cells in the Spells Known + 1st-5th slot columns are overwritten from canonical SRD truth) because the drift pattern is too tangled to patch surgically.
  - **Tests.** Two reproducer tests in `tests/test_pdf_provenance.py` call the actual `split_column` extractor and pin the broken cells (`test_paladin_l2_divine_smite_column_drift`, `test_ranger_progression_column_drift`); when the extractor is re-tuned and these fail, the corrections module can be retired. Four parity tests in new `tests/test_canonical_spell_slots.py` assert that the shipped paladin L2 row, all 20 ranger Spells Known + slot rows, and both derived spell-slot tables match canonical SRD truth byte-for-byte.
  - **PROVENANCE entry** added for `correct_class_progressions.py` with `reason_code: pdf_corruption`, removal trigger documented (re-tune `column_boundaries` in `extraction_metadata.py` and confirm reproducers fail), reproducer + parity tests linked.
  - **BACKLOG entry** added (`Combining-overlay strikethrough in spellcaster progressions`) tracking the separate pre-existing cosmetic issue surfaced during this work: all 8 spellcaster source progression tables retain the PDF's raw U+0336 combining strikethrough character in em-dash cells (467 occurrences total). Out of scope for v0.39.1 because (a) it predates the column-drift bugs, (b) the derived spell-slot tables already normalize it via `_clean_cell`, and (c) the fix-path would change 467 cells across 8 tables and warrants its own release notes.
- 🟡 **v0.40.1 — corrected v1.0.0 candidate (2026-08-18)** — The public SRD 5.1
  contract is implemented and entering final consumer validation.
  - Source-grounded correctness fixes cover spell saves, diseases, poisons,
    malformed identifiers/names, and schema/output drift.
  - Additive links and structures cover class table roles, feature and
    proficiency references, magic-item categories and effects, Control Weather
    tables, and a bounded set of rule mechanics.
  - All zero-population schema properties are classified; identity remains
    stable and opaque for v1 rather than undergoing a late namespace migration.
  - Release documentation now defines the stable surface, provenance,
    compatibility policy, integration workflow, and migration checklist.
  - `0.40.0` exposed producer-version leakage inside 21 otherwise deterministic
    bundle files and remains an immutable rejected checkpoint. `0.40.1` moves
    producer/run identity to the adjacent build report, adds an exact bundle
    tree fingerprint, and proves version-only changes leave bundle bytes intact.
    Further producer fixes use `0.40.2+`; clean ratification promotes the
    result to `1.0.0`.
  - Remaining release gate: review the exact candidate bundle with Blackmoor,
    resolve only producer-contract blockers, then stamp and publish v1.0.0.
  - See [the v1 release contract](planning/v1_release_plan.md),
    [data decisions](planning/v1_data_decisions.md), and
    [consumer migration notes](releases/MIGRATION_v0.39.1_to_v1.0.0.md).
- 🟡 **v0.40.2 — source-fidelity correction candidate (2026-08-18)** — Independent
  review rejected immutable checkpoint `0.40.1`; this candidate corrects only
  the SRD producer contract.
  - Spell extraction now carries records across pages, filters PDF footers,
    requires all source header fields, and proves all 319 emitted descriptions
    equal their ordered source spans. Optional damage/save facts are omitted
    when the bounded schema cannot represent them honestly; source-authored
    `special`, mile, sphere, and hemisphere ranges are preserved.
  - Equipment damage references now use canonical `damage:*` IDs and the
    build validator no longer accepts bare-ID compatibility fallbacks.
  - Conditions, diseases, poison descriptions, merged poison records, target
    tables, and progression-derived tables now carry their actual source pages.
  - Attunement preserves all five source paragraphs; Cackle Fever separates
    the stress symptom check from its end-of-turn recovery check; damage at 0
    hit points uses mutually exclusive noncritical/critical outcomes.
  - The generated data dictionary is a checked build artifact. Release archive
    publication refuses overwrites and input overlap, builds through a
    temporary file, and publishes atomically.
  - Blackmoor importer and adapter findings remain consumer follow-ups; no
    Blackmoor code is part of this correction.
  - Rejected after packaging: the shipped `docs/SCHEMAS.md` table still named
    the five superseded schema versions. The archive remains immutable evidence
    and is not eligible for promotion.
- 🟡 **v0.40.3 — schema-contract correction candidate (2026-08-18)** — Preserves
  `0.40.2` unchanged and corrects its shipped documentation mismatch.
  - `docs/SCHEMAS.md` now derives its wrapper example and complete schema-version
    table from `meta.json`; envelope versions derive from their schema files.
  - The same synchronization check runs in pre-commit and `make verify-ci`, so
    a future schema bump cannot ship with a stale consumer table.
  - No SRD record, schema, reference, or source-provenance semantics changed
    from `0.40.2`; Blackmoor importer and adapter work remains consumer-owned.
  - Rejected after independent review: spell save/condition mechanics, class
    progression feature closure, class/derived-table provenance, and the data
    dictionary's universal-field claim still contained producer defects. The
    archive remains immutable evidence and is not eligible for promotion.
- 🟡 **v0.40.4 — producer-contract correction candidate (2026-08-18)** — Preserves
  `0.40.3` unchanged and corrects only the four SRD-datafile findings from its
  independent review.
  - Symbol preserves the source's successful-save half damage; condition links
    are emitted only for conditions the spell actually applies.
  - Ability Score Improvement is retained for all 12 classes, closing 63
    resolvable class-progression feature links.
  - Class records carry exact inclusive source spans and explicitly disclose
    `primary_abilities` as a registered profile inference; the proficiency
    bonus table inherits its actual source-table provenance.
  - The generated data dictionary derives universal entity fields from the
    real 16-schema intersection instead of claiming `aliases` universally.
  - Blackmoor importer, adapter, and runtime behavior are outside this
    producer candidate and are not release findings here.
  - Rejected after independent review: the Dragonborn trait retained one bare
    nested table ID, the canonical bundle copied `SCHEMAS.md` before source-doc
    synchronization, and `PROVENANCE.md` overpromised `_provenance` on all
    `pdf_missing` records. The archive remains immutable evidence.
- 🟡 **v0.40.5 — reference/doc/provenance correction candidate (2026-08-19)** —
  Preserves `0.40.4` unchanged and corrects its three producer findings.
  - Dragonborn now emits `table:draconic_ancestry` in both nested and top-level
    fields; the lineage schema requires canonical table IDs and the build
    rejects unresolved table references.
  - Bundle assembly recopies collateral after generated-doc synchronization;
    tests and the release check compare every shipped document byte-for-byte
    with its source.
  - The provenance policy now accurately distinguishes the structured
    equipment cross-reference-glue block from registry-based `pdf_missing`
    transcriptions.
  - Blackmoor importer, adapter, and runtime behavior remain outside this
    producer candidate.
  - Rejected after independent review: the JSON round-trip gate scanned only
    bundle-root files, allowing one escaped em dash in nested
    `schemas/meta.schema.json`; serialization documentation also incorrectly
    claimed that indented `json.dumps` keeps short arrays inline.
- 🟡 **v0.40.6 — recursive serialization correction candidate (2026-08-19)** —
  Preserves `0.40.5` unchanged and corrects its sole remaining byte-format
  contract cluster.
  - The meta-schema description uses a literal em dash without changing schema
    semantics or its version.
  - The format-stability gate recursively checks every JSON dataset, schema,
    envelope, and exemplar in the bundle.
  - Compatibility and generated bundle documentation now describe Python's
    actual indented-array formatting without asserting a Prettier-specific
    transformation.
  - **RATIFIED 2026-08-19:** independent whole-artifact review found no v1
    blockers. All 56 bundle files and the adjacent report matched across the
    archive, producer tree, and Blackmoor installation.
- ✅ **v1.0.0 — stable SRD 5.1 producer contract (2026-08-19)** — Promotes the
  ratified `0.40.6` data/schema contract without adding post-ratification
  mechanics or cross-ruleset scope. Final artifact and fingerprints are
  generated by the complete release-gate sequence.
- ✅ **v1.0.1 — structured-mechanics fidelity patch (2026-08-19)** — Preserves
  the v1 bundle layout and identifiers while correcting the three non-blocking
  findings retained after ratification. Black Tentacles now emits its applied
  `condition:restrained` reference even though the same sentence states when
  the spell ends. Cackle Fever now structures its long-rest DC-reduction,
  recovery-at-zero, and three-failure consequence through the generic disease
  parser (`disease` schema `4.2.0`). The Wizard extraction-quality reproducer
  now probes the actual progression page. No manual PDF transcription or
  consumer-specific adapter change is involved.
- 🏗️ v2.0.0 — Data Model Restructure (field grouping, nested objects, API-first patterns)

---

## 📦 Dataset Coverage (SRD 5.1 Complete Target)

This section tracks progress toward the complete SRD 5.1 dataset extraction.

| File | Status | Count | Version | Description |
|------|--------|-------|---------|-------------|
| `meta.json` | ✅ Complete | 1 | v0.1.0+ | Version, license, page index, terminology aliases |
| `monsters.json` | ✅ Complete | 317 | v0.13.0 | All creatures: 201 monsters + 95 creatures (MM-A) + 21 NPCs (MM-B) |
| `equipment.json` | ✅ Complete | 258 | v0.9.9 | Weapons, armor, gear, packs, lifestyles (83 with descriptions) |
| `spells.json` | ✅ Complete | 319 | v0.6.2 | Spell list with effects, components, casting |
| `tables.json` | ✅ Complete | 37+2 | v0.9.4 | Reference tables (15 PDF-extracted + 12 class + 5 reference + 5 misc + 2 calculated) |
| `lineages.json` | ✅ Complete | 13 | v0.8.0 | Races/lineages with traits |
| `classes.json` | ✅ Complete | 12 | v0.8.2 | Character classes with progression |
| `index.json` | ✅ Complete | - | v0.2.0+ | Fast lookup maps (by name, CR, type, etc.) |
| `conditions.json` | ✅ Complete | 15 | v0.10.0 | Status conditions (blinded, stunned, exhaustion, etc.) |
| `diseases.json` | ✅ Complete | 3 | v0.10.0 | Diseases (Cackle Fever, Sewer Plague, Sight Rot) |
| `madness.json` | ✅ Complete | 3 | v0.10.0 | Madness tables (short-term, long-term, indefinite) |
| `poisons.json` | ✅ Complete | 14 | v0.10.0 | Poisons with effects, costs, and save DCs |
| `features.json` | ✅ Complete | 246 | v0.11.0 | Class/lineage features (Rage, Darkvision, Action Surge) |
| `magic_items.json` | ✅ Complete | 240 | v0.16.0 | Magic weapons, armor, wondrous items (schema v1.1.0 with full metadata) |
| `rules.json` | 📋 Planned | TBD | v0.17.0 | Core mechanics, variant rules |

**Progress:** 14/15 datasets complete (93%)

---� **API Structure Research Phase** **[ANALYSIS]** 🔄 IN PROGRESS

**Status:** IN PROGRESS - Collecting data for v2.0 planning
**Priority:** HIGH (informs v0.19.0-v2.0 architecture decisions)
**Effort:** Small (~1 day)
**Consumer Impact:** NONE (research only)

**Goal:** Analyze existing D&D 5e API structures to inform our data model evolution.

### Research Questions

**1. Field Organization**
- How do they structure ability scores? Flat vs nested vs grouped?
- Are defenses (resistances/immunities) grouped or scattered?
- Combat vs roleplay field separation?

**2. Cross-Reference Patterns**
- String arrays: `["fire", "cold"]`
- Object arrays: `[{"name": "fire", "url": "/damage-types/fire"}]`
- ID references: `[{"type": "fire", "type_id": "damage_type:fire"}]`

**3. List vs Detail Shapes**
- Same structure for both?
- Lightweight list (index/name) + heavy detail?
- What fields are in summaries vs full records?

**4. Atomic Datasets**
- Do they expose skills.json, damage_types.json separately?
- How granular are reference datasets?
- Embedded vs linked data?

**5. API Patterns**
- Pagination structures (count/next/previous/results)
- Resource identity (index, slug, url)
- Versioning strategies (/api/2014 vs /api/2024)

### Data Collection

**Sources:**
1. **dnd5eapi.co** (REST, SRD-only)
   - `/api/monsters` - List structure
   - `/api/monsters/aboleth` - Detail structure
   - `/api/damage-types` - Atomic dataset example
   - `/api/skills` - Atomic dataset example

2. **5e-bits GraphQL** (REST + GraphQL)
   - GraphQL schema introspection
   - Monster query with all fields
   - Reference object patterns

3. **Open5e** (REST, multi-source)
   - Pagination/filtering patterns
   - List vs detail comparison
   - Source attribution approach

**Output:** Comparative analysis document showing concrete structural patterns

**Next Steps:**
1. ✅ Fetch sample responses from all three APIs
2. ⏳ Build structure comparison table
3. ⏳ Identify best patterns for srd-builder
4. ⏳ Decide: v0.19.0 enhancement-only vs v2.0 restructure

---

## 🔗 **v0.19.0 — Cross-Reference Enhancement** **[DATA QUALITY]** 📋 PLANNED

**Status:** PLANNED - Awaiting API structure research completion
**Priority:** HIGH (enables client-side queries without server)
**Effort:** Medium (~2-3 days)
**Consumer Impact:** IMPROVED - Better cross-dataset navigation

**Note:** Scope may change based on API research findings. May be combined with v2.0 restructure if grouping changes are recommended.
**Effort:** Medium (~2-3 days)
**Consumer Impact:** IMPROVED - Better cross-dataset navigation

**Goal:** Add inline reference IDs alongside display strings to enable client-side cross-dataset queries.

### Problem Statement

**Current State:**
All references use display strings only:
```json
{
  "damage": [{"type": "fire", "dice": "2d6"}],
  "saving_throw": {"ability": "dexterity", "dc": 15},
  "conditions": ["poisoned", "stunned"]
}
```

**Limitations:**
- Clients must fuzzy-match strings to find referenced entities
- Case sensitivity issues ("Fire" vs "fire")
- No guarantee string matches actual entity name
- Server-side query required for cross-dataset navigation
- Typos break references silently

### Proposed Solution

**Pattern:** Add `type_id` field alongside display strings (Claude report recommendation)

```json
{
  "damage": [
    {
      "type": "fire",
      "type_id": "damage_type:fire",
      "dice": "2d6"
    }
  ],
  "saving_throw": {
    "ability": "dexterity",
    "ability_id": "ability:dexterity",
    "dc": 15
  },
  "conditions": [
    {
      "name": "poisoned",
      "id": "condition:poisoned"
    }
  ]
}
```

**Benefits:**
- **Exact matching:** ID lookups are precise, not fuzzy
- **Client-side queries:** No server needed for cross-dataset navigation
- **Type safety:** IDs encode entity type (damage_type:, ability:, condition:)
- **Validation:** Can verify referenced IDs exist during build
- **Backward compatible:** Display strings preserved for human readability

### Implementation Phases

**Phase 1: Damage Types** ✅ PILOT
- Add `type_id` to damage objects in monsters, spells
- Reference format: `damage_type:fire`, `damage_type:slashing`
- Update schemas: monster.schema.json, spell.schema.json
- Generate validation warnings for unknown damage types

**Phase 2: Abilities**
- Add `ability_id` to saving throws, skill checks
- Reference format: `ability:strength`, `ability:dexterity`
- Update all datasets using ability references

**Phase 3: Conditions**
- Convert condition arrays from strings to objects with IDs
- Reference format: `condition:poisoned`, `condition:stunned`
- Update monster immunities, spell effects

**Phase 4: Cross-References**
- Spells referencing spells (Wish, etc.)
- Equipment referencing equipment (packs)
- Features referencing features (prerequisites)

### Schema Changes

**Breaking Change:** v1.4.0 → v1.5.0 (MINOR bump - additive)

**Before:**
```json
"damage": {"type": "string"}
```

**After:**
```json
"damage": {
  "type": {"type": "string"},
  "type_id": {"type": "string", "pattern": "^damage_type:"}
}
```

### Validation Strategy

**Build-Time Checks:**
```python
def validate_references(entity_data, reference_ids):
    """Verify all type_id references exist in target datasets."""
    for ref_id in reference_ids:
        if ref_id not in index["by_id"]:
            warnings.warn(f"Broken reference: {ref_id}")
```

**Quality Metrics:**
- 0 broken references (all type_ids must resolve)
- 100% coverage (every display string has matching type_id)
- Bidirectional validation (entity exists, reference is valid)

### Testing

**New Tests:**
- Verify all damage type_ids exist in future damage_types.json
- Verify all ability_ids match ability_scores.json
- Verify all condition IDs exist in conditions.json
- Test cross-dataset queries using IDs

---

## 📚 **v0.20.0 — Atomic Reference Datasets** **[DATA]** 📋 PLANNED

**Status:** PLANNED - Extract reusable game constants
**Priority:** HIGH (foundation for cross-references)
**Effort:** Medium (~1 week)
**Consumer Impact:** NEW - Canonical reference data

**Goal:** Extract small atomic datasets from prose sections to serve as cross-reference targets.

### Scope

**Three New Datasets:**

1. **skills.json** (18 items)
   - Extract from "Using Ability Scores" prose (pages 76-83)
   - Fields: `id`, `name`, `ability`, `description`, `page`
   - Example: `{id: "skill:athletics", name: "Athletics", ability: "strength"}`
   - Enables: Skill check references, character sheet skills

2. **damage_types.json** (13 items)
   - Extract from "Damage Types" section (page 97)
   - Fields: `id`, `name`, `description`, `examples`, `page`
   - Types: acid, bludgeoning, cold, fire, force, lightning, necrotic, piercing, poison, psychic, radiant, slashing, thunder
   - Enables: Damage type_id validation, resistance/immunity cross-refs

3. **ability_scores.json** (6 items)
   - Formalize existing ability score data
   - Fields: `id`, `name`, `abbreviation`, `description`, `skills`, `page`
   - Example: `{id: "ability:strength", abbr: "STR", skills: ["athletics"]}`
   - Enables: Ability cross-references, character creation

### Benefits

**For Consumers:**
- Single source of truth for game constants
- Descriptions from authoritative SRD text
- Cross-reference validation targets
- Reduced duplication (don't hardcode skill lists)

**For srd-builder:**
- Validation baseline for type_id references
- Test that all damage types referenced actually exist
- Canonical IDs for cross-dataset linking

### Extraction Strategy

**Skills (Prose Extraction):**
- Similar to conditions extraction (v0.10.0 pattern)
- Parse "Using Ability Scores" headers and paragraphs
- Extract skill names, associated abilities, descriptions
- Build from pages 76-83

**Damage Types (Prose Extraction):**
- Parse "Damage Types" section on page 97
- Extract type names and descriptions
- Associate examples from monster/spell damage

**Ability Scores (Structured Data):**
- Already have modifier table (page 76)
- Add skill associations from skills.json
- Add canonical descriptions from ability score rules
- ⏳ **Optimized Data Model** (v2.0.0) - Field grouping, nested structures, API-first patterns

**Active Research:**
- 🔍 Analyzing dnd5eapi.co, 5e-bits, Open5e structural patterns
- 🔍 Evaluating field grouping options (ability scores, defenses, combat sections)
- 🔍 Comparing cross-reference strategies (strings vs objects vs IDs)
- 🔍 Planning v2.0 data model restructure based on proven API patterns

### Schema Design

**skill.schema.json (v1.0.0):**
```json
{
  "id": "skill:athletics",
  "simple_name": "athletics",
  "name": "Athletics",
  "ability": "strength",
  "ability_id": "ability:strength",
  "description": ["Your Strength (Athletics) check covers..."],
  "page": 76
}
```

**damage_type.schema.json (v1.0.0):**
```json
{
  "id": "damage_type:fire",
  "simple_name": "fire",
  "name": "Fire",
  "description": ["Fire damage represents..."],
  "examples": ["red dragon breath", "flame tongue weapon"],
  "page": 97
}
```

### Integration with v0.19.0

**Phase Order:**
1. ✅ v0.19.0: Add type_id fields (references prepared)
2. ✅ v0.20.0: Create reference datasets (targets created)
3. ✅ Validation: Verify all type_ids resolve to real entities

**Example Flow:**
```python
# Monster has damage reference
monster["damage"][0]["type_id"] = "damage_type:fire"

# Validation checks damage_types.json
assert "damage_type:fire" in damage_types_index["by_id"]

# Consumer can navigate
damage_info = damage_types_index["by_id"]["damage_type:fire"]
print(damage_info["description"])  # "Fire damage represents..."
```

### Quality Metrics

- ✅ 18/18 skills extracted with descriptions
- ✅ 13/13 damage types with SRD text
- ✅ 6/6 abilities with skill associations
- ✅ All referenced type_ids validate against datasets
- ✅ Zero broken cross-references

---

**What You Can Build Right Now:**
- ✅ **Character Sheet App** - Full classes, lineages, ability scores, equipment, and spell lists
- ✅ **Monster Manual** - Complete statblocks with structured combat actions (317 creatures: monsters, NPCs, misc creatures)
- ✅ **Spell Database** - Searchable spell effects with components, range, duration, healing/damage
- ✅ **Equipment Shop** - Weapons, armor, adventuring gear with costs and properties
- ✅ **Reference Tables** - Character advancement, spell slots, class progressions, travel pace

**Missing for Complete 5e Implementation:**
- ⏳ **Rules Dataset** (v0.17.0) - Core mechanics extracted from rules chapters

**Note on CALCULATED Tables:**
- `proficiency_bonus` (20 rows) and `carrying_capacity` (30 rows) are **convenience tables**
- These are rules expressed as tables - not extractable from PDF source
- Proficiency bonus appears in every class progression table (not standalone)
- Carrying capacity is just the formula "Strength × 15" mentioned in ability scores text
- **Metadata:** These should be marked as `"source": "calculated"` or `"type": "derived_reference"`
- **Future (v0.12.0):** Move to rules dataset as rule-based reference tables

---

## ✅ **v0.15.0 — Module Reorganization** **[INFRASTRUCTURE]**

**Released:** December 21, 2025
**Status:** COMPLETE
**Priority:** HIGH - Code organization and maintainability
**Effort:** Medium (~6 hours)
**Consumer Impact:** TRANSPARENT - Internal restructure, same outputs

**Goal:** Reorganize modules by pipeline stage for better clarity and separation of concerns.

**Delivered:**

1. **Module Organization by Pipeline Stage** ✅
   - `extract/` - PDF extraction (spells, monsters, magic_items, etc.)
   - `parse/` - Raw data parsing (field mapping)
   - `assemble/` - Multi-source assembly (equipment from tables)
   - `postprocess/` - Normalization & cleanup
   - Clear separation of concerns: extraction → parsing → assembly → postprocessing

2. **Schema Manifest in meta.json** ✅
   - Complete schema version tracking
   - All 13 datasets with explicit schema versions
   - Enables schema migration tooling

3. **Documentation Reorganization** ✅
   - `schemas/exemplars/` - Generated valid instances for all dataset schemas (replaces docs/templates/ as of v0.26.0)
   - `docs/external/` - External project documentation
   - `docs/archive/` - Historical planning docs
   - Clear structure for consumer documentation

4. **Script Consolidation** ✅
   - Active scripts: 24 → 10 (59% reduction)
   - Archived legacy/diagnostic scripts
   - Kept only essential workflow tools

5. **Complete Type Safety** ✅
   - 61/61 Python files with type hints
   - 0 `type: ignore` comments
   - Full mypy compliance

**Files Reorganized:**
- `src/srd_builder/extract/` - Created (7 extraction modules)
- `src/srd_builder/parse/` - Created (8 parsing modules)
- `src/srd_builder/assemble/` - Created (indexer + equipment assembly)
- `src/srd_builder/postprocess/` - Organized (5 modules)

**Quality Metrics:**
- ✅ All 13 datasets building successfully
- ✅ 176 tests passing (100%)
- ✅ Zero regressions
- ✅ Deterministic output preserved

**Schema Version:** All datasets at 1.4.0
**Builder Version:** 0.15.0

---

## ✅ **v0.15.1 — Spell Refactoring** **[DATA]**

**Released:** December 21, 2025
**Status:** COMPLETE
**Priority:** HIGH - Data quality improvement
**Effort:** Medium (~3.5 hours)
**Consumer Impact:** BREAKING - Spell schema v1.4.0 → v1.5.0

**Goal:** Convert spell descriptions from single text strings to paragraph arrays for better formatting.

**Delivered:**

1. **Spell Description Paragraph Arrays** ✅
   - 319 spells with structured description arrays
   - 107 multi-paragraph spells (33%) properly segmented
   - 212 single-paragraph spells (67%) in array format
   - Breaking change: `text` field → `description` arrays

2. **Independent Schema Versioning** ✅
   - Removed global SCHEMA_VERSION constant
   - Each dataset tracks its own schema version
   - Enables independent dataset evolution
   - spell.schema.json: v1.4.0 → v1.5.0

3. **Centralized Text Cleaning** ✅
   - Fixed \t\r corruption in spell text
   - Clean paragraph formatting
   - Consistent whitespace handling

4. **Font Metadata Infrastructure** ✅
   - Raw spell format uses structured blocks with font metadata
   - Enables future semantic parsing (bolded spell names, etc.)
   - Foundation for enhanced text extraction

5. **Code Complexity Improvements** ✅
   - parse_spell_records: C901:18 → C901:5 (complexity reduction)
   - Better function decomposition
   - Improved maintainability

**Breaking Changes:**
- Spell schema v1.4.0 → v1.5.0
- Field change: `text: str` → `description: str[]`
- Consumers must update to handle arrays

**Files Modified:**
- `src/srd_builder/extract/extract_spells.py` - Added font metadata blocks
- `src/srd_builder/parse/parse_spells.py` - Paragraph segmentation
- `schemas/spell.schema.json` - v1.4.0 → v1.5.0
- `tests/` - Updated all spell tests to use description arrays

**Quality Metrics:**
- ✅ 319 spells with clean paragraph formatting
- ✅ 107 multi-paragraph spells properly segmented
- ✅ All tests passing (176 tests)
- ✅ Zero data loss during conversion

**Time:** 3 hours 25 minutes
**Schema Version:** spell.schema.json v1.5.0

---

## ✅ **v0.15.2 — Monster Refactoring** **[DATA]**

**Released:** December 21, 2025
**Status:** COMPLETE
**Priority:** HIGH - Data quality improvement
**Effort:** Low (~2 hours)
**Consumer Impact:** BREAKING - Monster schema v1.4.0 → v1.5.0

**Goal:** Convert monster trait/action descriptions from single text strings to paragraph arrays, matching spell format from v0.15.1.

**Delivered:**

1. **Monster Description Paragraph Arrays** ✅
   - 317 monsters with structured description arrays
   - 15 traits improved with multi-paragraph segmentation (15/501 = 3%)
   - Traits, actions, reactions, legendary_actions all use arrays
   - Breaking change: `text` field → `description` arrays

2. **Legacy Code Cleanup** ✅
   - Removed backward compatibility code
   - Clean single-format codebase
   - Simplified parsing logic (5 functions)
   - No more dual-format handling

3. **EXTRACTOR_VERSION Bump** ✅
   - 0.3.0 → 0.4.0
   - Font metadata blocks now standard for all extracted entities
   - Raw extraction format updated across all entity types

4. **Test Updates** ✅
   - All tests updated to use description arrays
   - Fixed 3 tests still using old 'text' field
   - 176 tests passing (100%)

**Breaking Changes:**
- Monster schema v1.4.0 → v1.5.0
- Field change: `text: str` → `description: str[]` for traits/actions/reactions/legendary_actions
- Consumers must update to handle arrays

**Files Modified:**
- `src/srd_builder/parse/parse_monsters.py` - Paragraph segmentation for traits/actions
- `src/srd_builder/postprocess/monsters.py` - Removed backward compatibility
- `schemas/monster.schema.json` - v1.4.0 → v1.5.0
- `src/srd_builder/constants.py` - EXTRACTOR_VERSION 0.3.0 → 0.4.0
- `tests/` - Updated tests to use description arrays

**Quality Metrics:**
- ✅ 317 monsters with paragraph arrays
- ✅ 15 multi-paragraph traits properly segmented
- ✅ All tests passing (176 tests)
- ✅ Clean codebase (no legacy format support)

**Time:** 2 hours
**Schema Version:** monster.schema.json v1.5.0
**Extractor Version:** 0.4.0

---

## **v0.16.0 — Magic Items Dataset** ✅ COMPLETE

**Released:** December 21, 2025 (schema v1.1.0)
**Status:** COMPLETE - 240 magic items with full metadata
**Priority:** HIGH - Core content for 5e gameplay
**Effort:** High (~25 hours)
**Consumer Impact:** NEW - Complete magic items dataset

**Goal:** Extract all SRD 5.1 magic items from PDF pages 206-253 with structured rarity, type, attunement, and metadata fields matching quality standards of other datasets.

**Delivered:**

1. **Magic Items Extraction** (extract_magic_items.py) ✅
   - Font-based extraction using GillSans-SemiBold 12pt headers
   - PDF pages 206-253 coverage (48 pages)
   - Multi-line item name merging (e.g., "Amulet of Proof against Detection and Location")
   - Metadata extraction from italic text (rarity, type, attunement)
   - Description text with font metadata preservation
   - 240 items extracted successfully (19 monster traits + 5 sentient rule headers filtered)

2. **Parsing & Structuring** (parse_magic_items.py) ✅
   - Rarity extraction: common, uncommon, rare, very rare, legendary, artifact, varies
   - Item type detection: Armor, Weapon, Wondrous item, Potion, Ring, Rod, Scroll, Staff, Wand
   - Attunement parsing:
     - `requires_attunement`: boolean flag
     - `attunement_requirements`: optional specific requirements
   - Description segmentation into paragraph arrays
   - ID generation with `magic_item:` prefix
   - simple_name using underscores (matching other datasets)

3. **Schema v1.1.0 (Standard Metadata)** ✅
   - Added `page`: PDF page number (required, 205-267)
   - Added `source`: Source document ("SRD_CC_v5.1", required)
   - Added `aliases`: Alternative names (optional array)
   - Added `summary`: One-sentence description (optional)
   - ID format: `magic_item:adamantine_armor` (with prefix)
   - simple_name format: `adamantine_armor` (underscores, not spaces)

4. **Indexing** ✅
   - `by_name`: name-based lookup
   - `by_rarity`: 7 rarity tiers
   - `by_type`: 18 item types
   - `by_attunement`: true/false grouping
   - Entity index generation
   - Stats tracking (total, rarities, types)

5. **CI/CD Updates** ✅
   - GitHub Actions: Replaced `black` with `ruff format`
   - Removed `isort` (ruff handles import sorting)
   - All linting and formatting checks pass

**Quality Metrics:**
- ✅ 240 magic items (100% of SRD 5.1 magic items section, pages 206-253)
- ✅ All items validate against schema v1.1.0
- ✅ 184 tests passing (17 magic items tests)
- ✅ No duplicate IDs or names
- ✅ All items have page numbers (206-253)
- ✅ All items have source field ("SRD_CC_v5.1")
- ✅ ~45% require attunement
- ✅ Sentient item rule headers filtered (5 items from page 251)
- ✅ Monster trait entries filtered (19 items from pages 257-259)

**Testing:**
- 17 tests in test_golden_magic_items.py
- Schema validation (all 264 items)
- Golden tests for known items
- Page number validation
- Source field validation
- ID prefix validation
- Simple name format validation

**Files Created:**
- `schemas/magic_item.schema.json` (v1.1.0)
- `src/srd_builder/extract/extract_magic_items.py`
- `src/srd_builder/parse/parse_magic_items.py`
- `tests/test_golden_magic_items.py`
- `tests/fixtures/magic_items/normalized/sample_items.json`

**Files Modified:**
- `src/srd_builder/build.py` - Integration
- `src/srd_builder/assemble/indexer.py` - Indexing
- `.github/workflows/ci.yml` - Updated black → ruff format

**Breaking Changes (v1.1.0 from v1.0.0):**
- IDs changed: `adamantine_armor` → `magic_item:adamantine_armor`
- simple_name format: `adamantine armor` → `adamantine_armor` (underscores)
- New required fields: `page`, `source`
- These changes align magic items with other datasets

**Equipment vs Magic Items:**
- `equipment.json`: Mundane items (cost, weight, basic properties)
- `magic_items.json`: Enchanted items (rarity, attunement, magical effects)
- Listed separately for clarity - magic items shown in SRD are common/known examples
- Note: Technically any item could be magical or enchanted
- Future: `variant_of` field could link magic items to base equipment

**What's Next:**
- v0.17.0: Rules Dataset (core mechanics, variant rules)
- Consider linking magic items to base equipment via variant_of
- Extract magic item tables (rarity/value) if found in PDF

---

## **v0.1.0 — Foundation** ✅

**Goal:** get a working build command and CI flow.

**Delivers**

* `build.py` runs end-to-end and creates `dist/<ruleset>/build_report.json`.
* `validate.py` exists (even if stubbed).
* CI passes: ruff, black, pytest, mypy.
* Directory layout fixed:

  ```
  src/srd_builder/
  rulesets/<ruleset>/raw/
  dist/<ruleset>/
  ```

*Status:* **COMPLETE** - Infrastructure and tooling in place.

### **v0.1.1 — Enhanced Build & Validation** ✅

**Improvements:**

* Build now ensures proper directory layout (`raw/`, `raw/extracted/`, `dist/data/`)
* PDF hash tracking - computes SHA256 and stores in `rulesets/<ruleset>/raw/meta.json`
* Validation confirms `build_report.json` exists before checking datasets
* PDF integrity verification - validates hash when PDF present
* Added smoke test for basic build functionality
* Better error messages and graceful handling of missing files

*All changes backwards compatible with v0.1.0.*

---

## **v0.2.0 — End-to-End Pipeline** ✅

**Goal:** prove the full build pipeline works with **fixture data** (not PDF extraction yet).

**What Works**

```
rulesets/srd_5_1/raw/monsters.json  (fixture from tests/)
   │
   ├─► parse_monsters.py      → field mapping
   ├─► postprocess/         → normalization & cleanup
   └─► indexer.py             → build lookups
   │
   ▼
dist/srd_5_1/data/monsters.json     # normalized output
dist/srd_5_1/data/index.json        # lookup maps
   │
   ▼
validate.py  ← schema validation passes
```

**Outputs**

```
dist/<ruleset>/build_report.json
dist/<ruleset>/data/monsters.json
dist/<ruleset>/data/index.json
```

**Commands**

```bash
python -m srd_builder.build --ruleset srd_5_1 --out dist
python -m srd_builder.validate --ruleset srd_5_1
```

> **Intent:** Confirm the complete data pipeline functions deterministically using controlled fixture data.

**Clarify schema stage:**

> `validate.py` confirms `monsters.json` complies with `/schemas/monster.schema.json` and that no timestamps exist in outputs.

**End with a definition of done checklist:**

```
✅ build and validate commands run cleanly
✅ deterministic outputs under dist/
✅ schema validation passes
✅ CI green (ruff, black, pytest)
```

*Status:* **COMPLETE** - All objectives achieved. Pipeline produces deterministic, validated output with metadata wrapper and expanded test coverage.

---

## **v0.3.0 — PDF Extraction & Parsing** ✅ COMPLETE

**Goal:** Extract monsters from PDF and parse all stat block fields into structured JSON.

**Status:** **COMPLETE** (v0.3.4 released)

### Delivered ✅

* **Extraction module** (`src/srd_builder/extract_monsters.py`)
  - 296 monsters extracted from pages 261-394
  - Font metadata (name, size, color, flags)
  - Layout info (column, bbox, positioning)
  - Page numbers per monster
  - Verbatim text blocks with formatting preserved
  - Zero extraction warnings

* **Parser implementation** (`parse_monsters.py`)
  - **18 fields at 100% coverage** when present in PDF
  - Font-based pattern recognition (12pt Bold names, 9.84pt stats)
  - Multi-block handling (split labels, cross-block values)
  - Edge case handling (split size/type, multi-line traits)
  - 296/296 monsters fully parsed (100% schema compliance)

* **Fields parsed:**
  - Core: name, size, type, alignment, AC, HP, speed
  - Abilities: strength, dexterity, constitution, intelligence, wisdom, charisma
  - Combat: saving throws, skills, damage resistances/immunities/vulnerabilities, condition immunities
  - Traits: traits, actions, reactions, legendary actions
  - Meta: senses, languages, challenge rating, XP value, page numbers
  - Summary: first trait text as mechanical summary

* **Validation framework** (`src/srd_builder/validate_monsters.py`)
  - Category completeness checks (8 categories, 44 known monsters)
  - Count validation (296 extracted, ~319 expected = 92.8% coverage)
  - Uniqueness verification
  - Field-by-field coverage analysis
  - Schema compliance validation

* **Build integration** (`build.py`)
  - Extraction runs automatically during build
  - PDF SHA-256 tracking in metadata
  - Schema version 1.1.0 with new fields

**Outputs**

```
rulesets/<ruleset>/raw/monsters.json        # 296 parsed monsters
dist/<ruleset>/data/monsters.json           # normalized output
dist/<ruleset>/data/index.json              # lookup maps
```

### Quality Metrics

**Coverage:**
- ✅ 296 monsters parsed (92.8% of expected 319)
- ✅ 18 fields at 100% coverage when present
- ✅ 101% trait detection (better than raw label count)
- ✅ Zero critical issues
- ✅ All 8 core categories complete

**vs Blackmoor Parser:**
- ✅ **+47% more monsters** (296 vs 201)
- ✅ **+4 additional fields** (languages, reactions, vulnerabilities, page refs)
- ✅ **Better accuracy:** 99% actions vs 93%, 100% senses vs 98%
- ✅ **Cleaner data:** no double-dash bugs or duplicate names

**Data Quality:**
- ✅ 100% schema compliance
- ✅ Deterministic output (no timestamps)
- ✅ 15 golden fixture tests passing
- ✅ Comprehensive quality reports (docs/COVERAGE_ANALYSIS.md)

### v0.3.x Releases

**v0.3.0** - Initial extraction + basic parsing
**v0.3.1** - Defense parsing (resistances/immunities/vulnerabilities/conditions)
**v0.3.2** - Skills and saving throws
**v0.3.3** - Senses, languages, 100% field coverage
**v0.3.4** - Split size/type fix, reactions parsing, feature-complete
**v0.3.5** - Summary and XP value fields, schema 1.1.0

---

## **v0.4.0 — Structured Field Parsing** ✅ COMPLETE

**Goal:** Transform simple fields into rich structured data while maintaining 100% coverage.

**Delivered**

* **Structured Armor Class**
  - Simple: `17` → Structured: `{"value": 17, "source": "natural armor"}`
  - 191 monsters with armor sources preserved (plate, chain mail, shields, etc.)
  - Maintains backwards compatibility (can flatten to simple integer)

* **Structured Hit Points**
  - Simple: `135` → Structured: `{"average": 135, "formula": "18d10+36"}`
  - 296 monsters with dice formulas preserved
  - Enables HP rerolling and scaling

* **Parser architecture** (`parse_monsters.py`)
  - Pure mapping layer (no I/O)
  - Regex-based field extraction
  - Maintains deterministic output

**Quality Metrics:**
- ✅ 296 monsters with structured fields
- ✅ 191 armor sources preserved (64%)
- ✅ 296 HP formulas preserved (100%)
- ✅ All tests passing (43 tests)
- ✅ Zero regressions

**Data Quality vs Blackmoor:**
- **+95 more monsters** (296 vs 201 = 47% more)
- **Richer AC data:** preserves armor sources vs simple integers
- **Richer HP data:** unified formula in HP object vs separate fields
- **Direct PDF extraction:** reproducible pipeline vs unknown source

**Note on Monster Count:**
The 296 vs 319 discrepancy (from v0.3.0) was based on incorrect expectations. The SRD 5.1 PDF (pages 261-394) contains exactly 296 distinct monster stat blocks, which we extract at 100% accuracy. The "319" was likely including NPCs, variants, or alternate forms not present as separate stat blocks in the SRD.

### v0.4.1 — Quality Improvements ✅ COMPLETE

**Goal:** Refine structured parsing and expand test coverage.

**Delivered**

* **Structured Speed Conditions**
  - Preserves `(hover)` in speed entries
  - 7 monsters with hover condition: Flying Sword, Air Elemental, Ghost, Invisible Stalker, Specter, Will-o'-Wisp, Wraith
  - Format: `{"fly": {"value": 50, "condition": "hover"}}`
  - Single-word conditions preserved, complex text ignored gracefully

* **Speed Mode Validation**
  - Verified all 5 D&D speed modes parsing correctly
  - walk: 296 monsters, fly: 101, swim: 59, climb: 31, burrow: 20
  - Includes edge cases: 16 monsters with 0 ft walk (sharks, ethereal creatures)

* **3-Ability Score Edge Case**
  - Verified constructs working correctly (INT/WIS/CHA = 1)
  - Examples: Animated Armor, Flying Sword, Rug of Smothering
  - No changes needed - already handled properly

* **Test Coverage Expansion**
  - Added 10 fundamental extraction tests (`test_extract_basic.py`)
  - Tests: completeness, structure, names, blocks, fonts, stats, pages, warnings, counts, font sizes
  - Total: 53 tests passing (was 43)

**Integration Context:**

srd-builder is the **upstream producer** for Blackmoor (downstream consumer):
- We extract and produce: `data/`, `schemas/`, `indexes/`
- They consume: our JSON files replace their 201 monsters with our 296
- Integration: simple file copy from `dist/srd_5_1/data/*`
- See `docs/INTEGRATION.md` for details

**Current State:** Monster extraction is production-ready at v0.4.1. Next focus: additional content types (equipment, spells, classes).

### v0.4.2 — Metadata & Provenance ✅ COMPLETE

**Goal:** Establish clean provenance and remove hardcoded assumptions from intermediary sources.

**Delivered**

* **Rich Metadata (`dist/srd_5_1/meta.json`)**
  - License information (CC-BY-4.0 with full attribution)
  - Build metadata (timestamp, versions, PDF hash)
  - Page index computed from actual extraction (monsters: pages 261-394)
  - File manifest (only includes extracted content)
  - Extraction status tracking
  - Schema version 1.1.0

* **Clean Provenance**
  - Removed all hardcoded page numbers from Blackmoor/TabylTop sources
  - Page ranges computed dynamically from extraction data
  - `pdf_meta.json` separation: input validation vs consumer metadata
  - Version bumped to 0.4.2 throughout codebase

* **Directory Cleanup**
  - Renamed `raw/meta.json` → `raw/pdf_meta.json` (clear separation of concerns)
  - Removed unused `raw/extracted/` directory
  - Moved historical research to `docs/archive/`
  - Minimized public Blackmoor references (internal project)

* **Test Improvements**
  - Fixed 2 skipped tests (updated paths from `rulesets/` to `dist/`)
  - Suppressed PyMuPDF SWIG deprecation warnings
  - Updated golden fixtures with v0.4.2
  - All 56 tests passing

* **Documentation**
  - Created `docs/PARKING_LOT.md` for deferred features (terminology.aliases)
  - Updated README.md with v0.4.2 info and meta.json structure
  - Archived phase1_research materials
  - Removed Blackmoor branding from public docs

**Integration Context:**

Metadata structure now provides complete provenance for downstream consumers:
- License compliance (CC-BY-4.0 attribution)
- Source traceability (PDF hash, page ranges)
- Extraction status (what's complete vs pending)
- Ready for multi-content-type extraction (equipment, spells, etc.)

---

## **v0.5.0 — Equipment Dataset** ✅ COMPLETE **[DATA]**

**Released:** October 2025
**Consumer Impact:** NEW - 111 equipment items added

**Released:** November 1, 2025

**Goal:** Extract equipment from SRD 5.1 tables with proper column mapping and structured parsing.

**Delivered**

* **Equipment Dataset (111 items)**
  - 6 armor items with correct AC structure and subcategories (light/medium/heavy)
  - 19+ weapons with damage, versatile damage, range parsing
  - 70+ gear items including adventuring gear, tools, mounts, trade goods
  - Schema v1.1.0 with hybrid approach (current fields + future magic item fields)

* **Critical Bugs Fixed (Phase 1 — 100%)**
  1. ✅ Armor AC parsing — Proper object structure with base, dex_bonus, max_bonus
  2. ✅ Weight parsing — Correct weight_lb (float) and weight_raw (string with units)
  3. ✅ Versatile damage — Extracted and structured for versatile weapons
  4. ✅ Range extraction — Proper range.normal and range.long for ranged/thrown weapons
  5. ✅ Armor subcategory detection — Correct light/medium/heavy classification

* **Architecture Improvements**
  - **ColumnMapper class** — Reliable 3-tier column detection (header-based → heuristic → category defaults)
  - **Name-based inference** — Armor subcategory lookup table for SRD 5.1 armor types
  - **Context tracking** — Multi-page table section awareness
  - **Section header filtering** — Prevents header rows from being extracted as items

**Quality Assessment:** 85% confidence overall
- Armor: 95% (all validated)
- Weapons: 90% (damage, versatile, range tested)
- Gear: 70% (basic fields likely correct, untested)
- Edge cases: 60% (ammunition, mounts, packs need validation)

**Known Issues:**
- Shield subcategory shows "medium" instead of null
- Weapon subcategories use raw strings ("Martial Melee") vs normalized ("martial_melee")
- Properties are raw strings, should be normalized arrays
- Gear items need validation (70+ items untested)

**Lessons Learned:**
- Multi-page table handling is complex (PyMuPDF splits unpredictably)
- Context propagation is fragile across pages
- Name-based inference is pragmatic when context fails
- Heuristics need constraints (e.g., weight detection required "lb" to avoid false positives)
- Table metadata discovery would prevent per-table debugging cycles

**Production Bundle:**
```
dist/srd_5_1/
├── data/
│   ├── monsters.json      # 296 monsters
│   ├── equipment.json     # 111 items ✅ NEW
│   ├── index.json
│   └── meta.json
├── schemas/
│   ├── monster.schema.json (v1.1.0)
│   └── equipment.schema.json (v1.1.0) ✅ NEW
└── docs/
```

---

## **v0.5.1 — Action Parsing & Ability Modifiers** ✅ COMPLETE **[DATA]**

**Released:** November 1, 2025
**Consumer Impact:** NEW - Structured combat fields (attack_type, to_hit, damage, ability modifiers)

**Goal:** Deliver HIGH priority Blackmoor requests for structured combat data.

**Delivered**

* **Action Parsing (472/884 actions)**
  - New parse_actions.py module with regex-based field extraction
  - Fields: attack_type, to_hit, reach/range, damage (average/dice/type), saving_throw
  - Applies to actions, legendary_actions, and reactions
  - Preserves original text field for fallback
  - 14 comprehensive tests (all passing)

* **Ability Score Modifiers**
  - Calculated (score - 10) // 2 for all abilities
  - Added *_modifier fields alongside base scores
  - Example: {"strength": 21, "strength_modifier": 5}
  - 5 tests (all passing)

* **Schema Version Management**
  - Semantic versioning: MAJOR.MINOR.PATCH
  - v1.1.0 → v1.2.0 (MINOR bump for additive changes)
  - Synchronized all schemas (monster, equipment, spell)
  - Test suite: 82/83 passing (1 pre-existing failure)

**Benefits for Blackmoor:**
- Direct access to combat stats without text parsing
- Enables automated attack resolution
- Supports damage calculation in VTT combat engine
- Structured saving throw data for DC checks

**Quality Metrics:**
- Coverage: 472/884 actions (53.4%) with attack_type parsing
- Remaining 47% are non-attack actions (Multiattack, utility abilities)
- All new features have comprehensive test coverage
- Fixtures updated to current extraction format

---

## **v0.5.2 — Quality & Stability Release** ✅ COMPLETE **[INFRASTRUCTURE]**

**Released:** November 2025
**Consumer Impact:** NONE - Same data as v0.5.1, internal improvements only

**Goal:** Internal quality improvements and infrastructure hardening (no customer-facing data changes).

**What's in v0.5.2 for Blackmoor:**
- **No new data fields** - This is a quality/infrastructure release
- **Same monster and equipment data** as v0.5.1
- **Enhanced reliability** - Better version tracking and test coverage
- **Preparation for spells** - Infrastructure ready for v0.6.0

**For Consumers:**
- Output files are identical to v0.5.1 (monsters.json, equipment.json)
- Schema version unchanged (1.2.0)
- Package version updated to 0.5.2 in `generated_by` metadata

**Technical Improvements (Internal)**

* **Version Management Consolidation**
  - Created `constants.py` for shared version constants
  - Three independent versions: `__version__` (0.5.2), `EXTRACTOR_VERSION` (0.3.0), `SCHEMA_VERSION` (1.2.0)
  - Removed redundant version tracking
  - Clear documentation on when each version changes

* **Test Infrastructure**
  - Split tests into unit (90) vs package validation (2)
  - Faster CI (no build required for unit tests)
  - 92/92 tests passing
  - Tests now validate against constants (never get out of sync)

**Summary for Blackmoor:**
This is a **maintenance release** with no new features or data changes. Safe to skip if you're already on v0.5.1. Recommend waiting for v0.6.0 (Spells) for the next major update.

---

## **v0.5.3 — Package Structure Refactoring** ✅ COMPLETE **[INFRASTRUCTURE]**

**Released:** November 1, 2025
**Consumer Impact:** BREAKING - File paths changed (simple migration)

**Goal:** Align package structure with standard data package conventions and simplify Blackmoor integration.

**What Changed:**
- **Data files moved to package root** - No more nested `data/` subdirectory
- **Simpler paths** - `monsters.json` instead of `data/monsters.json`
- **Supporting files stay organized** - `schemas/` and `docs/` remain in subdirectories

**Package Structure (Before → After):**
```
Before (v0.5.2):              After (v0.5.3):
dist/srd_5_1/                 dist/srd_5_1/
├── data/                     ├── monsters.json      ← At root
│   ├── monsters.json         ├── equipment.json
│   ├── equipment.json        ├── index.json
│   ├── index.json            ├── meta.json
│   └── meta.json             ├── README.md
├── README.md                 ├── build_report.json
├── build_report.json         ├── schemas/
├── schemas/                  └── docs/
└── docs/
```

**Migration for Blackmoor:**
```python
# Old (v0.5.2):
monsters_path = ruleset_dir / "data" / "data" / "monsters.json"  # Double nesting!

# New (v0.5.3):
monsters_path = ruleset_dir / "data" / "monsters.json"  # Clean!
```

**Why This Change?**
1. **Standard convention** - Most data packages put data at root, metadata in subdirs
2. **Simpler integration** - One less directory level to navigate
3. **Clearer structure** - Immediately visible what files are the actual data
4. **Customer feedback** - Blackmoor team requested this alignment

**Technical Details:**
- All 92 tests passing with new structure
- Validation updated: `python -m srd_builder.validate --ruleset srd_5_1`
- Documentation updated (README, BUNDLE_README)
- meta.json file paths updated (no `data/` prefix)

**Summary for Blackmoor:**
This is a **breaking change** but migration is straightforward - just remove one `"data"` from your path construction. The data content is identical to v0.5.2. Recommend updating to v0.5.3 before v0.6.0 (Spells) to get the cleaner structure.

---

## **v0.5.5 — Table Metadata Discovery (Phase 0.5)** ✅ MERGED INTO v0.7.0

**Original Goal:** Build infrastructure for systematic table discovery to prevent per-table debugging cycles.

**Status:** **MERGED** — This work is now part of v0.7.0 (Reference Tables + Table Indexer)

**Why the merge?**
- v0.7.0 already requires building table extraction infrastructure
- Building table discovery at same time is efficient (one-time investment)
- Prevents building reference tables with heuristics, then rebuilding with metadata later
- Table indexer provides validation baseline for all future table work

**Original Problem:** Current heuristic approach works but doesn't scale
- Equipment armor subcategory fix used name-based inference (pragmatic but brittle)
- PDF table layouts are complex, context tracking unreliable
- Each new table requires custom debugging and fixes
- No validation capability ("did we extract all tables?")

**Solution (Now in v0.7.0):** `table_indexer.py` + `table_metadata.json`
```python
table_indexer.discover_tables() → table_metadata.json
{
  "tables": [
    {
      "id": "equipment_armor",
      "pages": [63, 64],
      "headers": ["Armor", "Cost", "Armor Class (AC)", "Strength", "Stealth", "Weight"],
      "row_count": 14,
      "bbox": [x, y, width, height],
      "sections": [
        {"name": "Light Armor", "rows": 3},
        {"name": "Medium Armor", "rows": 5},
        {"name": "Heavy Armor", "rows": 4}
      ]
    }
  ]
}
```

**Benefits:**
- Deterministic column mapping (no heuristics)
- Validation: compare extracted items to expected row counts
- Documentation: PDF structure visible to maintainers
- Prevents future cycles of per-table fixes
- Enables quality metrics: "extracted 12/12 expected tables"

**See:** v0.7.0 for full implementation details

---

## **v0.6.2 — Spells Dataset** ✅ COMPLETE **[DATA]**

**Released:** November 2025
**Priority:** HIGH (Blackmoor customer request)
**Consumer Impact:** NEW - 319 spells with structured fields

**Goal:** Extract and structure D&D 5e spells from SRD 5.1.

**Why Spells Next?**
- D&D gameplay is spell-heavy for casters
- Complements monsters (many have spellcasting) and equipment
- Critical for character actions in combat/narrative systems
- Different extraction pattern than tables (validates architecture)

**Scope**
- Estimated ~300-400 spells in SRD 5.1
- Schema proposal: docs/external/blackmoor/spell_schema_proposal.md
- Fields: level, school, casting_time, range, components, duration, concentration
- Structured data: damage, healing, saving_throws, area_of_effect
- Index by: level, school, name

**Schema Approach (v1.2.0 → v1.3.0)**
- MINOR bump for additive changes (new spell.schema.json)
- Core fields: id, simple_name, name, level, school, text
- Optional fields: damage, healing, save, attack, area_of_effect
- Components: {verbal: bool, somatic: bool, material: bool, material_description: string}
- Preserve raw text for complex spells

**Implementation Pattern**
```
extract_spells.py → parse_spells.py → postprocess/ → indexer.py
```

**Success Criteria**
- [x] ~300+ spells extracted (319 total)
- [x] Schema v1.3.0 validated
- [x] Index by level, school, name
- [x] Test coverage: extraction, parsing, validation
- [x] Data quality validation (empty text detection, duplicate detection)

**What Shipped:**
- 319 spells with structured fields (level, school, casting, components, effects)
- Effects parsing: damage (472/884 actions), healing, saves, attacks, area
- Scaling: slot-based upcast and character-level cantrip scaling
- Fixed 7 spells with empty text (multi-page spell description edge case)
- Equipment deduplication (111→106 items, removed duplicate pot-iron)
- Container capacity data for 8 containers with `container: true` property
- Data quality validation catches empty text and duplicate IDs

---

## **v0.6.3 — Path Fix** ✅ COMPLETE **[BUGFIX]**

**Released:** November 2025
**Priority:** LOW (cosmetic fix)
**Consumer Impact:** Minor - corrected relative path in metadata

**Goal:** Fix incorrect `build_report.json` path reference in output metadata.

**What Shipped:**
- Fixed `build_report` path from `../build_report.json` to `./build_report.json`
- All output files now correctly reference build report in same directory
- Updated test expectations and fixtures to match corrected path

---

## **v0.6.4 — Parsing Gap Fixes** ✅ COMPLETE **[DATA QUALITY]**

**Released:** November 2025
**Priority:** HIGH
**Consumer Impact:** Significant improvements to spell data quality

**Goal:** Close critical parsing gaps identified in v0.6.3 confidence assessment.

**What Shipped:**

1. **Ritual flag extraction** (CRITICAL BUG FIX) ✅
   - Fixed: 0% → 9% (29 ritual spells)
   - Root cause: Parser checked wrong field (`casting_time` vs `level_and_school`)
   - Examples: Detect Magic, Identify, Find Familiar, Alarm, Commune
   - Commit: 3049c70

2. **Area-of-effect parsing** (NEW FEATURE) ✅
   - Implemented: 0% → 17% (55 spells with structured area data)
   - Handles PDF spacing artifacts ("20- foot- radius sphere")
   - Two patterns: standard shapes + line spells
   - Examples: Fireball (20-foot sphere), Burning Hands (15-foot cone), Lightning Bolt (100-foot line)
   - Commit: 3049c70

3. **Healing effects** (NEW FEATURE) ✅
   - Implemented: 0% → 2% (5 dice-based healing spells)
   - Pattern: "regains hit points equal to XdX"
   - Schema note: Fixed-amount healing excluded (requires dice pattern)
   - Examples: Cure Wounds (1d8), Healing Word (1d4), Mass Cure Wounds (3d8)
   - Commit: 37927ae

4. **Attack roll effects** (NEW FEATURE) ✅
   - Implemented: 0% → 6% (19 attack spells)
   - Schema-compliant types: `melee_spell`, `ranged_spell`
   - Examples: Fire Bolt, Chill Touch (ranged), Shocking Grasp, Contagion (melee)
   - Commit: 37927ae

5. **Equipment category** (NON-ISSUE) ✅
   - Verified: "gear" is correct primary category (schema-compliant)
   - Design note: "adventuring_gear" would be subcategory/property/alias if needed
   - All equipment tests passing

**Impact:**
- Ritual flag: 0% → 100% (29 spells, manually verified v0.8.2)
- Effects coverage: 44% → 52% (+8 percentage points, 140→166 spells)
- All 113 tests passing
- Schemas remain at v1.3.0 (no breaking changes)

**Why v0.6.4 (not v0.7.0)?**
These are quality improvements to existing v0.6.x spell/equipment data, not new datasets. Keeping within v0.6.x patch series maintains semantic versioning and allows v0.7.0 to remain Classes & Lineages as originally planned.

---

## **v0.6.5 — Version Management Tooling** ✅ COMPLETE **[TOOLING]**

**Released:** November 2025
**Priority:** LOW (developer experience improvement)
**Consumer Impact:** None (internal tooling only)

**Goal:** Automate version bump workflow to eliminate manual errors.

**What Shipped:**
- `scripts/bump_version.py` - Automated version management script
  - Updates `__version__` in `__init__.py`
  - Regenerates all test fixtures with new version + schema version
  - Updates README.md build pipeline version
  - Runs full test suite for verification
  - Creates detailed git commit with all changes

**Usage:**
```bash
python scripts/bump_version.py 0.6.6
make bump-version VERSION=0.6.6
python scripts/bump_version.py 0.7.0 --no-commit  # Preview only
```

**Benefits:**
- Eliminates manual fixture regeneration steps
- Ensures version consistency across 5+ files
- Catches missing ROADMAP.md documentation via test
- Standardizes commit messages
- Reduces release preparation time

---

## **v0.7.0 — Reference Tables Dataset + Table Indexer** **[DATA + INFRASTRUCTURE]** ✅ **COMPLETE**

**Status:** SHIPPED - Reference tables extracted and indexed
**Priority:** HIGH (foundational for other datasets + prevents per-table debugging)
**Effort:** Medium (includes deferred v0.5.5 table metadata work)
**Consumer Impact:** NEW - ~10-15 reference tables + validation infrastructure

**Goal:** Extract reusable reference tables from SRD 5.1 AND build systematic table discovery infrastructure.

**Why Tables + Indexer Together?**
- Already building table extraction - perfect time to build it right
- Needed by Classes (level progression, proficiency bonus)
- Needed by Spells (spell slots by level)
- Needed by general gameplay (services, travel pace, carrying capacity)
- Prevents future per-table debugging cycles (original v0.5.5 motivation)
- Table metadata enables validation: "Did we extract all expected tables?"
- Validates our table extraction infrastructure for public consumption

**Scope - Part 1: Table Indexer (Infrastructure)**
- **NEW:** `table_indexer.py` - Scan entire PDF for tables
- Generate `table_metadata.json` with comprehensive metadata:
  - Table locations (pages, bounding boxes)
  - Headers and column count
  - Row counts (actual vs expected)
  - Section context (chapter, subsection)
- Validation baseline for extraction quality
- Prevents "did we miss any tables?" uncertainty

**Scope - Part 2: Reference Tables (Consumer Data)**
- **HIGH Priority:** ~12 core tables (documented in `scripts/table_targets.py`)
  - Ability scores and modifiers
  - Proficiency bonus by level
  - Experience points by CR
  - Spell slots by class level
  - Cantrip damage by level
  - Travel pace
  - Services, food/drink/lodging
  - Creature size categories
- **MEDIUM/LOW:** Deferred if time-boxed
  - Carrying capacity, lifestyle expenses, condition effects

**Schema (table.schema.json)**
```json
{
  "id": "table:experience_by_cr",
  "simple_name": "experience_by_cr",
  "name": "Experience Points by Challenge Rating",
  "summary": "XP rewards for defeating monsters",
  "columns": [
    {"name": "CR", "type": "string"},
    {"name": "XP", "type": "integer"}
  ],
  "rows": [
    ["0", 10],
    ["1/8", 25],
    ["1", 200]
  ],
  "page": 57,
  "category": "combat"
}
```

**Implementation:**
- `table_indexer.py` - PDF-wide table discovery (uses PyMuPDF find_tables())
- `extract_tables.py` - Extract specific reference tables (uses metadata)
- `parse_tables.py` - Normalize to schema (IDs, types, summaries)
- `scripts/table_targets.py` - Target list with priorities

**Benefits of Combined Approach:**
- One-time investment in table infrastructure pays dividends
- Metadata enables quality validation for all future table work
- Equipment extraction can later use same metadata for validation
- Classes/features datasets will benefit from proven table patterns

---

## **v0.8.0 — Classes & Lineages** **[DATA]** ✅ **COMPLETE**

**Status:** SHIPPED - Lineages extracted (13 entries), Classes deferred to v0.8.2
**Goal:** Extract character creation content.

**Scope:**
- Classes (complex with level progression tables) - **Pages 8-55**
- Lineages/Races (character creation features) - **Pages 3-7**
- **Terminology aliases** (add `terminology.aliases` to meta.json: `{"races": "lineages"}`)

**Priority:** MEDIUM - Important for character creation, but NPCs use monster stats

**Why Classes After Tables?**
- Core D&D content for character building
- Complex extraction (level progression tables)
- **Depends on v0.7.0 tables** (proficiency bonus, spell slots)
- Validates table extraction architecture
- Complements existing monster, equipment, and spell data
- Terminology aliases enable backward-compatible naming

**Lineage/Race Terminology:**
- Output file: `lineages.json`
- Field namespace: `lineage:*` (e.g., `lineage:dwarf`)
- meta.json will include: `"terminology": {"aliases": {"races": "lineages"}}`
- Maintains modern 5e terminology while enabling discoverability

**Classes Details:**
- 12 classes: Barbarian, Bard, Cleric, Druid, Fighter, Monk, Paladin, Ranger, Rogue, Sorcerer, Warlock, Wizard
- Output file: `classes.json`
- Field namespace: `class:*` (e.g., `class:fighter`)
- Includes: hit die, proficiencies, features, subclasses, level progression

---

## **v0.8.1 — Comprehensive Alias System & PDF Metadata** **[QUALITY]** ✅ **COMPLETE**

**Status:** SHIPPED - Three-level alias system, PDF metadata extraction, auto-generated data dictionary
**Goal:** Enhance discoverability and eliminate hardcoded metadata.

**Scope:
- **Three-level alias pattern:**
  - Index-level: Terminology aliases in `index.json` (`{"races": "lineages", "race": "lineage"}`)
  - Entity-level: Optional `aliases` field in all schemas (equipment, lineage, spell, monster, table)
  - Indexer-level: Automatic alias expansion in `by_name` indexes
- **PDF metadata extraction:**
  - Extract version, license, URLs, attribution from PDF page 1
  - Replace hardcoded values in meta.json with authoritative PDF data
  - New module: `extract_pdf_metadata.py`
- **Auto-generated data dictionary:**
  - `generate_data_dictionary.py` creates `DATA_DICTIONARY.md` from schemas
  - Swagger/OpenAPI-style field reference
  - Eliminates manual documentation maintenance

**Why This Matters:**
- **Discoverability:** Consumers can search by alternative names ("flask", "tankard") → `flask_or_tankard`
- **Backward compatibility:** Old code using "race" still works via index-level aliases
- **Authoritative metadata:** PDF is source of truth, not hardcoded values
- **Maintainability:** Schema changes automatically update documentation

**Implementation Details:**
- Index-level aliases enable categorical mappings (races → lineages)
- Entity-level aliases stored in data, automatically indexed
- `by_name` indexes include all aliases for transparent lookups
- PDF extraction runs during build, falls back to constants if unavailable
- Data dictionary auto-generated from JSON schemas with full validation rules

**Documentation:**
- `docs/ARCHITECTURE.md` - Added alias system architecture section
- `docs/SCHEMAS.md` - Added aliases field documentation
- `docs/BUNDLE_README.md` - Updated with alias usage examples
- `docs/DATA_DICTIONARY.md` - Auto-generated field reference (Swagger-style)

---

## **v0.8.2 — Classes Dataset** **[DATA]** ✅ **COMPLETE**

**Status:** SHIPPED - All 12 classes implemented with progression data
**Priority:** HIGH - Needed for Blackmoor distribution
**Effort:** Medium
**Consumer Impact:** NEW - 12 character classes with full progression

**Goal:** Complete character creation datasets with classes implementation.

**Scope:**
- 12 classes: Barbarian, Bard, Cleric, Druid, Fighter, Monk, Paladin, Ranger, Rogue, Sorcerer, Warlock, Wizard
- Output file: `classes.json`
- Field namespace: `class:*` (e.g., `class:fighter`)
- Includes: hit die, proficiencies, features, subclasses, level progression
- Table references: Each class references progression table + proficiency_bonus + spell slots (if applicable)

**Implementation:**
- `schemas/class.schema.json` v1.3.0 - Matches schema standards with aliases support
- `src/srd_builder/rulesets/srd_5_1/class_targets.py` - Canonical class data from pages 8-55 (retired in v0.27.2; replaced by live `extract_classes.py`)
- `src/srd_builder/parse/parse_classes.py` - Pure parsing (no I/O); takes `class_data=` from extractor since v0.27.2
- `src/srd_builder/indexer.py` - Added `build_class_index()` with by_name, by_hit_die, by_primary_ability
- `src/srd_builder/build.py` - Integrated classes into build pipeline

**Deferred to Future:**
- Class progression tables extraction (12 tables, pages 8-55)
- Currently class progression data is in `progression` field as simplified text
- Full table extraction documented in `docs/PARKING_LOT.md`

**Meta.json Updates:**
- `page_index.classes`: Pages 8-55
- `page_index.lineages`: Pages 3-7 (fixed - was missing)
- `files.classes`: "classes.json"
- `extraction_status.classes`: "complete"

---

## **v0.8.3 — Equipment Cleanup** **[QUALITY]** ✅ **COMPLETE**

**Status:** SHIPPED - Equipment properties cleaned, proficiency field added
**Priority:** HIGH - Data quality improvement for Blackmoor
**Effort:** Low
**Consumer Impact:** IMPROVED - Cleaner data, better weapon indexing

**Goal:** Clean equipment data and add weapon proficiency field.

**Changes:**
1. **Clean Properties Array**
   - Stripped embedded data from properties: `"versatile (1d10)"` → `"versatile"`
   - Fixed Unicode dash issues: `"two-­‐handed"` → `"two_handed"`
   - Extracted embedded data to structured fields before cleaning

2. **Added Proficiency Field**
   - New field: `proficiency: "simple" | "martial"` for weapons
   - Section-based extraction with name-based fallback
   - Independent from `weapon_type` field for flexible querying

3. **Updated Indexes**
   - Added `by_proficiency` index: simple (7), martial (11)
   - Added `by_weapon_type` index: melee (7), ranged (8)
   - Enables queries: "all simple weapons", "all martial melee weapons"

4. **Data Integrity**
   - `versatile_damage` extracted before property cleaning
   - `range` extracted before property cleaning
   - All structured fields preserved

**Files Modified:**
- `src/srd_builder/parse_equipment.py` - Property cleaning, proficiency extraction
- `src/srd_builder/extract_equipment.py` - Fixed weapon subcategory markers
- `src/srd_builder/indexer.py` - Added proficiency and weapon_type indexes
- `src/srd_builder/postprocess/` - Added proficiency to optional fields
- `tests/test_parse_equipment.py` - Updated for clean properties

**Schema:** 1.3.0 (no bump - additive changes only, pre-handoff)

---

## **v0.8.4 — Character Creation Blockers** **[QUALITY]** ✅ **COMPLETE**

**Released:** November 3, 2025
**Status:** SHIPPED - All character creation blockers resolved
**Priority:** CRITICAL - Blocked character creation entirely
**Effort:** Low (small extraction improvements)
**Consumer Impact:** CRITICAL - Unblocks character creation flow

**Goal:** Add missing critical fields to lineages, classes, and spells to unblock Blackmoor's character creation.

**Blackmoor Feedback:**
Real-world integration testing revealed 3 critical gaps not in TODO.md:
1. Lineages missing ability score increases (Human has no +1 all stats)
2. Classes missing primary ability and saving throw proficiencies
3. Spells missing range field (blocks ranged spell attacks)

**Delivered:**

1. **Lineage Ability Modifiers** ✅
   - Renamed: `ability_increases` → `ability_modifiers` (future-proofed for 3.5e negative values)
   - All 13 lineages updated with modifiers
   - Example: Human → `ability_modifiers: {strength:1, dexterity:1, constitution:1, intelligence:1, wisdom:1, charisma:1}`
   - Example: Dwarf → `ability_modifiers: {constitution:2}`
   - Impact: Enables character creation, supports future editions

2. **Class Saving Throw Proficiencies** ✅
   - Renamed: `saves` → `saving_throw_proficiencies` (clearer naming per Blackmoor)
   - Normalized: `["Str","Dex"]` → `["strength","dexterity"]` (consistent with rest of schema)
   - All 12 classes updated
   - Example: Fighter → `primary_abilities: ["strength","dexterity"]`, `saving_throw_proficiencies: ["strength","constitution"]`
   - Impact: Enables character sheet generation, multiclass prerequisites

3. **Subrace Parent Lineage Links** ✅
   - Added `parent_lineage` reference field to subraces
   - 4 subraces link to parents: Hill Dwarf → `lineage:dwarf`, High Elf → `lineage:elf`, etc.
   - Impact: Enables trait inheritance resolution

4. **Spell Range Field** ✅
   - Complete range structure redesign: `{type, distance?, area?}`
   - All 319 spells with range data (183 ranged, 68 self, 65 touch, 14 with area)
   - Handles complex ranges: "Self (15-foot cone)" → `{type:"self", area:{shape:"cone", size:{value:15, unit:"feet"}}}`
   - Fixed Unicode dash handling in PDF extraction
   - Impact: Enables ranged spell attacks, spell targeting, VTT integration

**Quality Metrics:**
- ✅ All 6 datasets production-ready (5-star for Blackmoor)
- ✅ 114 tests passing
- ✅ Zero lineages without ability_modifiers
- ✅ All subraces have parent_lineage
- ✅ All classes have saving_throw_proficiencies
- ✅ Zero spells with null range

**Breaking Changes:**
- Schema: 1.3.0 → 1.4.0
- Lineages: `ability_increases` → `ability_modifiers`, added `parent_lineage`
- Classes: `saves` → `saving_throw_proficiencies`, lowercase ability names
- Spells: Range structure completely redesigned

---

## **v0.8.5 — Spell Enhancements** **[QUALITY]** ✅ **COMPLETE**

**Released:** November 3, 2025
**Status:** SHIPPED - Spell mechanics polish complete
**Priority:** HIGH - Needed for spellcasting gameplay
**Effort:** Medium
**Consumer Impact:** IMPROVED - Complete spell mechanics

**Goal:** Complete spell mechanics coverage for healing, area of effect, and edge cases.

**Delivered:**

1. **Spell Healing Coverage** ✅
   - Coverage: 0% → 100% (10/10 healing spells)
   - Three pattern types implemented:
     - **Dice-based:** `{dice: "1d8"}` - Cure Wounds, Healing Word, Mass Cure Wounds, Mass Healing Word, Prayer of Healing
     - **Dice with modifier:** `{dice: "4d8+15"}` - Regenerate
     - **Fixed amount:** `{amount: 70}` - Heal (70 HP), Mass Heal (700 HP)
     - **Conditional:** `{condition: "half the amount of necrotic damage dealt"}` - Vampiric Touch, Wish
   - Schema: Updated to support three healing types via oneOf (dice, amount, condition)
   - Captures all healing mechanics including full restoration and conditional healing

2. **Area of Effect Improvements** ✅
   - Coverage: 17.2% → 24.8% (+43% improvement, 55 → 79 spells)
   - Five new patterns implemented:
     - Cylinder with height: "10-foot-radius, 40-foot-high cylinder"
     - Cylinder reversed: "10 feet tall with a 60-foot radius"
     - Diameter: "5-foot-diameter sphere"
     - Radius-only (defaults to sphere): "10-foot radius"
     - Standard shapes: "X-foot radius sphere/cone/cube/cylinder"
   - Breakdown by shape: sphere (41), cube (20), line (8), cone (5), cylinder (5)
   - Examples: Flame Strike, Antilife Shell, Call Lightning, Flaming Sphere all captured

3. **Spell Range Field** ✅
   - Coverage: 100% (319/319 spells)
   - Already complete from v0.8.4
   - Location note: Range data stored in `spell.casting.range` object
   - Structure: `casting: {time, range, duration, concentration, ritual}`
   - Design rationale: All casting mechanics grouped together (semantically logical)
   - Types: ranged (183), self (68), touch (65), sight (2), unlimited (1)

**Quality Metrics:**
- ✅ 10/10 healing spells captured (100%)
- ✅ 79/319 spells with area data (24.8%)
- ✅ 319/319 spells with range data (100%)
- ✅ 114 tests passing
- ✅ 16 new tests added for healing/AOE patterns

**Documentation Notes:**
- **Range field location:** `spell.casting.range` (nested in casting object)
  - Groups all casting mechanics: time, range, duration, concentration, ritual
  - Design is intentional and semantically logical
  - Consumer tip: Access via `spell["casting"]["range"]` not `spell["range"]`

**Conditions Notes:**
- Created `docs/CONDITIONS_NOTES.md` for future v0.10.0 work
- Identified condition-like spell effects: Beacon of Hope (buff), Chill Touch (debuff)
- Deferred to Conditions dataset for proper cross-referencing

**Schema:** 1.4.0 (healing schema updated with oneOf for three types)

---

## **v0.8.6 — Spell Duration Restructure** **[QUALITY]** ✅ **COMPLETE**

**Released:** November 4, 2025
**Status:** SHIPPED - Duration field restructured per Blackmoor feedback
**Priority:** MEDIUM - API discoverability improvement
**Effort:** Low (schema + parser change)
**Consumer Impact:** IMPROVED - Concentration more discoverable

**Goal:** Make concentration requirements more discoverable by restructuring duration field.

**Blackmoor Feedback:**
- Concentration was buried: `spell.casting.concentration` separate from duration
- Proposed: Move duration to top level with structured object including concentration

**Delivered:**

1. **Duration Field Restructure** ✅
   - **Before:** `casting.duration` (string) + `casting.concentration` (boolean)
   - **After:** `duration` (object at top level with `requires_concentration` + `length`)
   - Structure: `{requires_concentration: boolean, length: string}`
   - Example (no concentration): `{requires_concentration: false, length: "instantaneous"}`
   - Example (with concentration): `{requires_concentration: true, length: "up to 1 minute"}`
   - Impact: Concentration is now semantically part of duration, easier to discover

2. **Schema Updates** ✅
   - Removed: `casting.concentration` field
   - Removed: `casting.duration` from casting object
   - Added: Top-level `duration` object with `requires_concentration` and `length` properties
   - Schema version: 1.4.0 → 1.5.0

3. **Parser Updates** ✅
   - `_parse_duration()` now returns structured object instead of tuple
   - Duration output at spell top level instead of nested in casting
   - All 319 spells updated with new structure

**Quality Metrics:**
- ✅ 319/319 spells with new duration structure
- ✅ 122/319 spells require concentration (38.2%)
- ✅ All tests passing (30 parse_spells tests)

**Breaking Changes:**
- Schema: 1.4.0 → 1.5.0
- Spells: Duration moved from `casting.duration` to top-level `duration` object
- Spells: Removed `casting.concentration` field (now `duration.requires_concentration`)

**Consumer Migration:**
```javascript
// Before (v0.8.5)
const duration = spell.casting.duration;  // "up to 1 minute"
const needsConcentration = spell.casting.concentration;  // true

// After (v0.8.6)
const duration = spell.duration.length;  // "up to 1 minute"
const needsConcentration = spell.duration.requires_concentration;  // true
```

---

## **v0.9.0 — Text-Based Table Extraction** **[INFRASTRUCTURE + DATA]** ✅ **COMPLETE**

**Released:** November 4, 2025
**Status:** SHIPPED - Coordinate-based extraction breakthrough
**Priority:** HIGH - Unlocked equipment tables
**Effort:** Medium (new extraction method + infrastructure)
**Consumer Impact:** NEW - 3 equipment tables (26 total, up from 23)

**Goal:** Build text-based table extraction for tables without grid borders, expand equipment coverage.

### Phase 1: Infrastructure Refactor ✅

**Problem Statement:**
- extract_tables.py grew to 1508 lines with massive duplication
- 26 nearly identical extraction methods (one per table)
- Hardcoded table data mixed with extraction logic
- Adding new tables required copy-pasting entire methods

**Problem Statement:**
- extract_tables.py grew to 1508 lines with massive duplication
- 26 nearly identical extraction methods (one per table)
- Hardcoded table data mixed with extraction logic
- Adding new tables required copy-pasting entire methods

**Delivered:**

1. **Modular Architecture** ✅
   - Created `table_extraction/` package with 4 focused modules
   - `__init__.py` - Public API (9 lines)
   - `patterns.py` - Unified extraction engine (~100 lines)
   - `reference_data.py` - All table configurations (690 lines)
   - `extractor.py` - Routing & PyMuPDF integration (~230 lines)

2. **Unified Extraction Engine** ✅
   - Replaced 26 duplicate methods with single `extract_by_config()` function
   - Data-driven approach: config structure determines extraction behavior
   - Checks for "rows" (static data), "formula" (calculated), or "data" (lookup)
   - Example: Ability scores use formula `lambda score: (score - 10) // 2`

3. **Organized Reference Data** ✅
   - `CALCULATED_TABLES` - 3 formula/lookup tables (ability scores, proficiency, carrying capacity)
   - `REFERENCE_TABLES` - 5 static tables (CR/XP, spell slots, cantrip damage, travel pace, creature size)
   - `PRICING_TABLES` - 3 pricing tables (food/lodging, services, lifestyle)
   - `CLASS_PROGRESSIONS` - 12 class tables (all D&D classes, 20 levels each)
   - `get_table_data()` - Unified lookup with fallback chain

4. **Archived Old Code** ✅
   - Moved extract_tables.py → archived/extract_tables_v0.7.0.py
   - Added comprehensive header explaining refactor

**Quality Metrics:**
- ✅ Code reduced: 1508 lines → ~850 lines (50% reduction)
- ✅ Methods reduced: 26 extraction methods → 1 unified function (96% reduction)
- ✅ All 23 tables extract correctly (data integrity verified)
- ✅ Same output format (backward compatible)
- ✅ All tests passing

**Impact:**
- **Maintainability:** 50% less code to maintain
- **Extensibility:** Adding tables now requires config dict only, no new code
- **Clarity:** Clean separation between extraction logic and table data
- **Foundation:** Ready for v0.10.0+ expansion

**Files Modified:**
- Created: `src/srd_builder/table_extraction/__init__.py`
- Created: `src/srd_builder/table_extraction/patterns.py`
- Created: `src/srd_builder/table_extraction/reference_data.py`
- Created: `src/srd_builder/table_extraction/extractor.py`
- Updated: `src/srd_builder/build.py` (changed imports)
- Archived: `src/srd_builder/extract_tables.py` → `archived/extract_tables_v0.7.0.py`

**Note on condition_effects:**
- Added to TARGET_TABLES as placeholder for v0.10.0 Conditions Dataset
- Currently fails extraction (expected - no config yet)
- Will be implemented in v0.10.0

### Phase 2: Text-Based Table Extraction ✅

**The Breakthrough:** Coordinate-based extraction for tables without grid borders

**Problem:**
- Equipment tables (armor, weapons, exchange rates) have no visual grid lines
- PyMuPDF's table detection: 1/15 tables detected (6.7% success rate)
- Previous attempts relied on heuristics and context tracking (fragile)

**Solution:**
- PyMuPDF's `get_text("words")` returns `(x0, y0, x1, y1, text, ...)` tuples
- **Key insight:** Words at same Y-coordinate = same row, sort by X = column order
- No grid borders needed - spatial layout IS the structure

**Delivered:**

1. **Universal Extraction Engine** ✅
   - `_extract_rows_by_coordinate(pdf_path, pages)` - Core engine
   - Groups words by Y-coordinate (rows) with 2-pixel tolerance
   - Sorts by X-coordinate (columns) for left-to-right order
   - Returns list of word lists for all rows

2. **Table-Specific Parsers** ✅
   - `parse_armor_table()` - 13 armor items (pages 63-64)
   - `parse_weapons_table()` - 37 weapons (pages 65-66)
   - `parse_exchange_rates_table()` - 5 currencies (page 62)
   - Each parser filters rows and maps columns to structured data

3. **Integration** ✅
   - `extractor.py` - Added `_extract_text_parsed()` method
   - `reference_data.py` - Added `TEXT_PARSED_TABLES` config
   - `table_targets.py` - Added 3 equipment table entries
   - Full build integration via existing pipeline

4. **Edge Cases Handled** ✅
   - Armor: Trailing "—" symbols, "Str 13" requirements
   - Weapons: Sling (no weight), Blowgun ("1 piercing"), Net (no damage)
   - Exchange rates: Combined columns ("Copper" + "(cp)")
   - Headers: Fixed double-nesting bug (headers returned as dicts vs strings)

**Quality Metrics:**
- ✅ 100% extraction accuracy for text-embedded tables (vs 7% with auto-detect)
- ✅ 13/13 armor items extracted correctly
- ✅ 37/37 weapons extracted correctly (including edge cases)
- ✅ 5/5 currencies extracted correctly
- ✅ All validation warnings in place (expected row counts)
- ✅ Zero fabrication - all data from PDF

**Code Quality:**
- Created: `src/srd_builder/table_extraction/text_table_parser.py` (345 lines)
- Removed: 82 lines of dead code (unused generic parser)
- Integration: Clean separation via extractor routing
- Tests: Build verification, data accuracy checks

**Architecture:**
```
PDF Pages → _extract_rows_by_coordinate() → All text rows with coordinates
              ↓
         Table-Specific Parsers (filter + structure)
              ↓
         extractor.py _extract_text_parsed() → RawTable
              ↓
         parse_single_table() → Normalized schema
              ↓
         dist/tables.json (26 tables)
```

**Lessons Learned:**
1. Coordinate-based extraction works where visual detection fails
2. Specific parsers more reliable than generic config-driven approach (for now)
3. PDF as authoritative source is non-negotiable
4. Validation warnings catch extraction issues early
5. Edge cases (Sling, Blowgun, Net) require explicit handling

**Future Work (v0.9.1+):**
- Apply pattern to remaining equipment tables (donning/doffing, adventure gear, mounts, food/lodging)
- Refactor to config-driven pattern once proven at scale
- Extract equipment descriptions (currently table-only)

---

## **v0.9.1 — Equipment Tables Expansion** **[DATA]** ✅ **COMPLETE**

**Released:** November 4, 2025
**Status:** SHIPPED - Adventure gear, tools, containers extracted
**Priority:** HIGH - Complete equipment reference tables
**Effort:** Medium
**Consumer Impact:** NEW - 7 equipment tables (30 → 33 tables total)

**Goal:** Apply coordinate-based extraction to remaining equipment tables.

**Delivered:**

1. **Adventure Gear Table** ✅
   - 99 items + 4 category sections (Common Goods, Equipment Packs, Clothing, Magic)
   - Pages 66-68, multi-page extraction
   - Weight parsing with optional units, cost parsing with gp/sp/cp
   - Category metadata preserved in headers array

2. **Donning and Doffing Armor Table** ✅
   - 4 armor categories (Light, Medium, Heavy, Shield)
   - Page 68, single column right side
   - Time-based columns (Don, Doff)

3. **Container Capacity Table** ✅
   - 13 containers with capacity data
   - Pages 69-70, two-page extraction
   - Capacity parsing with units (cubic feet, gallons)

**Quality Metrics:**
- ✅ 33 tables total (was 30)
- ✅ All 3 new tables extract correctly
- ✅ Adventure gear: 99 items + 4 categories ✓
- ✅ Donning/doffing: 4 armor types ✓
- ✅ Container capacity: 13 containers ✓
- ✅ Zero behavioral change for existing 30 tables

**Code Quality:**
- Extended text_table_parser.py with 3 new parser functions
- Multi-page extraction patterns refined
- Category metadata handling established
- All tests passing

---

## **v0.9.2 — Equipment Tables Complete** **[DATA]** ✅ **COMPLETE**

**Released:** November 4, 2025
**Status:** SHIPPED - All equipment/reference tables extracted
**Priority:** HIGH - Complete equipment section
**Effort:** Medium
**Consumer Impact:** NEW - 7 more tables (33 → 37 tables total)

**Goal:** Complete equipment section extraction (pages 62-74).

**Delivered:**

1. **Tools Table** ✅
   - 35 items + 3 category sections (Artisan's Tools, Gaming Sets, Musical Instruments)
   - Page 70, right column

2. **Mounts and Other Animals** ✅
   - 8 animals (camel, donkey, elephant, horse variants, mastiff, pony, warhorse)
   - Pages 71-72, multi-page extraction
   - 4-column layout: Item | Cost | Speed | Capacity

3. **Tack, Harness, and Drawn Vehicles** ✅
   - 14 items including saddle types (exotic, military, pack, riding)
   - Page 72, right column
   - Special logic for saddle subcategories: "Saddle, exotic" pattern

4. **Waterborne Vehicles** ✅
   - 6 vehicles (galley, keelboat, longship, rowboat, sailing ship, warship)
   - Page 72, left column

5. **Trade Goods** ✅
   - 13 commodity items (wheat, flour, chicken, cow, copper, etc.)
   - Page 72, bottom right

6. **Lifestyle Expenses** ✅
   - 7 lifestyle categories (wretched → aristocratic)
   - Pages 72-73, multi-page extraction

7. **Food, Drink, and Lodging** ✅
   - 19 items (ale, bread, cheese, inn stays, meals)
   - Pages 73-74, multi-page extraction

8. **Services** ✅
   - 7 service types (coach hire, messenger, spell casting, etc.)
   - Page 74, right column

**Quality Metrics:**
- ✅ 37 tables total (12 class progression + 25 equipment/reference)
- ✅ All 7 new tables extract correctly
- ✅ Equipment section pages 62-74 complete
- ✅ 111 equipment items across all tables
- ✅ Zero behavioral change for existing 30 tables

**Code Quality:**
- Extended text_table_parser.py with 7 new parser functions
- Multi-page extraction patterns proven at scale
- Saddle subcategory handling (special case)
- All tests passing

**Tagged:** v0.9.2-equipment-tables (known good state before refactor)

---

## **v0.9.3 — Text Parser Refactor** **[INFRASTRUCTURE]** ✅ **COMPLETE**

**Released:** TBD
**Status:** COMPLETE - Phase 1&2 done, Phase 3 superseded by v0.9.8
**Priority:** MEDIUM - Code quality improvement
**Effort:** Medium
**Consumer Impact:** NONE - Zero behavioral change

**Goal:** Reduce duplication in text_table_parser.py through incremental refactoring.

**Progress:**

**Phase 1: Utilities Module** ✅ COMPLETE (commit dd4d091)
- Created `text_parser_utils.py` with 8 utility functions
- Functions: `group_words_by_y()`, `extract_region_rows()`, `find_currency_index()`, etc.
- Refactored `parse_trade_goods_table()` as proof-of-concept
- File baseline: 1386 lines

**Phase 2: Simple Parser Refactoring** ✅ COMPLETE (commit df8ba79)
- Refactored 5 parsers to use utilities:
  - `parse_services_table()`: 62→42 lines (-20)
  - `parse_waterborne_vehicles_table()`: 75→49 lines (-26)
  - `parse_lifestyle_expenses_table()`: 91→49 lines (-42)
  - `parse_food_drink_lodging_table()`: 94→50 lines (-44)
  - `parse_trade_goods_table()`: 58→40 lines (-18, from Phase 1)
- Added `extract_multipage_rows()` utility for spanning tables
- Total reduction: ~150 lines of duplication
- File size: 1386 → 1255 lines (-131 lines, -9.5%)
- All 37 tables validated with correct row counts

**Phase 3: Complex Parser Refactoring** ❌ SUPERSEDED BY v0.9.8
- Original plan: Refactor remaining 8 parsers
- Reality: v0.9.5 built modern pattern-based architecture but left 15 tables on legacy_parser
- Resolution: v0.9.8 will migrate all tables to modern patterns and DELETE text_table_parser.py entirely
- See v0.9.8 for complete migration strategy

**Quality Metrics:**
- ✅ 5/14 parsers refactored (35% complete before superseded)
- ✅ Zero behavioral change (all 37 tables extract identically)
- ✅ File reduced 9.5% (1386 → 1255 lines)
- ✅ All tests passing

**Lessons Learned:**
- Incremental refactoring is useful but incomplete migration created technical debt
- v0.9.5 modern architecture was the right direction, but work wasn't finished
- 15 tables remained on legacy_parser "temporary bridge" - not so temporary
- v0.9.8 will complete the migration properly

---

## **v0.9.4 — Migrate CALCULATED Tables** **[FEATURE]** ✅ COMPLETE

**Released:** 2025-01-05 (commit a0b79ec, tag v0.9.4)
**Status:** COMPLETE
**Priority:** LOW - Data cleanup
**Effort:** Small (2 hours)
**Consumer Impact:** NONE - Transparent migration

**Goal:** Migrate extractable CALCULATED tables to PDF extraction.

**Completed:**
- ✅ Migrated `ability_scores_and_modifiers` from CALCULATED to TEXT_PARSED
  - Extract from PDF page 76 (two-column layout)
  - Left column: scores 1-11 (modifiers −5 to +0)
  - Right column: scores 12-30 (modifiers +1 to +10)
  - Handle Unicode minus sign (U+2212) for negative modifiers
  - 16 total rows (was formula-based, now PDF-extracted)
- ✅ Added to validation script (expected 16 rows)

**Decision on remaining CALCULATED tables:**
- `proficiency_bonus` and `carrying_capacity` remain CALCULATED
- These are **convenience tables** derived from game rules, not extractable from PDF
- Proficiency bonus appears in every class progression table (not standalone)
- Carrying capacity is just the formula "Strength × 15" mentioned in text
- **Future:** Move to rules dataset in v0.12.0 as rule-based reference tables

**Metrics:**
- TEXT_PARSED tables: 15 (was 14)
- CALCULATED tables: 2 (was 3)
- Zero behavioral change for remaining calculated tables

**Key Learning:**
- Two-column table extraction: Read top-to-bottom within each column
- PDF uses Unicode minus (U+2212), not hyphen-minus (-)
- Not all "tables" are extractable - some are rules expressed as tables

---

## **v0.9.5 — Pattern-Based Architecture Refactor** **[INFRASTRUCTURE]** ✅ **COMPLETE**

**Released:** November 5, 2025 (commit 02e1409)
**Status:** COMPLETE - Major architectural improvement
**Priority:** HIGH - Foundation for all future table work
**Effort:** Medium (~8 hours)
**Consumer Impact:** NONE - Zero behavioral change, 37/38 tables extract identically

**Goal:** Eliminate hardcoded extraction logic by building metadata-driven pattern system.

**Problem Statement:**
- Each table had hardcoded parser function with coordinates, headers, transformations embedded in code
- `parse_experience_by_cr_table()` had magic numbers (130, 250, 445, 665) hardcoded
- Adding new tables required writing new parser functions (duplication)
- No separation between "what to extract" (metadata) and "how to extract" (logic)

**Delivered:**

1. **Unified Table Metadata** (`table_metadata.py`) ✅
   - Single source of truth for all 39 table configurations
   - Pattern-type routing: `calculated`, `reference`, `split_column`, `legacy_parser`
   - Source tracking: `srd`, `derived`, `convenience`, `reference`, `custom`
   - Provenance fields: `chapter`, `confirmed` (extraction verified), `source`
   - Example config:
   ```python
   "experience_by_cr": {
       "pattern_type": "split_column",
       "source": "srd",
       "pages": [258],  # Actual PDF page
       "headers": ["Challenge Rating", "XP"],
       "regions": [  # Coordinates in metadata, not code
           {"x_min": 0, "x_max": 130, "y_min": 445, "y_max": 665},
           {"x_min": 130, "x_max": 250, "y_min": 445, "y_max": 665}
       ],
       "transformations": {"XP": {"remove_commas": True, "cast": "int"}},
       "chapter": "Chapter 9: Combat",
       "confirmed": True
   }
   ```

2. **Generic Pattern Engines** (`patterns.py`) ✅
   - `extract_by_config()` - Routes to appropriate engine based on `pattern_type`
   - `_extract_calculated()` - Formula/lookup table generation (proficiency_bonus, carrying_capacity)
   - `_extract_reference()` - Static hardcoded data, supports `use_legacy_data` flag
   - `_extract_split_column()` - Generic side-by-side sub-tables extraction (NEW)
   - `_extract_legacy_parser()` - Bridge to existing text_table_parser.py functions
   - All engines preserve provenance (chapter, confirmed, source)

3. **Proof of Concept: experience_by_cr** ✅
   - Migrated from hardcoded `parse_experience_by_cr_table()` function
   - Now uses generic `split_column` pattern engine
   - All coordinates, headers, transformations in config
   - Extracts 34 rows correctly from page 258
   - Zero hardcoded values in extraction code

4. **RawTable Provenance** ✅
   - Added fields: `chapter`, `confirmed`, `source`
   - Track where data comes from (PDF page, chapter, verification status)
   - Preserved through extraction → parsing → output pipeline

**Architecture Before vs After:**

**Before:**
```python
# reference_data.py - Just function name
TEXT_PARSED_TABLES = {
    "experience_by_cr": {"parser": "parse_experience_by_cr_table", "pages": [258]}
}


# text_table_parser.py - Everything hardcoded
def parse_experience_by_cr_table(pdf_path, pages):
    left_words = [w for w in words if w[0] < 130 and 445 <= w[1] <= 665]  # MAGIC NUMBERS
    headers = ["Challenge Rating", "XP"]  # HARDCODED
    if cr == "0" and "or" in words_list:
        ...  # HARDCODED LOGIC
```

**After:**
```python
# table_metadata.py - Complete configuration
TABLES = {
    "experience_by_cr": {
        "pattern_type": "split_column",  # Pattern drives extraction
        "regions": [...],  # Coordinates in config
        "headers": [...],  # Headers in config
        "transformations": {...},  # Logic in config
        "special_cases": [...],  # Rules in config
    }
}


# patterns.py - Generic engine
def _extract_split_column(config):  # Reads ALL parameters from config
    regions = config["regions"]
    headers = config["headers"]
    # Generic extraction - works for ANY split-column table
```

**Benefits:**
- ✅ **Separation of concerns:** Metadata (what) vs extraction logic (how)
- ✅ **No duplication:** One engine per pattern type, not one function per table
- ✅ **Extensible:** Add new pattern types without touching extraction code
- ✅ **Maintainable:** Change coordinates? Update config, not code
- ✅ **Validated:** Confirmed field tracks extraction verification
- ✅ **Backward compatible:** legacy_parser pattern bridges to existing functions

**Quality Metrics:**
- ✅ 37/38 tables extract successfully (condition_effects expected failure)
- ✅ Zero behavioral change (output identical to v0.9.4)
- ✅ Code organization: 4 focused modules vs monolithic file
- ✅ experience_by_cr proves concept (34 rows extracted via generic engine)

---

## **v0.9.6 — TOC & Page Index** **[DOCUMENTATION]** ✅ **COMPLETE**

**Released:** November 5, 2025 (commit 62d5f0f, tag v0.9.6)
**Status:** COMPLETE - Comprehensive table of contents with accurate page numbers
**Priority:** MEDIUM - Foundation for future table corrections
**Effort:** Small (~3 hours)
**Consumer Impact:** LOW - Improves meta.json page_index accuracy

**Goal:** Create single source of truth for SRD 5.1 PDF content locations with accurate page numbers.

**Problem Statement:**
- Page numbers scattered across codebase and potentially inaccurate
- No comprehensive table of contents for 403-page SRD PDF
- table_targets.py had incorrect pages (TOC references, not actual PDF pages)
- Need foundation for migrating remaining tables to PDF extraction

**Delivered:**

1. **PAGE_INDEX Module** (`src/srd_builder/page_index.py`) ✅
   - 23 sections covering 402/403 pages (page 2 is blank)
   - All page numbers verified from actual PDF extraction
   - Sections in ascending page order for easy navigation
   - Dataset cross-references (which pages feed into which JSON outputs)
   - Structure:
   ```python
   PAGE_INDEX: dict[str, Section] = {
       "legal": {"pages": {"start": 1, "end": 1}, "description": "..."},
       "lineages": {"pages": {"start": 3, "end": 7}, "dataset": "lineages"},
       "classes": {"pages": {"start": 8, "end": 55}, "dataset": "classes"},
       "equipment": {"pages": {"start": 62, "end": 74}, "dataset": "equipment"},
       "spellcasting": {"pages": {"start": 100, "end": 104}},
       "spell_descriptions": {"pages": {"start": 114, "end": 194}, "dataset": "spells"},
       "monsters": {"pages": {"start": 254, "end": 394}, "dataset": "monsters"},
       "appendix_npcs": {"pages": {"start": 395, "end": 403}},
       # ... 23 total sections
   }
   ```

2. **TABLES_APPENDIX** ✅
   - 24 reference tables with verified page numbers
   - Organized by category (Equipment, Character Creation, Combat, etc.)
   - Page numbers pulled from table_metadata.py (actual PDF pages)
   - 17 tables with actual pages (extracted from PDF)
   - 7 calculated/reference tables (page: None)
   - Example:
   ```python
   TABLES_APPENDIX = [
       {"name": "Armor", "page": 63, "category": "Equipment"},
       {"name": "Weapons", "page": 65, "category": "Equipment"},
       {"name": "Adventure Gear", "page": 68, "category": "Equipment"},  # Corrected
       {"name": "Ability Scores and Modifiers", "page": 76, "category": "Character Creation"},
       {"name": "Experience Points by Challenge Rating", "page": 258, "category": "Combat"},
       {"name": "Proficiency Bonus by Level", "page": None, "category": "Reference"},
       # ... 24 total tables
   ]
   ```

3. **Helper Functions** ✅
   - `get_section_at_page(page: int) -> str | None` - Find section containing page
   - `get_all_pages_by_dataset(dataset: str) -> list[int]` - All pages for a dataset
   - `validate_page_coverage() -> dict` - Gap detection (confirms 402/403 pages covered)
   - `get_tables_toc() -> str` - Formatted table of contents display

4. **build.py Integration** ✅
   - Updated `_build_page_index()` to use PAGE_INDEX as source of truth
   - Replaces hardcoded page numbers with authoritative source
   - meta.json now includes comprehensive page_index

5. **Page Corrections** ✅
   - Fixed Adventure Gear page: 68 not 69 (in both PAGE_INDEX and table_metadata.py)
   - All equipment table pages verified from table_metadata.py
   - Updated normalized fixtures to v0.9.5 with schema v1.4.0

**Coverage Analysis:**
- Total PDF pages: 403
- Pages covered: 402/403 (100% of content)
- Missing: Page 2 (blank page, confirmed)
- Gaps: None

**Page Number Accuracy:**
- All page numbers are actual PDF pages (0-indexed + 1)
- NOT table of contents references (which had wrong page numbers)
- Verified from actual PDF extraction (table_metadata.py)

**Benefits:**
- ✅ **Single source of truth:** PAGE_INDEX is authoritative for all page locations
- ✅ **Complete coverage:** 23 sections spanning entire 403-page PDF
- ✅ **Accurate pages:** All numbers verified from actual extraction
- ✅ **Foundation for corrections:** Can now fix table_targets.py and other incorrect pages
- ✅ **Documentation:** Professional TOC for 5e SRD content
- ✅ **Navigation:** Easy to find content locations in PDF
- ✅ All tests passing

**Migration Status:**
- 16 tables → `legacy_parser` pattern (temporary bridge to text_table_parser.py)
- 2 tables → `calculated` pattern (proficiency_bonus, carrying_capacity)
- 5 tables → `reference` pattern (spell_slots, cantrip_damage, travel_pace, creature_size)
- 12 tables → `reference` pattern with `use_legacy_data` (CLASS_PROGRESSIONS)
- 1 table → `split_column` pattern (experience_by_cr - NEW generic engine)

**Files Created:**
- `src/srd_builder/table_extraction/table_metadata.py` (332+ lines)

**Files Modified:**
- `src/srd_builder/table_extraction/patterns.py` - Added pattern engines
- `src/srd_builder/table_extraction/extractor.py` - Use table_metadata
- `src/srd_builder/table_extraction/reference_data.py` - Removed experience_by_cr

**Completed Follow-ups:**
- ✅ v0.9.6 - TOC & Page Index: Built PAGE_INDEX module with 23 sections and accurate page numbers
- ✅ v0.9.7 - Migrate REFERENCE tables: Migrated travel_pace and size_categories to PDF extraction
- ✅ v0.9.8 - Migrate CLASS_PROGRESSIONS: All 12 class tables extracted from PDF
- ✅ Page number accuracy: Fixed via PAGE_INDEX module with verified page ranges

---

## **v0.9.7 — Migrate REFERENCE Tables** **[DATA]** ✅ **COMPLETE**

**Released:** November 5, 2025 (commit ba65df6, tag v0.9.7)
**Status:** COMPLETE
**Priority:** MEDIUM - Data completeness
**Effort:** Medium (~8 hours total)
**Consumer Impact:** BREAKING - Removed 2 non-SRD tables; 2 tables migrated transparently

**Goal:** Investigate and migrate extractable REFERENCE tables from hardcoded data to PDF extraction.

**Delivered:**

1. **Investigation Phase** ✅
   - Created `docs/REFERENCE_TABLES_INVESTIGATION.md` (238 lines)
   - Searched entire SRD 5.1 PDF for 4 REFERENCE tables
   - Found: travel_pace (page 84), size_categories (page 92)
   - Not found: cantrip_damage, spell_slots_by_level (not standalone tables in SRD)

2. **Decommissioned Non-SRD Tables** ✅
   - **cantrip_damage** - Not in SRD as standalone table (convenience table only)
     - Recommendation: Use spell records' scaling field for cantrip damage
   - **spell_slots_by_level** - Not standalone (embedded in class progression tables)
     - Recommendation: Use CLASS_PROGRESSIONS tables instead
   - Impact: BREAKING CHANGE for Blackmoor consumers

3. **Migrated Tables to PDF Extraction** ✅
   - **travel_pace** (page 84, 5 columns, 3 rows)
     - Pattern: text_region with coordinate-based extraction
     - Columns: Pace, Distance per Minute, Distance per Hour, Distance per Day, Effect
     - Handles multi-line entries (units on separate lines)
     - column_boundaries: [370, 405, 437, 470] for precise splitting

   - **size_categories** (page 92, 2 columns, 6 rows)
     - Pattern: text_region with coordinate-based extraction
     - Columns: Size, Space
     - All 6 sizes: Tiny, Small, Medium, Large, Huge, Gargantuan
     - column_split_x: 380 for precise column separation

4. **Modern Architecture Implementation** ✅
   - Added `text_region` pattern type to patterns.py
   - Coordinate-based extraction: get_text("words") + group_words_by_y
   - Configuration-driven: column_boundaries, column_split_x, region coordinates
   - Continuation row merging for multi-line table entries
   - NO legacy parsers - pure pattern-based approach

5. **Data Quality** ✅
   - travel_pace: Perfect extraction with units ("400 feet", "4 miles", "30 miles")
   - travel_pace: Complete effect text including "−5 penalty to passive Wisdom (Perception) scores"
   - size_categories: All 6 rows with correct space values ("2½ by 2½ ft." through "20 by 20 ft. or larger")
   - Both tables marked confirmed: True after validation

**Breaking Changes:**
- **Removed tables:** cantrip_damage, spell_slots_by_level
  - Consumers should use spell.scaling field and CLASS_PROGRESSIONS tables instead
- **Transparent migrations:** travel_pace, size_categories remain in output
  - Same data, just extracted from PDF instead of hardcoded
  - Zero consumer impact (data structure unchanged)

**Technical Achievement:**
- Proved text_region pattern with coordinate-based extraction
- Successfully extracted complex multi-column tables without legacy parsers
- Handled continuation rows (multi-line entries) gracefully
- Pixel-perfect column boundary tuning for accurate data separation

**Files Modified:**
- `src/srd_builder/table_extraction/table_metadata.py` - Updated configs
- `src/srd_builder/table_extraction/patterns.py` - Added text_region pattern
- `src/srd_builder/table_extraction/reference_data.py` - Removed 4 tables with migration notes
- `src/srd_builder/page_index.py` - Updated TABLES_APPENDIX
- `scripts/table_targets.py` - Updated size_categories
- `docs/REFERENCE_TABLES_INVESTIGATION.md` - NEW investigation documentation

**Current State:**
4 REFERENCE tables in `table_metadata.py`:
1. `spell_slots_by_level` (20 rows) - Full caster spell progression
2. `cantrip_damage` (4 rows) - Cantrip damage scaling by level
3. `travel_pace` (3 rows) - Fast/Normal/Slow travel rates
4. `creature_size` (6 rows) - Size categories and space

**Investigation Plan:**

Using PAGE_INDEX as guide for likely locations:

1. **cantrip_damage** - Search in:
   - `spellcasting` section (pages 100-104)
   - `spell_descriptions` section (pages 114-194)
   - Look for "cantrip" or "damage dice" tables
   - Expected: 4-row table with level ranges and dice counts

2. **travel_pace** - Search in:
   - `movement` section (pages 84-85)
   - `environment` section (pages 86-87)
   - Look for "travel pace" or "speed" tables
   - Expected: 3-row table with Fast/Normal/Slow rates

3. **creature_size** - Search in:
   - `combat` section (pages 90-99) - likely in "size" subsection
   - `monsters` section (pages 254-394) - may be in introduction
   - Look for "size categories" or "space" tables
   - Expected: 6-row table from Tiny to Gargantuan

4. **spell_slots_by_level** - Investigate:
   - May be standalone table in `spellcasting` section (pages 100-104)
   - OR embedded in each class table (already extracted via CLASS_PROGRESSIONS)
   - Decision: If only in class tables, keep as reference (derived data)
   - If standalone table exists, extract it

**Success Criteria:**

For each table found in PDF:
- ✅ Locate exact page number and coordinates
- ✅ Determine extraction pattern (legacy_parser, text_region, or split_column)
- ✅ Add configuration to table_metadata.py
- ✅ Update pattern_type from "reference" to extraction pattern
- ✅ Verify extraction matches hardcoded data (validation)
- ✅ Update notes field with "Migrated from reference to PDF extraction"

For tables NOT found as standalone:
- ✅ Confirm table data is embedded in other content (text or other tables)
- ✅ Keep pattern_type as "reference"
- ✅ Update notes to explain why: "Not standalone table - data embedded in [location]"
- ✅ Update source from "reference" to "derived" if appropriate

**Expected Outcomes:**

**Best case:** All 4 tables found and extracted
- 4 REFERENCE → 0 REFERENCE (4 migrated to PDF extraction)
- New extraction patterns for all 4 tables

**Likely case:** 2-3 tables extractable
- cantrip_damage: Likely found (common reference table)
- travel_pace: Likely found (common reference table)
- creature_size: Possibly found (may be in text only)
- spell_slots_by_level: Likely embedded in class tables (keep reference)

**Worst case:** 0-1 tables extractable
- Most are embedded in prose or class tables
- Keep all as reference
- Document investigation in notes

**Files to Modify:**
- `src/srd_builder/table_extraction/table_metadata.py` - Update configurations
- Possibly `src/srd_builder/table_extraction/text_table_parser.py` - Add new parsers if needed
- `docs/ROADMAP.md` - Document findings and results

**Deliverables:**
1. Investigation report for each of 4 tables (found/not found, location, reasoning)
2. Extraction patterns for any extractable tables
3. Updated table_metadata.py with findings (either extracted or documented why not)
4. Validation that extractions match hardcoded data (for migrated tables)
5. Updated documentation in ROADMAP

**Next Steps After v0.9.7:**
- **v0.9.8:** Migrate CLASS_PROGRESSIONS (12 class tables from PDF)
- **v0.9.9:** Convert legacy_parser tables to generic patterns
- **v0.10.0:** Conditions dataset

---

## **v0.9.8 — Migrate CLASS_PROGRESSIONS** **[DATA]** ✅ COMPLETE

**Status:** COMPLETE - All 12 classes extracting from PDF
**Priority:** HIGH - Remove last legacy data dependencies
**Effort:** High (~25 hours actual)
**Consumer Impact:** TRANSPARENT - No API changes, data quality improvements

**Goal:** Extract all 12 class progression tables from PDF, removing `use_legacy_data` flag and CLASS_PROGRESSIONS hardcoded data.

**Completed Classes (12/12):**
1. ✅ **Barbarian** (page 8) - Two-column layout, 5 columns, 20 rows
2. ✅ **Bard** (page 11) - Full spellcaster, 14 columns (Cantrips + Spells Known + spell slots 1st-9th), 20 rows
3. ✅ **Cleric** (page 16) - Full spellcaster, 13 columns (Cantrips + spell slots 1st-9th), 20 rows
4. ✅ **Druid** (page 25) - Full spellcaster, 13 columns, 20 rows
5. ✅ **Fighter** (page 24) - Two-column layout (1st-15th left, 16th-20th right), 3 columns, 20 rows
6. ✅ **Monk** (page 26) - Single-column layout, 6 columns, 20 rows
7. ✅ **Paladin** (page 31) - Half-caster, 8 columns (spell slots 1st-5th), 20 rows
8. ✅ **Ranger** (page 37) - Half-caster, 9 columns (Spells Known + spell slots 1st-5th), 20 rows
9. ✅ **Rogue** (page 39) - Two-column layout (1st-10th left, 11th-20th right), 4 columns, 20 rows
10. ✅ **Sorcerer** (page 43) - Full spellcaster, 15 columns (Sorcery Points + Cantrips + Spells + spell slots), 20 rows
11. ✅ **Warlock** (page 46) - Unique Pact Magic progression, 7 columns, 20 rows
12. ✅ **Wizard** (page 50) - Full spellcaster, 13 columns (Cantrips + spell slots 1st-9th), 20 rows

**Critical Fixes:**
1. **Header Skip Logic:** Fixed substring matching that caused levels "1st"-"9th" to be skipped
   - Spell slot column headers ("1st", "2nd", etc.) vs level markers in Level column
   - Changed from `any(h.lower() in row[0].lower() for h in headers)` to exact match
   - Result: All classes now extract full 20 rows

2. **Bard Configuration:** Was completely missing from table_metadata.py
   - Added full 14-column configuration with spell slots
   - Adjusted Features column boundary (225→240) to capture wrapped text like "of Rest"

3. **Druid Merge Issue:** Had `merge_continuation_rows: False`
   - Enabled merge and adjusted y_min (334→320) to capture early levels
   - Fixed 33-row output (13 empty continuation rows) to proper 20 rows

4. **Cleric Missing 20th Level:** Y-range too narrow
   - Expanded y_max (590→610) to capture final row

5. **Duplicate Wizard Entry:** Table appeared twice with corrupted first instance
   - Removed duplicate/corrupted entry

**Pattern Enhancements:**
- Enhanced `split_column` pattern with column_boundaries for spell slot columns
- Proved coordinate-based column extraction works for 7-15 column tables
- Continuation row merging handles multi-line Features text
- Successfully processed all spellcaster variants (full/half/pact casters)

**Known Limitations:**
1. **Monk row 6:** Soft hyphen (U+00AD) in "Ki-­Empowered" from source PDF
2. **Rogue row 10:** Missing "Improvement" due to page break (page 39→40)

**Files Modified:**
- `src/srd_builder/table_extraction/table_metadata.py` - Added all 12 class configs
- `src/srd_builder/table_extraction/patterns.py` - Fixed header skip logic, enhanced split_column
- `scripts/table_targets.py` - Removed carrying_capacity
- `src/srd_builder/table_extraction/reference_data.py` - Ready for CLASS_PROGRESSIONS removal

**Next Steps:**
1. ✅ All 12 classes extracting correctly
2. 🔄 User spot-check for data quality
3. 📋 Compare to hardcoded CLASS_PROGRESSIONS
4. 🗑️ Remove CLASS_PROGRESSIONS from reference_data.py
5. 📦 Bump version to v0.9.8 and tag release

---


## **v0.9.9 — Equipment Assembly & Table Migration** **[INFRASTRUCTURE + DATA]** 🔄 **IN PROGRESS**

**Status:** IN PROGRESS - Part 1 (Table Migration) ✅ COMPLETE; Part 2 (Equipment Assembly) 📋 PLANNED
**Priority:** HIGH - Complete equipment coverage
**Effort:** Medium-Large (Part 1: 3 sessions ✅ complete; Part 2: 2-3 sessions estimated)
**Consumer Impact:** POSITIVE - Data quality improvements + comprehensive equipment dataset

**Part 1: Table Migration (Technical Debt Resolution)** ✅ **COMPLETE**
**Goal:** ✅ ACHIEVED - All 30 tables migrated to pattern-based extraction, legacy code archived, comprehensive tests added.

**Problem Statement:**

During v0.9.5, we built modern pattern-based architecture (split_column, text_region) but only migrated 1 table (experience_by_cr). The remaining 15 equipment tables were left on legacy_parser as a "temporary bridge" to text_table_parser.py. v0.9.8 completed CLASS_PROGRESSIONS migration (12 tables), bringing us to 23/30 (76.7%). Now completing the final 7 tables.

**Final Results:**
- ✅ 30/30 tables (100%) using modern patterns
- ✅ 0/30 tables using legacy_parser
- ✅ text_table_parser.py archived (1313 lines moved to archive/v0.9.9_legacy_parsers/)
- ✅ legacy_parser pattern removed from patterns.py
- ✅ Comprehensive test coverage added (8 tests in test_migrated_tables.py)
- ✅ test_no_legacy_parser_tables() enforces zero regression

**Data Quality Improvements Discovered:**
- **food_drink_lodging:** Legacy parser had 20 rows (missing "Meat, chunk" item) → Modern extraction captures all 21 rows
- **Category detection accuracy:** Modern pattern correctly identifies categories by indentation and empty cost columns
- **Multi-region extraction:** Proper handling of tables spanning multiple page regions (e.g., food_drink_lodging across pages 73-74)

**Session Progress:**

**Session 1 (November 7, 2025 - Evening):**
- ✅ waterborne_vehicles (6 rows) - commit d7e7c08
- ✅ trade_goods (13 rows) - commit 5c4a468
- ✅ Multi-page split_column pattern enhancement - commit 9c104eb
- ✅ container_capacity (13 rows, multi-page) - commit 9c104eb
- ✅ lifestyle_expenses (7 rows, multi-page, +data quality) - commit 147c115
- ✅ mounts_and_other_animals (8 rows, multi-page) - commit 48d18ce
- **Progress:** 17/30 → 23/30 (76.7%) = +20%

**Session 2 (November 8, 2025 - Morning):**
- ✅ Category pattern extension added to split_column - commit e973759
- ✅ tools (38 rows, 3 categories) - commit bf6414c [FIRST CATEGORY TABLE SUCCESS]
- ✅ services (9 rows, 2 categories) - commit f7b4546
- ✅ food_drink_lodging (21 rows, 4 categories, multi-region) - commit d639215 [+DATA QUALITY: found missing "Meat, chunk" row]
- ✅ tack_harness_vehicles (14 rows) - commit 6cf3ae0
- ✅ armor (17 rows, 4 categories, multi-region pages 63-64) - commit 5c52386 [+DATA QUALITY]
- ✅ weapons (41 rows, 4 categories, multi-region pages 65-66) - commit b794665 [+DATA QUALITY]
- ✅ adventure_gear (56→103 rows, 4 categories, TWO-COLUMN layout) - commits 598c495, 9448c3b [FIXED: two-column extraction]
- **Progress:** 23/30 → 30/30 (100%) = +23.3%

**Session 3 (November 8, 2025 - Afternoon):**
- ✅ Archived text_table_parser.py (1313 lines) to archive/v0.9.9_legacy_parsers/
- ✅ Removed legacy_parser pattern from patterns.py and extractor.py
- ✅ Created test_migrated_tables.py with 8 comprehensive tests
- ✅ Updated test_no_legacy_code.py (removed @skip decorator)
- ✅ All 10 tests passing - commit c20ed50
- **Result:** 100% migration complete, legacy code archived, comprehensive test coverage

**Completed Migrations (26 tables):**
- ✅ 12 CLASS_PROGRESSIONS (v0.9.8)
- ✅ 2 REFERENCE tables: travel_pace, size_categories (v0.9.7)
- ✅ 1 CALCULATED table: ability_scores_and_modifiers (v0.9.4)
- ✅ 1 split_column: experience_by_cr (v0.9.5)
- ✅ 5 simple equipment tables: waterborne_vehicles, trade_goods, container_capacity, lifestyle_expenses, mounts_and_other_animals (v0.9.9 session 1)
- ✅ 3 category equipment tables: tools, services, food_drink_lodging (v0.9.9 session 2)
- ✅ 2 other: donning_doffing_armor, exchange_rates (earlier)

**Implementation Plan:**

1. **Extend split_column Pattern for Categories** ✅ IN PROGRESS
   - Added `detect_categories` config flag to split_column pattern
   - Added `_build_category_metadata()` helper function
   - Categories detected when all numeric columns are "—" (em-dash)
   - Metadata structure: `{"categories": {"Category Name": {"row_index": N, "items": [...]}}}`
   - Ready to test with tools table (18 rows, 3 categories)

2. **Migrate Category Tables** (7 tables remaining)
   - Test category detection with tools table first
   - Then migrate remaining 6 tables with category support
   - Each table gets modern config + detect_categories: True
   - Delete corresponding parse_*_table() functions from text_table_parser.py

3. **Delete Legacy Code**
   - Delete text_table_parser.py entirely (1313 lines)
   - Remove legacy_parser pattern type from patterns.py
   - Update imports in extractor.py
   - Remove @skip decorator from test_no_legacy_parser_tables()

4. **Validate Zero Behavioral Change**
   - Run full build
   - Validate all 30 tables extract with same row counts
   - Run test suite
   - Category metadata preserved in output

**Success Criteria:**
- ✅ Category metadata pattern implemented (detect_categories flag + _build_category_metadata)
- ✅ Category detection tested and validated (tools, services, food_drink_lodging)
- ✅ Multi-region extraction working (food_drink_lodging across pages 73-74)
- ✅ Data quality improvements documented (found missing rows)
- ⏳ All 4 remaining tables migrated (26/30 → 30/30)
- ⏳ Zero tables using legacy_parser
- ⏳ text_table_parser.py deleted (1313 lines)
- ⏳ legacy_parser pattern removed from patterns.py
- ⏳ test_no_legacy_parser_tables() passes (without @skip)
- ⏳ Category metadata preserved in all outputs

**Benefits:**
- Clean architecture: 100% modern pattern-based extraction
- Eliminates 1313 lines of legacy code
- Category/subcategory metadata preserved (armor types, weapon proficiencies, etc.)
- Consistent extraction patterns across all tables
- Hard fence prevents regression
- Equipment dataset will have proper category metadata

**Progress Summary:**
- **Session 1 (Nov 7 evening):** Migrated 5 simple tables + added multi-page support (17/30 → 23/30 = +20%)
- **Session 2 (Nov 8 morning):** Migrated 3 category tables + discovered data quality improvements (23/30 → 26/30 = +10%)
- **Total Progress:** 17/30 (56.7%) → 26/30 (86.7%) = +30% completion across two sessions
- **Data Quality Wins:**
  - Found missing "Meat, chunk" row in food_drink_lodging (legacy had 20, modern extracts 21)
  - Category detection working perfectly (proper indentation-based classification)
  - Multi-region extraction proven (spans pages 73-74 correctly)

**Achievements:**
- ✅ 30/30 tables (100%) migrated to modern patterns
- ✅ text_table_parser.py archived (1313 lines)
- ✅ legacy_parser pattern removed
- ✅ Comprehensive test coverage (8 tests)
- ✅ Data quality improvements discovered and documented
- ✅ 100% modern pattern-based architecture achieved! 🎉

---

**Part 2: Equipment Assembly (from Parsed Tables)** ✅ **COMPLETE**

**Status:** COMPLETE - All blocking bugs fixed
**Goal:** ✅ ACHIEVED - Replace PyMuPDF equipment extraction with table-based assembly

**Implementation Completed:**
- ✅ Created `assemble_equipment.py` (930 lines) with 10 equipment table handlers
- ✅ Integrated into `build.py` with fallback to old PyMuPDF extraction
- ✅ Assembled 243 equipment items (129% increase over PyMuPDF's 106 items)
- ✅ Category header detection for armor (light/medium/heavy) and weapons (simple/martial + melee/ranged)
- ✅ Fixed column mapping bug (AC before name detection to avoid substring matches)
- ✅ Fixed page format handling (list vs int)

**Critical Bug Fixes (Session November 8, 2025 - Afternoon):**
1. ✅ **Armor Table - Missing Strength Column**
   - Problem: Table configured with 5 columns, missing Strength column
   - Impact: 13 armor items had no strength requirements
   - Fix: Added "Strength" column to table_metadata.py with boundary at offset 238
   - Result: Heavy armor now shows strength requirements (Chain mail: Str 13, Splint/Plate: Str 15)

2. ✅ **Armor Table - Missing Weight Data**
   - Problem: Weight column was outside extraction region (x_max was 300, should be 560)
   - Impact: All armor showed em-dash "—" instead of actual weights
   - Fix: Extended x_max to 560 and added Weight boundary at offset 348
   - Result: All armor has accurate weight data (Chain shirt: 20 lb, Plate: 65 lb)

3. ✅ **Weapons Table - Missing Properties Column**
   - Problem: Table configured with 4 columns, missing entire Properties column
   - Impact: All 37 weapons had no properties (finesse, versatile, range, thrown, etc.)
   - Fix: Added "Properties" column to table_metadata.py with boundary at offset 243
   - Result: 33/37 weapons now have complete properties data

4. ✅ **Column Boundary Calculation Error**
   - Problem: Column boundaries were absolute x-positions instead of offsets from x_min
   - Impact: Table extraction was splitting text incorrectly across columns
   - Fix: Recalculated all boundaries as offsets from x_min=52
   - Result: Columns now split correctly at actual text positions

5. ✅ **Armor Name/Cost Boundary**
   - Problem: Boundary caused 4-digit costs ("1,500 gp") to bleed into name column
   - Impact: "Plate" armor showing as "Plate 1,500"
   - Fix: Adjusted boundary to offset 82 (before x=136 where "1,500" starts)
   - Result: All armor names and costs correctly separated

6. ✅ **Assembly Code Not Reading Strength Column**
   - Problem: Code had workaround to check stealth column for strength reqs (from before Strength column existed)
   - Impact: Even with correct table data, strength requirements weren't being parsed
   - Fix: Added strength_idx to column map and updated parsing logic
   - Result: Heavy armor strength requirements correctly parsed

**Validation Results:**
- ✅ 243 equipment items assembled
- ✅ 13/13 armor with weight data (no more em-dash placeholders)
- ✅ 3/3 heavy armor with strength requirements
- ✅ 33/37 weapons with properties
- ✅ All tests passing

**Sample Output (Chain Mail):**
```json
{
  "name": "Chain mail",
  "armor_class": {"base": 16, "dex_bonus": false},
  "strength_req": 13,
  "weight_lb": 55.0,
  "stealth_disadvantage": true
}
```

**Sample Output (Longsword):**
```json
{
  "name": "Longsword",
  "damage": {"dice": "1d8", "type": "slashing"},
  "properties": ["versatile"],
  "versatile_damage": {"dice": "1d10"},
  "weight_lb": 3.0
}
```

**Files Modified:**
- `src/srd_builder/assemble_equipment.py` - Added strength_idx parsing
- `src/srd_builder/table_extraction/table_metadata.py` - Fixed armor (6 cols) and weapons (5 cols) column definitions
- `docs/EQUIPMENT_TABLE_BUGS.md` - Marked as RESOLVED with complete fix summary

**Commits:**
- 1682d6c - fix: correct armor and weapons table column boundaries
- 54e6a9b - docs: mark equipment table bugs as resolved

---

**Part 3: Equipment Descriptions & Enhancements** ✅ **COMPLETE**

**Status:** COMPLETE - All equipment prose content captured
**Session:** November 9, 2025
**Goal:** ✅ ACHIEVED - Add item descriptions and complete equipment dataset

**Implementation Completed:**
- ✅ Added armor descriptions (12 items, page 63) - Light, medium, heavy armor with prose explanations
- ✅ Added adventure gear descriptions (41 items, pages 66-68) - Special rules for acid, caltrops, healing kits, etc.
- ✅ Added tools descriptions (9 items, pages 70-71) - Artisan's tools, disguise kit, thieves' tools, etc.
- ✅ Added equipment packs (7 packs, page 70) - Burglar's, Diplomat's, Dungeoneer's, etc. with structured contents
- ✅ Added lifestyle descriptions (6 items, page 73) - Squalid through Aristocratic with full prose
- ✅ Created extended equipment (8 items) - String, Alms box, Vestments, etc. for pack referential integrity
- ✅ Added economic rules to metadata - Selling treasure, resale multipliers (page 62)
- ✅ Updated schema to v1.4.0 - Added `description` and `pack_contents` fields

**New Modules Created:**
- `src/srd_builder/equipment_packs.py` - 7 equipment packs with calculate_pack_weight() and validate_pack_contents()
- `src/srd_builder/equipment_descriptions.py` - 50+ descriptions (armor, gear, tools, lifestyles)
- `src/srd_builder/equipment_extended.py` - 8 enhanced items for complete pack contents

**Final Equipment Dataset:**
- ✅ 258 total items (243 base + 8 extended + 7 packs)
- ✅ 83 items with descriptions (32% coverage of descriptive items)
  - 12 armor descriptions
  - 41 adventure gear descriptions
  - 9 tools descriptions
  - 7 equipment pack descriptions
  - 6 lifestyle descriptions
  - 8 extended item descriptions
- ✅ All equipment packs validated (100% content resolution)
- ✅ Economic rules in metadata (selling treasure, resale multipliers)
- ✅ Schema v1.4.0 with backward compatibility

**Sample Output (Equipment Pack):**
```json
{
  "id": "equipment_pack:explorers-pack",
  "name": "Explorer's Pack",
  "category": "gear",
  "sub_category": "equipment_pack",
  "cost_gp": 10,
  "weight_lb": 54,
  "description": "Includes a backpack, a bedroll, a mess kit, a tinderbox...",
  "pack_contents": [
    {"item_id": "item:backpack", "item_name": "Backpack", "quantity": 1},
    {"item_id": "item:bedroll", "item_name": "Bedroll", "quantity": 1}
  ]
}
```

**Sample Output (Lifestyle with Description):**
```json
{
  "id": "item:modest",
  "name": "Modest",
  "category": "consumable",
  "cost": {"amount": 5, "currency": "sp"},
  "description": "A modest lifestyle keeps you out of the slums and ensures that you can maintain your equipment. You live in an older part of town, renting a room in a boarding house, inn, or temple..."
}
```

**Files Modified:**
- `src/srd_builder/equipment_packs.py` - Created
- `src/srd_builder/equipment_descriptions.py` - Created
- `src/srd_builder/equipment_extended.py` - Created
- `src/srd_builder/assemble_equipment.py` - Integrated all enhancement modules
- `src/srd_builder/build.py` - Added equipment_economics metadata
- `schemas/equipment.schema.json` - Updated to v1.4.0 with new fields

**Commits:**
- (To be committed)

---

**Part 2: Equipment Dataset Assembly** 📋 ~~PLANNED~~ **SUPERSEDED BY PART 3**

**Status:** SUPERSEDED - Part 3 completed all planned work plus enhancements

**Prerequisites:**
- ✅ Part 1 complete (all tables using modern patterns)
- ✅ text_table_parser.py archived
- ✅ Zero legacy code remaining

**Scope:**

**Phase 1: Table-Based Assembly**
- Replace extract_equipment.py (PyMuPDF direct extraction) with table assembly
- Integrate 10 equipment tables (147+ items):
  - armor (13 items) - AC, weight, stealth, strength req
  - weapons (37 items) - Damage, properties, range, versatile
  - adventure_gear (104 items) - Cost, weight, categories
  - tools (38 items) - Artisan's, gaming, musical
  - container_capacity (13 items) - Capacity data
  - mounts_and_other_animals (8 items) - Speed, carrying capacity
  - food_drink_lodging (19 items) - Inn stays, meals, ale
  - services (7 items) - Coach hire, messengers
  - tack_harness_vehicles (14 items) - Saddles, carts
  - waterborne_vehicles (6 items) - Ships, boats
- Map table columns to equipment schema fields
- Handle categories and subcategories
- Parse complex fields (AC, damage, properties, range)
- Current: 106 items from PyMuPDF → Target: 150+ items from tables

**Phase 2: Text Description Enhancement**
- Extract equipment descriptions from prose (pages 62-74)
- Match descriptions to items by name/aliases
- Add "description" field to equipment schema (v1.6.0)
- Handle multi-item descriptions and edge cases
- Examples:
  - Armor: "Made from tough but flexible leather, studded leather is reinforced..."
  - Weapons: "A martial melee weapon consisting of..."
  - Gear: "This backpack can hold up to 1 cubic foot or 30 pounds of gear..."

**Implementation:**
1. Create `equipment_tables_assembly.py` module
2. Map modernized table data to equipment schema
3. Build comprehensive equipment.json (150+ items)
4. Create `equipment_text_parser.py` for descriptions
5. Update schema to v1.6.0 (description field)
6. Merge descriptions into equipment.json
7. Validate against current 106-item output
8. Update tests and documentation

**Success Criteria:**
- ✅ 150+ equipment items from modernized tables
- ✅ Text descriptions added from prose
- ✅ Schema v1.6.0 with description field
- ✅ Zero data loss vs current equipment.json
- ✅ All tests passing
- ✅ Single source of truth: PDF → modernized tables → equipment

**Deferred to v0.10.0+:**
- Magic items (200+ items, pages 210-267)
- Item properties/tags system
- Cross-references to spells/monsters

**Timeline:** 2-3 sessions (6-8 hours)

---

## **v0.10.0 — Conditions Dataset** ✅ **COMPLETE**

**Status:** ✅ COMPLETE
**Priority:** HIGH - Frequently referenced
**Effort:** Medium - 15 conditions extracted
**Consumer Impact:** NEW - Status conditions dataset

**Goal:** Extract all status conditions from SRD 5.1 Appendix PH-A (pages 358-359).

**What Was Delivered:**
- ✅ 15 conditions with full mechanical effects
- ✅ Exhaustion with 6 severity levels
- ✅ Special rules for conditions (exhaustion recovery, condition interactions)
- ✅ Prose extraction framework for future datasets
- ✅ Complete PDF → parse → build pipeline

**Implementation Completed:**
- `src/srd_builder/extract_conditions.py` - PDF extraction using ProseExtractor
- `src/srd_builder/parse_conditions.py` - Pure parsing (bullet points, tables, special rules)
- `src/srd_builder/prose_extraction.py` - NEW: Reusable framework for prose sections
- `schemas/condition.schema.json` - Schema v1.0.0
- `docs/PROSE_EXTRACTION_FRAMEWORK.md` - Documentation for accelerating future extractions
- Integrated into build.py pipeline with indexing

**Conditions Extracted (15 total):**
- Blinded, Charmed, Deafened, Frightened, Grappled
- Incapacitated, Invisible, Paralyzed, Petrified, Poisoned
- Prone, Restrained, Stunned, Unconscious
- Exhaustion (special: 6 levels + recovery rules)

**Sample Output:**
```json
{
  "id": "condition:exhaustion",
  "name": "Exhaustion",
  "simple_name": "exhaustion",
  "summary": "Exhaustion is measured in six levels",
  "effects": ["Some special abilities and environmental hazards..."],
  "levels": [
    {"level": 1, "effect": "Disadvantage on ability checks"},
    {"level": 2, "effect": "Speed halved"},
    {"level": 6, "effect": "Death"}
  ],
  "special_rules": [
    "If an already exhausted creature suffers another effect...",
    "Finishing a long rest reduces exhaustion level by 1..."
  ],
  "page": 358,
  "source": "SRD 5.1"
}
```

**Files Modified:**
- `src/srd_builder/extract_conditions.py` - Created (refactored to use framework)
- `src/srd_builder/parse_conditions.py` - Created
- `src/srd_builder/build_conditions.py` - Created
- `src/srd_builder/prose_extraction.py` - Created (reusable framework)
- `src/srd_builder/build.py` - Integrated conditions
- `src/srd_builder/indexer.py` - Added condition indexing
- `schemas/condition.schema.json` - Created v1.0.0
- `docs/PROSE_EXTRACTION_FRAMEWORK.md` - Created

**Innovation: Prose Extraction Framework**
Created reusable components for future prose sections (diseases, madness, poisons):
- `ProseExtractor` class - Handles boundary detection and section splitting
- `clean_pdf_text()` - Centralized PDF encoding fixes
- `extract_bullet_points()` - Supports •, numbered, dashed lists
- `extract_level_effect_table()` - Parse level/effect tables
- `split_by_known_headers()` - Section boundary detection
- Reduces future extraction time from 2-4 hours to 15-30 minutes

**Validation:**
- ✅ All 15 conditions pass schema validation
- ✅ Indexed with by_name and by_has_levels
- ✅ 943 total entities (including conditions)
- ✅ Build integration tested end-to-end

**Schema:** 1.0.0 (new dataset)

**Known Limitations:**

**Poison Descriptions - PDF Corruption (pages 204-205)**

**Issue:** SRD PDF pages 204-205 have corrupted text extraction. The poison description paragraphs cannot be extracted programmatically - text extraction returns garbled characters.

**Current Solution:** Manual descriptions maintained in `src/srd_builder/data/poison_descriptions_manual.py`
- All 14 poisons have complete descriptions (manually typed)
- Includes save DC, damage formulas, and effect text
- Fallback logic prioritizes manual descriptions over corrupted extracted text

**Impact:**
- ✅ All 14 poisons in poisons.json have complete, accurate descriptions
- ✅ Manual transcription ensures data quality
- ⚠️ Automated extraction blocked by PDF source issue

**Future Work:**
- Monitor for better PDF source from Wizards of the Coast
- Consider OCR if new PDF not available
- Automated extraction will be preferred if PDF text is fixed

**Related Files:**
- `src/srd_builder/data/poison_descriptions_manual.py` - Manual description data
- `src/srd_builder/parse_poisons_table.py` - Falls back to manual descriptions
- `src/srd_builder/extraction/extraction_metadata.py` - Notes about corrupted pages

**Why Separate Tables?**
- Equipment items in equipment.json: Detailed integration data
- Equipment tables in tables.json: Quick reference for comparison
- Both needed for different use cases

**Impact on Future Work:**
- Better table extraction = easier conditions extraction (v0.10.0)
- Improved header detection = better feature parsing (v0.11.0)
- Infrastructure investment pays dividends immediately

**Implementation:**
- `src/srd_builder/extract_tables.py` - Expand table detection and parsing
- Handle multi-page tables
- Preserve table formatting (headers, structure)
- Improve column alignment algorithms

**Testing:**
- Verify armor table has all 6 types
- Verify weapons table has all 18 weapons
- Verify class progression tables match classes.json data
- Test multi-page table handling

**Schema:** 1.4.0 (minor - table structure improvements)

---

## **v0.10.0 — Conditions Dataset** (Quick Win) **[DATA]**

**Status:** PLANNED - New dataset
**Priority:** MEDIUM
**Effort:** Low (small dataset, benefits from v0.9.0 table improvements)
**Consumer Impact:** NEW - ~15-20 status conditions

**Priority:** MEDIUM
**Effort:** Medium (derived from classes/lineages)
**Consumer Impact:** NEW - Standalone searchable features

**Goal:** Extract class features and racial traits as standalone, searchable entities.

**Why Features?**
- Enables feature search without parsing class tables ("find all features that grant advantage")
- Clean API for character builders
- Reference for multiclassing feature interactions
- Originally scoped in Week 5 of initial plan
- Benefits from v0.9.0 table extraction improvements (class progression tables)

**Scope:**
- Class features (Action Surge, Spellcasting, Rage, etc.)
- Racial traits (Darkvision, Stonecunning, Lucky, etc.)
- Feature progressions (scales with level)
- Cross-references to parent class/lineage

**Schema:**
```json
{
  "id": "feature:action_surge",
  "simple_name": "action_surge",
  "name": "Action Surge",
  "summary": "Take an additional action on your turn",
  "source": "class:fighter",
  "level_acquired": 2,
  "text": "...",
  "mechanics": {
    "recharge": "short_rest"
  }
}
```

---

## **v0.11.0 — Features Dataset** **[DATA]**

**Status:** IN PROGRESS - Next target
**Priority:** HIGH - Needed for Blackmoor
**Effort:** Medium (derived from classes/lineages)
**Consumer Impact:** NEW - Standalone searchable features

**Goal:** Extract class features and racial traits as standalone, searchable entities.

**Why Features?**
- Enables feature search without parsing class tables ("find all features that grant advantage")
- Clean API for character builders
- Reference for multiclassing feature interactions
- Originally scoped in Week 5 of initial plan
- Benefits from v0.9.0 table extraction improvements (class progression tables)

**Scope:**
- Class features (Action Surge, Spellcasting, Rage, etc.)
- Racial traits (Darkvision, Stonecunning, Lucky, etc.)
- Feature progressions (scales with level)
- Cross-references to parent class/lineage

**Schema:**
```json
{
  "id": "feature:action_surge",
  "simple_name": "action_surge",
  "name": "Action Surge",
  "summary": "Take an additional action on your turn",
  "source": "class:fighter",
  "level_acquired": 2,
  "text": "...",
  "mechanics": {
    "recharge": "short_rest"
  }
}
```

---

## ✅ **v0.14.0 — Architecture Refinement** **[QUALITY]**

**Status:** COMPLETE
**Priority:** HIGH - Code health and maintainability
**Effort:** Low-Medium (focused refactoring)
**Consumer Impact:** None (internal improvements only)

**Goal:** Consolidate duplicate patterns and improve code maintainability following external code analysis recommendations.

**Accomplished:**
- **Generic Validator Helper:** Created `validate_dataset()` function, eliminating 47 lines of duplication across 3 validators
- **Parametrized Entity Index Builder:** Consolidated 7 entity index builders to use `_build_simple_entity_index()`, reducing ~50 lines
- **Text Cleaning Utilities:** Moved `clean_pdf_text()` to `postprocess/text.py` as canonical implementation, imported by `prose_extraction.py` (-27 lines)
- **Net Code Reduction:** 71 lines removed (-46% in affected modules)
- **Pattern Consolidation:** 12 duplicate functions → 3 generic helpers
- **Zero Breaking Changes:** All public APIs preserved via thin wrapper functions

**External Analysis Status:**
- ✅ **100% of recommendations implemented** (9 total opportunities)
- ✅ Phase 1: Critical issues (PR #10, #11)
- ✅ Phase 2: High-priority improvements (PR #10, #11)
- ✅ Phase 3: Medium-priority enhancements (PR #10, #11)
- ✅ Phase 4: Low-priority cleanup (commit 3abd70b)

**Quality Metrics:**
- 161 tests passing (100%)
- Ruff + Black clean
- Type hints maintained throughout
- Backward compatibility preserved

---

## **v0.12.0 — Appendix MM-B: NPCs** **[DATA]**

**Status:** PLANNED - Next after Features
**Priority:** HIGH - Essential game content
**Effort:** Low (reuses monster extraction)
**Consumer Impact:** NEW - ~20-30 NPC stat blocks

**Goal:** Extract NPC stat blocks from Appendix MM-B (pages 395-403).

**Why NPCs?**
- Essential for running games (guards, mages, nobles, bandits)
- DMs use these constantly, not just boss monsters
- Complete the creature roster for gameplay

**Implementation:**
- Same extraction as monsters (reuse existing pipeline)
- Same schema as monsters.json (stat blocks)
- Add to monsters.json with category: "npc" or similar
- Pages 395-403 in SRD 5.1

**Estimated NPCs:**
- Guards, soldiers, scouts
- Mages, priests, acolytes
- Nobles, commoners, bandits
- ~20-30 stat blocks total

**Success Criteria:**
- All NPCs from Appendix MM-B extracted
- Added to monsters.json dataset
- Indexed by name and type
- Ready for DM use

---

## **v0.13.0 — Appendix MM-A: Miscellaneous Creatures** **[DATA]**

**Status:** PLANNED
**Priority:** HIGH - Complete creature content
**Effort:** Low-Medium (reuses monster extraction)
**Consumer Impact:** NEW - Additional creature stat blocks

**Goal:** Extract any remaining creatures from Appendix MM-A.

**Why Misc Creatures?**
- Complete the creature roster
- Ensures no monsters are missing from SRD 5.1
- Final creature extraction before magic items

**Implementation:**
- Same extraction as monsters (reuse existing pipeline)
- Same schema as monsters.json (stat blocks)
- Add to monsters.json dataset
- Identify page range for Appendix MM-A

**Success Criteria:**
- All creatures from Appendix MM-A extracted
- Added to monsters.json dataset
- Complete creature coverage from SRD 5.1
- No missing monster stat blocks

---

## **v0.14.0 — Magic Items** **[DATA]**

**Status:** PLANNED
**Priority:** HIGH - Critical gameplay content
**Effort:** Medium (new extraction pattern)
**Consumer Impact:** NEW - Magic item dataset

**Goal:** Extract magic items from SRD 5.1.

**Why Magic Items?**
- Essential for D&D gameplay (loot, rewards, character progression)
- Completes equipment dataset (mundane + magic)
- Frequently referenced during play

**Challenges:**
- Items span multiple pages
- Varying formats (weapons, armor, wondrous items, potions, scrolls)
- Some items have tables (charges, effects)
- Need to link magic items to base equipment

**Scope:**
- Magic weapons (+1 sword, flame tongue, etc.)
- Magic armor (+1 plate, armor of invulnerability)
- Wondrous items (bag of holding, cloak of elvenkind)
- Potions and scrolls
- Artifacts (if in SRD)

**Schema Considerations:**
- Separate magic_items.json or extend equipment.json?
- Reference base equipment (item:longsword)
- Rarity (common, uncommon, rare, very rare, legendary)
- Attunement requirements
- Charges and uses

---

## **v0.15.0 — Rules Dataset** **[DATA]**

**Status:** PLANNED
**Priority:** MEDIUM - Nice to have
**Effort:** High (complex text parsing)
**Consumer Impact:** NEW - Core mechanics and variant rules

**Goal:** Extract core mechanics, variant rules, and optional rules from SRD 5.1.

**Why Rules?**
- Combat rules (attack, damage, cover)
- Spellcasting rules (concentration, components)
- Variant rules (feats, multiclassing)
- Complete rule reference for consumers

**Challenges:**
- Most complex text parsing (not tables or stat blocks)
- Least structured data in SRD
- Requires careful rule text segmentation
- May not be needed for v1.0.0 (consumers can reference PDF)

**Scope:**
- Core mechanics (ability checks, saving throws, combat)
- Spellcasting rules
- Movement and exploration
- Variant rules (feats, multiclassing prerequisites)
- CALCULATED tables moved here (proficiency_bonus, carrying_capacity)

---

## **v0.16.0 — Quality & Polish** **[QUALITY]**

**Status:** PLANNED
**Priority:** HIGH - Required before v1.0.0
**Effort:** Medium
**Consumer Impact:** IMPROVED - Better data quality across all datasets

**Goal:** Final quality pass before v1.0.0 - address remaining data quality issues and technical debt.

**Why Before v1.0.0?**
- Clean up known technical debt
- Improve data quality metrics
- Polish rough edges identified during development
- Ensure production-ready state for all datasets

**Scope:**

### Equipment Polish
1. **Properties Normalization** (MEDIUM)
   - Clean embedded data: `"versatile (1d10)"` → `"versatile"`
   - Data already in structured fields (versatile_damage, range)
   - Impact: Cleaner rule automation

2. **Container Capacity** (HIGH - Technical Debt)
   - Currently: 8/13 containers from PDF + 5/13 hardcoded
   - Root cause: Multi-column table extraction issues
   - Fix: Improve multi-column table handling, remove hardcoded values
   - See: PARKING_LOT.md for details

3. **Weapon Subcategory Normalization** (LOW)
   - "Martial Melee" → "martial_melee" (consistent with simple_name style)
   - Update DATA_DICTIONARY.md with normalized values

### Monster Polish
1. **Action Parsing Coverage** (MEDIUM)
   - Current: 472/884 actions (53.4%) with structured fields
   - Remaining: 412 non-attack actions (Multiattack, utility, buffs)
   - Opportunity: Parse ability checks, condition infliction patterns
   - Note: Many already have saving_throw field for debuffs

2. **Legendary Action Cost** (LOW)
   - Extract "(Costs 2 Actions)" from action names
   - Add action_cost field (default 1)
   - Clean names: "Paralyzing Touch (Costs 2 Actions)" → "Paralyzing Touch"

### Cross-Dataset Validation
1. **ID Resolution** (MEDIUM)
   - Validate references across datasets (class features → spells, monster spellcasting → spells)
   - Flag broken references
   - Build dependency graph

2. **Data Quality Metrics** (LOW)
   - Document coverage percentages for all effect fields
   - Create quality dashboard/report
   - Track improvements over time

**Out of Scope:**
- Spellcasting trait structure (requires Features dataset v0.10.0)
- Equipment references in monster actions (requires fuzzy matching)
- Subrace trait inheritance (current duplication approach is pragmatic)
- Feature references and multiclassing (depends on Features/Rules datasets)

**Success Criteria:**
- [ ] Equipment properties cleaned (no embedded data)
- [ ] Container capacity 13/13 from PDF (no hardcoded values)
- [ ] Monster action coverage >60% (add ~50 utility actions)
- [ ] Cross-dataset references validated
- [ ] All technical debt items from TODO.md addressed or moved to PARKING_LOT
- [ ] Ready for v1.0.0 stable release

---

## **v1.0.0 — Complete SRD 5.1 in JSON** 🚀

**Goal:** First stable release with complete SRD 5.1 coverage and production-ready quality.

> **Current checkpoint (2026-08-18):** The historical outline below records
> the original target. The authoritative release-candidate scope and gates are
> now [the v1 release contract](planning/v1_release_plan.md). Rules are no
> longer optional: the bundle ships the extracted rules dataset plus a bounded,
> source-grounded structured-mechanics layer. The only consumer gate still
> outside this repository is Blackmoor importing the exact candidate bundle.

**Prerequisites:**
- All core datasets complete (v0.11.0 Features, v0.12.0 NPCs, v0.13.0 Misc Creatures, v0.14.0 Magic Items)
- Rules dataset and bounded structured mechanics complete
- v0.16.0 Quality & Polish complete

**Complete SRD 5.1 Coverage (12+ datasets):**
- ✅ Monsters (296 + NPCs + Misc Creatures)
- ✅ Equipment (258 items)
- ✅ Spells (319)
- ✅ Tables (37+2 reference tables)
- ✅ Classes (12)
- ✅ Lineages (13)
- ✅ Conditions (15)
- ✅ Diseases (3)
- ✅ Madness (3 tables)
- ✅ Poisons (14)
- ✅ Features (~150-200 class/lineage features)
- ✅ Magic Items (TBD count)
- ✅ Rules (source prose plus bounded structured mechanics)

**Why This is v1.0.0:**
- Complete extraction of essential SRD 5.1 content
- All gameplay content available (monsters, spells, equipment, items, features)
- Cannot move to SRD 5.2.1 until 5.1 is complete
- First stable release with full dataset
- Ready for consumer integration (Blackmoor)

**First GitHub Release:**
- Complete dataset bundle (all JSON files)
- Full changelog (v0.1.0 → v1.0.0)
- Consumer documentation
- Example code
- License attribution

**Post-1.0.0:**
- v1.x.x - Bug fixes, data quality improvements for SRD 5.1
- v2.0.0 - Data model restructure (see below)
- v2.1.0 - SRD 5.2.1 extraction (new ruleset)

---

## 🏗️ **v2.0.0 — Data Model Restructure** **[ARCHITECTURE]** 📋 RESEARCH

**Status:** RESEARCH PHASE - Gathering API structure patterns
**Priority:** MEDIUM (post-v1.0 quality improvement)
**Effort:** High (~2-3 weeks including migration)
**Consumer Impact:** BREAKING - New data structure

**Goal:** Restructure JSON based on proven API patterns from dnd5eapi.co, 5e-bits, Open5e.

### Research Questions (In Progress)

**Pending API Analysis:**
1. **Field Grouping**
   - Current: Flat structure (all fields at root level)
   - Option A: Group ability scores `{ability_scores: {str: {...}, dex: {...}}}`
   - Option B: Group defenses `{defenses: {resistances: [], immunities: []}}`
   - Option C: Group by usage `{combat: {...}, characteristics: {...}}`
   - **Question:** What groupings do successful APIs use?

2. **Cross-References**
   - Current: String arrays `["fire", "cold"]`
   - Option A: Object arrays `[{name: "fire", url: "..."}]`
   - Option B: Hybrid `{type: "fire", type_id: "damage_type:fire"}`
   - **Question:** What's the balance between simplicity and richness?

3. **List vs Detail Shapes**
   - Current: Same structure for all views
   - Option A: Generate multiple shapes (list/summary/detail)
   - Option B: Single rich structure, clients filter
   - **Question:** What performance/UX tradeoffs exist?

4. **Resource Identity**
   - Current: `{id: "monster:aboleth", simple_name: "aboleth"}`
   - Target: `{index: "aboleth", url: "/monsters/aboleth", id: "monster:aboleth"}`
   - **Question:** What's the minimal resource identity contract?

### Proposed Scope (Subject to Change)

**Phase 1: Structure Analysis**
- ✅ Collect responses from dnd5eapi.co (REST)
- ⏳ Collect responses from 5e-bits (GraphQL)
- ⏳ Collect responses from Open5e (Django REST Framework)
- ⏳ Build comparison table of structural patterns
- ⏳ Document pros/cons of each approach

**Phase 2: Design Proposal**
- ⏳ Draft v2.0 monster.json structure (example)
- ⏳ Draft v2.0 spell.json structure (example)
- ⏳ Show before/after for each major dataset
- ⏳ Estimate breaking change impact
- ⏳ Get consumer feedback (Blackmoor, community)

**Phase 3: Implementation**
- ⏳ Update all schemas (v1.x → v2.0)
- ⏳ Migrate parse/postprocess modules
- ⏳ Generate multiple output shapes if needed
- ⏳ Update all tests and fixtures
- ⏳ Migration guide for consumers

**Phase 4: FastAPI Service (Optional)**
- ⏳ Implement REST endpoints
- ⏳ Generate OpenAPI spec from schemas
- ⏳ Add browsable API (Swagger UI)
- ⏳ Optional GraphQL layer

### Open Questions

**Backward Compatibility:**
- Ship both v1 and v2 formats during transition?
- Deprecation timeline for v1 format?
- Auto-migration tool for consumers?

**Performance:**
- File size impact of richer structures?
- Query performance with nested objects?
- Index size with multiple shapes?

**Consumer Input Needed:**
- What groupings make most sense for your use cases?
- List/summary/detail shapes useful, or just full data?
- REST service needed, or JSON files sufficient?

### Success Criteria

- ✅ Comprehensive API structure analysis documented
- ✅ v2.0 proposal with concrete before/after examples
- ✅ Consumer feedback incorporated
- ✅ Breaking changes justified and documented
- ✅ Migration path clear and tested
- ✅ Performance maintained or improved

**Note:** This is a major version bump. Won't ship until v1.0.0 is stable and we have real consumer usage patterns to inform decisions.

---

### Principles

* **Source of truth:** the PDF, not pre-existing JSON.
* **Fixtures:** used only for unit/golden tests.
* **Determinism:** identical inputs yield identical outputs.
* **Layered:** extract → parse → postprocess → index → validate.
* **No timestamps in dataset files.**

---
