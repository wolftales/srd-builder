# srd-builder — findings from a downstream consumer (Blackmoor), 2026-08-16

Bundle audited: **srd-builder v0.39.1**, SRD 5.1, 1693 items / 16 datasets, as shipped in
`rulesets/srd_5_1/data/`.

> ## ⚠ LARGELY SUPERSEDED — amended 2026-08-19
>
> **This report measured `v0.39.1`. Re-measured against the shipped bundles since, every Tier 1
> and Tier 2 finding is closed.**
>
> | Metric | 0.39.1 | now |
> | --- | ---: | ---: |
> | `effects.save.on_success` | 116 half / 1 negates | 32 negates / 35 half |
> | `spells.effects.conditions` | 0/319 | 46/319 |
> | `poisons.conditions` / `.duration` / `damage.on_save` | 0 | 9/14, 8/14, 7/7 |
> | `rules.related_conditions` | 0/167 | 24/168 |
> | slash-welded spell slugs | 3 | 0 |
> | names with invisible hyphens (U+00AD) | 6 | 0 |
> | `diseases.save` present | 2/3 | 3/3 |
> | monster schema declared properties | 14 (13 undeclared) | 27 (0 undeclared) |
> | `poison.damage` declared keys | `dice` | `formula`, `average`, `on_save` |
>
> **The process ask was also implemented**, across roughly forty fields — every remaining empty
> field now declares its status (*"Reserved for a future packaged-quantity pass"*, *"Reserved
> legacy scalar; class progression rows now carry…"*). That was the one recommendation here
> likely to keep paying, and it is the one I would least want lost in a future rewrite.
>
> **`poisons.duration` deserves specific credit**: `{"unit": "hour", "dice": "4d6"}` for
> `torpor` solves the rolled-span problem with a union shape. That is better than what this
> report asked for. The consumer is now the limiting factor — Blackmoor's `DurationSpec` counts
> whole units and cannot yet hold it.
>
> **On attribution.** This report landed here as `9cffbe5` on 2026-08-16; `1.0.1` and `1.1.0`
> both shipped 2026-08-19. That is a sequence, not a proof of cause — the work may have been
> underway independently, and nothing here establishes otherwise.
>
> **Two findings below were wrong**, and they were deliberate design filed as defects:
> `meta.json.page_index` names 27 source regions and leaves 20 without a `dataset` pointer *on
> purpose* — it is a coverage statement, so "traps aren't in the bundle" mistook the feature for
> its absence; and `terminology.aliases` is a vocabulary-drift hook (exactly what a 5.2.1
> `species → lineage` ingest needs), not a thin rename map. Both were missed because this report
> was deficit-framed throughout. A companion design review found **45 strengths against 59
> weaknesses** — a review that only enumerates faults cannot say what to preserve.
>
> **Still open:** `rules.related_spells` / `related_features` / `related_tables` / `tags` /
> `parent_id` (all `0/168`, all marked low-value here) and the `index.json` alias wording.

Everything below was measured against the shipped files, not sampled. Counts are exact.

**How to read the priorities.** Tiers 1–4 are things that are *wrong*: incorrect values,
schemas that describe a shape the builder doesn't emit, and a README that advertises a
capability the data doesn't contain. Tier 5 is the full set of declared-but-empty fields —
**every one of those needs a decision too**, because a declared field is a promise to a
consumer. Where I note that Blackmoor has no consumer for something, that is an argument for
*retract* being the cheap and safe resolution, **not** for leaving a broken promise standing.
Consumer demand sets the order of work; it never decides whether a field gets resolved.

---

## Tier 1 — data that is wrong, not merely missing

### 1.1 `spells.effects.save.on_success` is `"half"` on almost every spell that has a save

```
spells with an effects.save block : 117 / 319
on_success distribution           : {"half": 116, "negates": 1}
"half" on a spell that deals NO damage : 66
```

116 of 117 say `half`. **66 of those have no `damage` block at all**, so "half" of nothing is
semantically void. This reads like a stamped default rather than an extracted value.

Concretely wrong:

```json
// spell:hold_person
"effects": {"save": {"ability": "wisdom", "ability_id": "ability:wisdom", "on_success": "half"}}
// its own description: "must succeed on a Wisdom saving throw or be paralyzed for the duration"
```

`hold_person` and `charm_person` are both `"half"`; both should be `"negates"`. The enum
already carries `negates` and `other` (`spell.schema.json`, `on_success` is `required`), so
this is a values fix, not a schema change.

**This is the highest-value item in the report** — a consumer trusting `on_success` today gets
a wrong answer on ~1/3 of save spells, silently.

### 1.2 Three spell slugs weld two words together where the name has "/"

| id | name | expected |
|---|---|---|
| `spell:antipathysympathy` | Antipathy/Sympathy | `antipathy_sympathy` |
| `spell:blindnessdeafness` | Blindness/Deafness | `blindness_deafness` |
| `spell:enlargereduce` | Enlarge/Reduce | `enlarge_reduce` |

Hyphens are handled correctly (`Ki-Empowered Strikes` → `ki_empowered_strikes`), so the
slugifier drops `/` without substituting a separator. Three records, all in `spells.json`.

### 1.3 Six display names carry invisible PDF hyphenation artifacts

Six `name` values contain ASCII `-` followed by **U+00AD SOFT HYPHEN** and **U+2010 HYPHEN**:

```
item:ladder_10_foot              Ladder (10-<U+00AD><U+2010>foot)
item:pole_10_foot                Pole (10-<U+00AD><U+2010>foot)
item:tent_two_person             Tent, two-<U+00AD><U+2010>person
monster:half_red_dragon_veteran  Half-<U+00AD><U+2010>Red Dragon Veteran
monster:will_o_wisp              Will-<U+00AD><U+2010>o’-<U+00AD><U+2010>Wisp
creature:saber_toothed_tiger     Saber-<U+00AD><U+2010>Toothed Tiger
```

These are line-break hyphenation from the source PDF surviving into user-visible strings. They
break equality comparison and render unpredictably. Good news: **0 records** have the same
artifact in `description`/`text`, so the cleanup is isolated to `name` on six records.

### 1.4 `disease:sight_rot` is missing its `save` block entirely

```
disease:sewer_plague    save = {"ability": "constitution", "dc": 11}
disease:cackle_fever    save = {"ability": "constitution", "dc": 10}
disease:sight_rot       save = null
```

Its own text states the save plainly: *"A beast or humanoid that drinks water tainted by sight
rot must succeed on a **DC 15 Constitution saving throw** or become infected."* That is the same
sentence form the extractor reads correctly on `sewer_plague` — one of three records, silently
dropped. Emit `save: {ability: "constitution", dc: 15}`.

Worth noting what is **not** wrong here, since it looked wrong at first glance: `save` is
*consistent* across all three records as "the save to catch the disease." `cackle_fever`'s DC 10
is its only infection save (contracted by proximity to a laughing victim), so storing 10 is
correct. Its two DC 13 saves — the stress-triggered one and the end-of-long-rest recovery one —
are a different mechanic with no field to live in; see Tier 5 #8.

### 1.5 A wider check that came back mostly clean

For completeness, since 1.4 raised the question: I swept every dataset for records whose prose
states a `DC n` while the record carries no structured DC anywhere. Diseases is the only place
this is a defect, because it is the only dataset where a `save` field exists and is
inconsistently filled. Elsewhere the counts are non-zero — magic_items 45, rules 6, spells 3,
features 2, equipment 2 — but those schemas declare no save/DC field at all, so prose is the
only place the number could be. That is a design question (see Tier 5 / the requirements
section), not a correctness bug, and I am flagging it as clean rather than leaving it as an
unexamined number someone else has to chase.

---

## Tier 2 — the schema documents a shape the builder does not produce

This class is worse than an empty field: an integrator codes against the published schema, and
the field never arrives.

### 2.1 `poison.schema.json` declares `damage.dice`; the builder emits `damage.formula`

```
schema declares : dice, type, type_id, on_save
data emits      : average, formula, type, type_id
```

`dice` and `on_save` are documented fiction. `formula` and `average` are undocumented fact. A
rename that reached the data and never reached the schema. The `damage` object has no
`additionalProperties: false`, so this passes validation silently — adding it would have caught
the drift.

### 2.2 `monster.schema.json` v2.1.0 declares 14 properties; the builder emits 26

Undeclared on all 317 records:

`challenge_rating` · `xp_value` · `size` · `type` · `alignment` · `saving_throws` · `skills` ·
`hit_dice` · `languages` · `page` · `traits` (259) · `legendary_actions` (32) · `reactions` (12)

To be fair: monsters set `additionalProperties: true`, so nothing fails validation — this is a
documentation gap, not a correctness bug. But `challenge_rating` and `xp_value` being
undocumented on the monster schema is a significant miss for anyone building encounter balance.
Note `page` is declared on `poison.schema.json` but not on `monster.schema.json`, though both
emit it.

---

## Tier 3 — declared but never populated, where it has cost a downstream consumer real work

### 3.1 `poisons.condition` and `poisons.duration` — 0 of 14

Both declared. Neither populated. The only statement of a poison's effect is its `description`.

**What this cost us:** a prose derivation in our SRD adapter, with three carve-outs, each added
because the data broke a simpler version:

1. Conditions must be read **from the saving-throw sentence onward** — four records open with
   provenance (*"This poison must be harvested from a dead or incapacitated wyvern"*), and a
   whole-description match leaves a wyvern **sting** imposing `incapacitated` on its *victim*.
   `crawler_mucus` is the sharp case: it is harvested from an incapacitated crawler **and**
   imposes real conditions, so one record yields one right answer and one wrong one.
2. Only integer durations can be taken — `torpor` runs *"for 4d6 hours"*.
3. Contingent sentences must be skipped — `drow_poison` is unconscious only *"if the saving
   throw fails by 5 or more"*.

If you populate these, the ids should cross-reference `conditions.json` (`condition:poisoned`,
not `poisoned`), matching the convention `damage.type_id` and `ability_id` already set, and
preserve the order the description names them in.

### 3.2 `poisons.damage.on_save` — 0 of 7 damage-bearing records

Same file, one field over. We currently regex `"half (as much|damage)"` out of the description
to decide whether a made save costs half damage or zero — a regex deciding hit-point loss.

Derived from each record's own text, the correct values are:

- **half** — `assassins_blood`, `midnight_tears`, `purple_worm_poison`, `serpent_venom`,
  `wyvern_poison`
- **none** — `burnt_othur_fumes`, `pale_tincture`

Two notes for the extractor: the SRD uses **two** phrasings for the same fact (five records use
the trailing *"…on a failed save, or half as much damage on a successful one"*, while
`assassins_blood` uses a separate sentence, *"On a successful save, the creature takes half
damage and isn't poisoned"*) — a single-pattern extractor will under-populate. And please
**omit the whole `damage` object** on the 7 records with no damage rather than emitting a
`{on_save: "none"}` stub; presence of `damage.formula` is how a consumer tells "wounds you"
from "overwhelms you".

Worth constraining to the same enum the spell schema already uses rather than the current
free-form string.

### 3.3 `spells.effects.conditions` — 0 of 173 records with an effects block

The identical gap on the sibling entity. Hold Person's own text says *"or be paralyzed for the
duration"* and its effects block carries no condition. Nothing is blocked for us today — our
spell layer can't apply conditions yet either — so this is **"prevent the second prose
derivation"**, not "unblock a stalled feature." Same asks as 3.1: prefixed ids, closed
vocabulary of 15 from `conditions.json`, description order preserved.

The `^[a-z_:]+$` pattern currently permits both `paralyzed` and `condition:paralyzed`; worth
tightening so the first consumer doesn't have to guess.

### 3.4 `rules.related_conditions` — 0 of 167

**24 of 167** rule records name a shipped condition's `simple_name` verbatim in their own
`text[]`, so this is derivable from text you already ship. Two edges carry real value:

- `rule:the_environment/falling` → `["condition:prone"]` — this would delete a hardcoded
  Python constant on our side.
- `rule:movement/travel_pace` → `["condition:exhaustion"]` — exactly the rule-relation edge we
  had to find by reading 167 records by hand.

`related_conditions` is the one worth populating. See the "not worth your time" list for the
other four cross-reference fields.

---

## Tier 4 — documentation defect

`data/README.md:37` advertises *"index.json — pre-built search index with **alias support**."*

The index's entire alias structure is:

```json
"aliases": {"races": "lineages", "race": "lineage"}
```

Two keys, a dataset-rename map for the race→lineage change. No dataset block exposes a
`by_alias` lookup (`"by_alias"` appears nowhere in the file), and per-record `aliases` is
absent — not empty — on all 1693 records.

Either reword the README to describe what the block is (a terminology-migration map), or ship
the alias data the wording implies. Minor consistency note: `aliases` is declared on 12 of 16
item schemas — `ability_score`, `features`, `skill`, `weapon_property` omit it — despite
carrying the same description.

---

## Tier 5 — the full declared-but-empty set: every one needs a decision

**50 fields are declared in a schema and populated on zero records.** A declared field is a
promise to a consumer, so each one needs a resolution — **populate** it, **reshape** it, or
**retract** it (drop it, or mark it reserved in its own `description`). *"Leave it declared and
empty"* is the one option that isn't available, because that is the state that cost us the
workaround in §3.1.

**Blackmoor's consumption sets the ORDER, never whether a field gets resolved.** Where I say we
have no consumer, that is an argument for *retract* being cheap and safe — not for ignoring it.
If you retract any of these, we lose nothing and the schema becomes true.

The sharpest one-line version of why this tier matters: **`meta.json` marks all sixteen datasets
`"status": "complete"`.** The bundle asserts completeness while carrying 43 declared fields that
are empty on every record. Whichever way each one resolves, that claim and the schema should end
up telling the same story.

You already have the right convention for this: `equipment.variant_of`, `.rarity`,
`.requires_attunement`, `.modifiers` are self-documented `FUTURE:`, `.section`/`.table_header`
are `INTERNAL:`, and `poisons.type` is `Reserved:`. **Those 7 are correctly handled and need no
action** — they declare their own status. The ask is to apply that same convention to the other
43.

The 43 collapse into 12 decisions:

| # | Field(s) | Empty on | Suggested | Reasoning |
|---|---|---|---|---|
| 1 | `aliases` — all 12 schemas that declare it | 0/1693 | **populate or retract, but pair with §4** | The README advertises alias support. Whichever way this goes, the README must match. If retracting: also drop from the 12 schemas. If populating: `index.json` needs a real `by_alias` map. Note it is *absent*, not empty, so a consumer can't distinguish "no synonyms" from "never extracted". |
| 2 | `poisons.condition`, `.duration`, `.damage.on_save` | 0/14, 0/14, 0/7 | **populate** | We consume these; §3.1/§3.2 give exact values and extraction gotchas. |
| 3 | `poisons.damage.dice` | n/a — drift | **retract/rename** | Declare `formula` + `average`, drop or alias `dice`. See §2.1. |
| 4 | `spells.effects.conditions` | 0/173 | **populate** | Same class as #2 on the sibling entity; prevents the second prose derivation. |
| 5 | `spells.source` | 0/319 | **populate** | Inconsistency, not a design gap: `poisons` carry `source: "SRD_CC_v5.1"` and spells carry none. Cheap. |
| 6 | `rules.related_conditions` | 0/167 | **populate** | 24 of 167 records name a shipped condition in their own text. Highest-precision of the cross-refs. |
| 7 | `rules.related_spells`, `.related_features`, `.related_tables`, `.parent_id`, `.tags` | 0/167 | **retract, or populate deliberately** | No consumer here, so retracting is free. If you'd rather populate: `related_tables` by naive name-match produces false positives ("proficiency bonus" → `table:rogue_progression`), so it needs real precision work; `tags` only pays off if `index.json` also gains `by_tag`. Both are real work — worth doing properly or not declaring. |
| 8 | `diseases.effects`, `.incubation`, `.duration`, `.contagion`, `.save.frequency` | 0/3 | **reshape, then populate** | Currently typed as free prose, so populating as-specced yields strings no better than `description`. Typed as `{value\|dice, unit}` and `effects` as condition-id refs, they become executable. Only 3 records — cheap either way. **One structural gap worth noting while you are in here:** a disease has more than one save. `cackle_fever` has three — DC 10 to catch it, DC 13 when stressed, DC 13 at each long rest to recover — and the schema models exactly one. The single `save` field currently holds "the save to catch it" consistently across all three records, which is a sound meaning; the recurring and recovery saves simply have nowhere to live. (`sight_rot`'s missing `save` is a straight defect and is filed at §1.4.) |
| 9 | `classes.equipment`, `.spellcasting.cantrips_known`, `.spellcasting.spells_known` | 0/12, 0/8, 0/8 | **populate** | The SRD ships all three (starting equipment lists, cantrips/spells-known tables). Nothing downstream blocks on them today, but they are straightforwardly extractable and clearly intended. |
| 10 | `features.level_acquired` | 0/245 | **reshape** — see below | A scalar cannot express the actual relationship. |
| 11 | `magic_items.summary`, `conditions.summary`, `rules.summary`; `magic_items.variant_of`; `monsters.armor_class.notes`, `.speed.notes`, `.senses.notes` | 0/240, 0/15, 0/167, 0/240, 0/317 ×3 | **retract or populate** | No consumer here either way. The three `summary` fields are the most defensible to keep — a one-sentence tooltip is genuinely useful and derivable from the first sentence of `description`. The `.notes` fields look like extraction slots that never fired. |
| 12 | `classes.extraction_metadata.extraction_date`, `lineages.…` | 0/12, 0/13 | **populate or mark INTERNAL** | Builder provenance. `build_report.json` already carries a build timestamp, so this may simply be redundant — in which case retract. |

### #10 in detail — a shape fix, not a backfill

`features.level_acquired` is declared as a **single integer**, but the relationship is
many-to-many: Brutal Critical at Barbarian 9/13/17, Bardic Inspiration at Bard 1/5/10/15,
Destroy Undead at Cleric 5/8/11/14/17. And some progression entries ("Path feature", "Divine
Domain feature") name no feature record at all — **77 of 247** progression entries fall into
those two buckets. Populating the field as declared is impossible for those 77.

Either respec as `levels: integer[]`, or drop it in favour of an id-keyed edge on the class
progression rows (`classes[].progression[].feature_ids` carrying `feature:{class}:{simple_name}`,
kept alongside the existing human-readable label array). The id edge is what a consumer actually
needs to resolve "what do I gain at level N?" to real records.

---

---

# Part II — Requirements: what we need that the dataset does not model

Everything above is a defect: something wrong, drifted, or declared-and-empty. **This part is
different in kind.** These are asks, not bugs — facts about the game system that the bundle does
not carry at all, surfaced by a consumer that has now built enough mechanics to hit them.

Most of this only became visible in the last few weeks, as a hazard lane, a spell lane and an
equipment model shipped. Six months ago there would have been nothing to ask for.

**Two filters were applied, and they matter.** Every item below (1) was checked against the
schemas to confirm the field genuinely is not declared — anything merely declared-and-empty went
to Tier 5 instead; and (2) **must be extractable from SRD 5.1 text.** Anything that would
require inventing content beyond the SRD was dropped, and the drops are listed at the end. If
srd-builder cannot source it from the PDF, it is not a builder ask.

**The most useful finding is a reframing.** A large share of these are not missing data at all —
the data ships, and nothing *links* or *types* it. Those are the cheap ones, and they are
grouped separately below.

## II.A — The data already ships; only the link or the type is missing

These need no extraction work. This is the group to do first.

| # | Ask | What ships today | What is missing |
|---|---|---|---|
| A1 | **Type the entries in `classes[].tables_referenced`** | Every class carries resolving refs, e.g. `class:wizard` → `["table:proficiency_bonus", "table:spell_slots_full_caster", "table:wizard_progression"]`, and `table:spell_slots_full_caster` is a complete 10-column × 20-row table. **All refs resolve.** | It is an untyped bag. Nothing says which entry is the slot table, which is the progression table, which is proficiency bonus — a consumer must pattern-match on names. A keyed object (`{spell_slots: ..., progression: ..., proficiency_bonus: ...}`) or a `role` per entry makes it usable. |
| A2 | **Resolve `progression[].features` to feature ids** | `progression[]` rows are `{level, features}`; `features.json` ids are `feature:fighter:action_surge`. | The `features` array holds display strings with parentheticals — `"Action Surge (one use)"`, `"Extra Attack (2)"`, `"Martial Archetype feature"` — that join to nothing. Add `feature_ids: string[]` **alongside** the labels (the labels are the display text and should stay). |
| A3 | **Give class proficiencies machine refs** | `proficiencies.weapons` / `.armor` are declared and populated on all 12 classes. | The values are English plurals and category words — `"quarterstaffs"`, `"scimitars"`, `"shields"`, `"simple"`, `"martial"`, `"light"`. I checked all **21 distinct tokens against both `name` and `simple_name` on all 259 equipment records: 21 of 21 match nothing.** The field is populated and joins to zero records. Add `weapon_refs` / `armor_category_refs` beside it. |
| A4 | **Give magic items a machine `category`** | 240 records, each with a display `type` string: `Weapon` 29, `Armor` 17, `Ring` 22, `Potion` 20, `Wondrous item` 120. | No `category` key, and the schema is `additionalProperties: false` so nothing can add one downstream. Blackmoor's weapon and armour locators both gate on `category`, so **46 magic weapons and armours cannot be wielded or worn.** Either add `category` matching equipment.json's vocabulary, or normalise `type` into one. |
| A5 | **Emit the three weather ladders as tables** | The table extractor works and produced 41 tables — including `table:travel_pace`. | SRD 5.1 p.131 prints three ordinal tables inside Control Weather — Precipitation 1–5 (5 = blizzard), Temperature 1–6 (6 = Arctic cold), Wind 1–5 (5 = Storm). All three were flattened into one run-on string inside `spell:control_weather.description`; `tables.json` has **zero** weather tables. These are the only severity ladders the SRD prints, and they are exactly what a weather system needs. |

## II.B — A rule's mechanics have nowhere to live

`rule.schema.json` is `additionalProperties: false` and declares `text`, `tags`, `related_*` and
nothing mechanical. So for every rule in the book, the numbers exist only inside prose
paragraphs. Blackmoor has therefore had to retype them as Python constants — each one a standing
violation of our own ruling that baseline rules ship as data.

**The single highest-value structural ask in this report: add a `mechanics` block to
`rule.schema.json`.** Everything in this group follows from it.

| # | Rule | The numbers, and where they are now |
|---|---|---|
| B1 | **Death and dying** | DC 10, three successes to stabilise, three failures to die, natural 20 → regain 1 HP, natural 1 → counts as two failures, damage at 0 HP → one failure (two if critical), stabilised creature regains 1 HP after 1d4 hours. All prose in `rule:damage_and_healing/death_saving_throws`. In our code: `resolver.py:672` `target=10`, `combat.py:695` `dc=10` (a **second** copy), `combat.py:684/686` the 3-and-3 thresholds, `condition_lifecycle.py:55` `STABLE_WAKE_WINDOW_TICKS = 4 * 60`. **The SRD's instant-death clause (damage ≥ hit point maximum) is implemented nowhere at all** — with no typed fact, nothing can notice it is missing. |
| B2 | **Resting** | Short rest ≥ 1 hour, long rest ≥ 8 hours, once per 24 hours, must start above 0 HP, regain half your total Hit Dice (minimum one). In our code: `recovery.py:57` `LONG_REST_DURATION_TICKS = 8 * 60`, `recovery.py:66` `SHORT_REST_DURATION_TICKS = 60`. |
| B3 | **Falling** | 1d6 bludgeoning per 10 feet, maximum 20d6, lands prone unless it avoids damage. Retyped in `hazards.py` as `_FALLING_DIE`/`_FALLING_FEET_PER_DIE`/`_FALLING_MAX_DICE`. See also C1. |
| B4 | **Unarmoured AC** | "Without armor or a shield, your AC equals 10 + your Dexterity modifier." Every *armour* record carries a typed `armor_class {base, dex_bonus, max_bonus}` block — the unarmoured baseline, the one every character starts from, appears nowhere in the bundle. |
| B5 | **Illumination and obscurement** | Bright / dim / darkness, mapping to lightly obscured (disadvantage on sight-based Perception) and heavily obscured (effectively blinded). Prose only. Low priority — Blackmoor models this but does not yet depend on the numbers. |
| B6 | **Attunement** | 240 records carry `requires_attunement` and 25 carry `attunement_requirements`, but **nothing in the bundle states what attunement costs or the limit of three attuned items.** A grep for "attun" across all 167 rule records returns one hit, and it is a false positive. The Magic Items chapter's rules were not extracted. |

## II.C — A new entity is needed

| # | Ask | Why |
|---|---|---|
| C1 | **A hazard / environmental-danger entity** (`hazards.json`) | The single most valuable new dataset for us. There is no hazard entity in the bundle; our entire hazard catalogue is fourteen poisons read from `poisons.json` plus **one profile typed by hand in Python** (falling). Suffocation is named in our code and deliberately refused, because its timer ("1 + Constitution modifier minutes") has no typed home. Proposed record: `{id, name, rule_ref, save: {ability, dc} \| null, damage: {dice, type, scales_per: {value, unit}, max_dice, on_success} \| null, conditions: [condition:*], condition_trigger: damage\|failed_save, duration}`. Note this shape is already proven — it is what our adapter built by hand, and `hazard:falling` populates it exactly. |
| C2 | **A creature-capability concept — starting with unarmed strike** | ~~Originally filed as "add an `item:unarmed_strike` record". That was wrong, and the SRD says why:~~ `rule:making_an_attack/melee_attacks` states *"a punch, kick, head-butt, or similar forceful blow **(none of which count as weapons)**. On a hit, an unarmed strike deals bludgeoning damage equal to **1 + your Strength modifier**. You are proficient with your unarmed strikes."* An item record would contradict the rule's own "not weapons" clause. Unarmed strike is a **capability essentially every non-inert creature has**, and the dataset has no place for that idea — not a missing catalog row but a missing *kind* of fact. Nearest cheap fix is B-group: a `mechanics` block on the rule carrying `{damage: {value: 1, modifier: "strength", type: "bludgeoning"}, always_proficient: true}`. Flagged separately for us: Blackmoor currently resolves this as **1d6**, which is a house rule, not the SRD. |
| C3 | **A subclass entity** | Every class names exactly one `subclass:*` id — `subclass:champion`, `subclass:college_of_lore`, `subclass:draconic_bloodline`, … — and **all 12 dangle.** `index.json` contains zero `subclass:` ids. The subclass *features* do ship, filed under the parent class. Either emit subclass records or drop the dangling refs. |

## II.D — Typed value shapes

These are schema-shape asks: a field exists or is planned, but its type cannot express what the
SRD actually says.

| # | Ask | The problem |
|---|---|---|
| D1 | **A duration value type that is not a plain integer** | SRD durations are frequently dice or ability-derived: "poisoned for **4d6** hours", "regains 1 hit point after **1d4** hours", "hold its breath for **1 + its Constitution modifier** minutes". A `{value, unit}` shape cannot hold these; something like `{dice \| value \| formula, unit}` can. This is why our poison derivation takes no duration from `torpor` and why suffocation is uninstalled. |
| D2 | **`spells.duration.length` is prose** | Declared as `{requires_concentration: bool, length: string}`. 319 spells produce **25 distinct strings**, including dirty variants that prove nothing machine-readable ever consumes them (trailing periods, casing drift). Needs a typed value beside the display string. |
| D3 | **`spells.casting.time` is prose** | 13 distinct free strings over 319 spells — 241 "1 action", 31 "1 minute", plus reaction entries that bury the trigger in the sentence ("1 reaction, which you take when…"). Our action-economy layer consequently treats every spell as a 1-action cast. Needs `{amount, unit}` plus a separate `reaction_trigger`. |
| D4 | **A time-unit vocabulary** | Nothing in the bundle states that a round is 6 seconds, or relates round/minute/hour/day. Our adapter defines the whole ladder in Python. |
| D5 | **Exhaustion triggers** | `condition:exhaustion` is the **best-typed condition in the dataset** — six levels, level 6 = Death, plus stacking and long-rest recovery rules. What is entirely absent is any typed statement of what *causes* a level, though the SRD names triggers explicitly (forced march, going without food or water). Typed levels with untyped triggers is a ladder with no bottom rung. |
| D6 | **A consumable's effect** | No record anywhere states what drinking a potion does. `item:potion_of_healing` is category `gear` with cost and weight; `magic_item:potion_of_healing` is a name, a rarity and one prose paragraph. Neither schema declares an effect field and both are `additionalProperties: false`, so there is nowhere to put one. Our `2d4+2` is a Python literal (`consumables.py:46`), and the SRD's four-tier ladder (2d4+2 / 4d4+4 / 8d4+8 / 10d4+20) is one run-on sentence. |
| D7 | **Spell scaling as an increment** | The `scaling` block declares `type`, `base_level` and a human-readable `formula` string — no field for the increment itself, nor for the character levels at which a cantrip steps up. Our adapter hardcodes the cantrip ladder as `(5, 11, 17)` (`spellcasting.py:147`). |
| D8 | **Feature action cost and uses per rest** | A `features.json` record is prose only. There is no field for what a feature costs to use (action / bonus action / reaction) or how many times it can be used before a rest — the two facts an action-economy layer needs most. |
| D9 | **Monster action attack kind** | Every SRD statblock action opens by naming its kind — "Melee Weapon Attack:", "Ranged Spell Attack:". The dataset leaves that phrase inside `description[]` and types only a `range` object, so the kind must be inferred from prose. |

## Considered and deliberately dropped

Listed so nobody re-derives them and so you can see where the SRD-extractable filter bit.

| Dropped | Why |
|---|---|
| **Cold and heat exposure triggers** | Every fact checked out, but **SRD 5.1 contains no extreme-cold or extreme-heat rule at all.** `condition:exhaustion` names "the long-term effects of freezing or scorching temperatures" and then defers to "the effect's description" — which the SRD never prints. This is the headline of our own open issue #1276, and it is **not a builder ask**: srd-builder cannot extract a rule the document does not contain. Flagging it because it is the one place where the honest answer is "the source material is silent," and any implementation is house-ruling. |
| **Ammunition marking** | No Python in Blackmoor holds an ammunition fact, nothing consumes ammunition, and no shipped mechanic silently fails. A real future need, but not one the code has hit yet. |
| **Class proficiency joins** (as a *missing* fact) | The field IS declared and IS populated, so it is not "unmodelled". It survives as **A3** instead — a typed-ref upgrade of an existing field, which is a smaller and more accurate ask. |

## A note on how this list was built

Six parallel investigations, each finding independently checked by a separate adversarial pass,
and then the load-bearing claims re-verified by hand against the shipped files. That last step
mattered: **one high-priority finding claimed spell-slot data was missing entirely.** It is not —
it ships complete, with resolving refs, and the real gap is only that `tables_referenced` is
untyped. Acting on the unverified version would have had you rebuild data you already shipped.
Where this section says something is absent, it means someone opened the file and looked.

---

## One process ask

**If a field cannot be populated in the pass that introduces it, declare its status rather than
shipping it silently empty.**

You already do this well — `FUTURE:`, `INTERNAL:`, `Reserved:` on seven fields. The other 43
have no such marker, and that is the whole problem: an absent field says "not available", and a
`FUTURE:`-marked field says "coming later", but a **declared, unmarked, always-empty field says
"available, and your records happen to have none."** That is what sent us building a prose
parser with three correctness carve-outs to recover data the schema had already promised,
instead of filing this report a month ago.

Two mechanical helps:

- Adding `additionalProperties: false` to nested objects would catch the §2.1 drift class
  automatically.
- A build-time report of "declared properties with 0% population" would surface this whole tier
  on every build. It is the same query I ran to write this section, and it took one pass over
  the bundle.

---

## Suggested order

1. **§1.1** `spells.effects.save.on_success` — wrong values, silent, widest blast radius
2. **§2.1 / §2.2** schema drift — cheap, and prevents the next integrator's wasted day
3. **§1.2 / §1.3 / §1.4** slugs, invisible hyphens, and `sight_rot`'s missing save — 10 records
   total, all mechanical
4. **§3.2 / §3.1** poisons `on_save`, then `condition`/`duration` — small, bounded, removes a
   regex from a damage path
5. **§3.3 / §3.4** spell conditions and `related_conditions` — larger, and neither blocks
   anyone today
6. **§4** README wording — resolve together with Tier 5 #1, since they are the same decision
7. **Tier 5** the remaining declared-but-empty fields — 12 decisions covering 43 fields. Not
   urgent, but none of them should stay in the "declared, unmarked, empty" state.

Then, separately from the release: **Part II §II.A** — five asks where the data already ships and
only the link or the type is missing. Cheapest value in the whole document, and A4 (magic-item
`category`) unblocks 46 records that currently cannot be equipped by any consumer. **§II.B's
`mechanics` block on `rule.schema.json`** is the largest single structural change proposed here
and the one with the widest downstream effect — it is what would let a rule's numbers stop being
retyped as constants in every consumer that reads them.
