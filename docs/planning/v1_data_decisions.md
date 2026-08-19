# v1 Data-Contract Decisions

**Status:** implementation checkpoint for the v1 release candidate

This note records the decisions that are easy to lose when only the resulting
schemas are visible. The governing principle is to finish the public SRD 5.1
producer honestly, while leaving generalized extraction and cross-ruleset
modeling to Scribe.

## Entity identity stays stable for v1

The current `monster:` / `creature:` / `npc:` and `item:` / `magic_item:` /
`poison:` namespaces remain unchanged in v1. They are imperfect taxonomies,
but merging them now would rename hundreds of public identifiers, force a
consumer migration, and change more than the existing SRD producer promise.

The v1 rule is therefore:

- identifiers are opaque, source-local keys;
- consumers resolve them through records and `index.json`, never by parsing a
  prefix for domain meaning;
- every emitted internal reference must resolve; and
- any future identity consolidation is a separately planned MAJOR migration.

This freezes the existing identifiers without claiming the taxonomy is
universal. The broader identity proposal remains useful for Scribe and a future
major release, but is not smuggled into the public v1 checkpoint.

## Schema identity names the ruleset profile

The record-schema titles and canonical `$id` values explicitly name SRD 5.1.
That is intentional: these schemas describe the meaning of the SRD 5.1 records,
not merely a reusable JSON serialization. Calling them generic would hide 5e
assumptions before another ruleset has tested the boundary.

All ruleset schemas use the canonical base
`https://wolftales.github.io/srd-builder/schemas/srd_5_1/`. The adjacent build
report remains producer-level and therefore keeps a non-ruleset-qualified
schema ID. A future Scribe common schema must use a separate identity and be
earned through cross-ruleset comparison rather than by renaming these schemas.

## Structured mechanics are deliberately bounded

`rule.mechanics` proves shared tagged shapes for values, checks, durations,
costs, effects, outcomes, limits, scaling, and thresholds. v1 populates only
falling, rests, death/dying, stabilization, and attunement. Potion of Healing
uses an analogous source-grounded effect/value ladder in `magic_items.json`.

These fields are an SRD 5.1 contract. They are not evidence that the vocabulary
is agnostic across BRP, Rivers of London, Cyberpunk, or any other ruleset.
Unsupported mechanics stay in preserved source prose rather than being guessed.

## Weather tables retain the spell as source

The three Control Weather ladders now ship as `table:` records because their 16
rows were previously flattened into one spell-description string. The original
`spell:control_weather` prose remains unchanged. This is an additive structured
view over source content, not a replacement transcription.

## Attunement is a source-transcribed rule

The current rules extractor does not cover the Magic Items chapter. The v1
bundle therefore adds `rule:magic_items/attunement` from SRD page 206, preserves
the relevant source paragraphs, and attaches the timing and limit facts. The
provenance registry names the removal trigger: replace the transcription once
the live extractor covers that page and proves equivalent prose.

## Generic unarmored AC is not emitted

The proposed generic formula `10 + Dexterity modifier` was not found in the
403-page SRD 5.1 PDF after a whitespace-normalized full-document search. The
source does contain class-specific Unarmored Defense formulas for Barbarian
(Dexterity + Constitution, page 8) and Monk (Dexterity + Wisdom, page 26), and
those remain preserved as class features.

Because v1 requires every structured value to trace to the supplied SRD, the
generic baseline is rejected for this release rather than imported from a
different 5e source or consumer constant. If source evidence is later located,
it can be added as a normal source-grounded correction.

## Scribe boundary

Nothing here defines a universal dataset envelope, a cross-ruleset entity
model, or generalized document ingestion. The BRP and other ruleset surveys
remain Scribe research. Their job is to test these v1 choices after the public
SRD contract is stable, not to make the v1 contract absorb every future need.
