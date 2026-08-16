# srd-builder — findings from a downstream consumer (Blackmoor), 2026-08-16

Bundle audited: **srd-builder v0.39.1**, SRD 5.1, 1693 items / 16 datasets, as shipped in
`rulesets/srd_5_1/data/`.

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
| 8 | `diseases.effects`, `.incubation`, `.duration`, `.contagion`, `.save.frequency` | 0/3 | **reshape, then populate** | Currently typed as free prose, so populating as-specced yields strings no better than `description`. Typed as `{value\|dice, unit}` and `effects` as condition-id refs, they become executable. Only 3 records — cheap either way. **Also a live bug here:** `disease:sight_rot` is missing its `save` block entirely despite stating "DC 15 Constitution saving throw", and `cackle_fever.save.dc` is 10 (the proximity DC) while its own DC 13 is absent — so `save.dc` means different things on different records. |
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
3. **§1.2 / §1.3** slugs and invisible hyphens — 9 records total, mechanical
4. **§3.2 / §3.1** poisons `on_save`, then `condition`/`duration` — small, bounded, removes a
   regex from a damage path
5. **§3.3 / §3.4** spell conditions and `related_conditions` — larger, and neither blocks
   anyone today
6. **§4** README wording — resolve together with Tier 5 #1, since they are the same decision
7. **Tier 5** the remaining declared-but-empty fields — 12 decisions covering 43 fields. Not
   urgent, but none of them should stay in the "declared, unmarked, empty" state.
