from srd_builder.lexicon import (
    get_ability_abbreviation,
    get_lexicon,
    get_skill_ability,
)


def test_loads_srd_5_1_lexicon():
    lexicon = get_lexicon()

    assert lexicon.ruleset == "srd_5_1"
    assert lexicon.get_ability_abbreviation("Strength") == "STR"
    assert lexicon.get_skill_ability("Acrobatics") == "Dexterity"
    assert lexicon.get_skill_ability_id("Acrobatics") == "ability:dexterity"
    assert "skill:athletics" in lexicon.get_ability_skills("Strength")


def test_convenience_lookups_use_default_ruleset():
    assert get_ability_abbreviation("Wisdom") == "WIS"
    assert get_skill_ability("Perception") == "Wisdom"


def test_unknown_lexicon_entries_return_none():
    lexicon = get_lexicon()

    assert lexicon.get_ability_abbreviation("Unknown") is None
    assert lexicon.get_skill_ability("Unknown") is None
    assert lexicon.get_skill_ability_id("Unknown") is None
