"""Regression tests for the bounded SRD 5.1 rule-mechanics contract."""

from __future__ import annotations

from srd_builder.postprocess.rule_mechanics import add_derived_rules, mechanics_for_rule
from srd_builder.postprocess.rules import clean_rule_record


def test_falling_mechanics_pin_damage_scaling_and_prone() -> None:
    mechanics = mechanics_for_rule("rule:the_environment/falling")

    assert mechanics == [
        {
            "kind": "damage",
            "name": "falling_damage",
            "trigger": "at_the_end_of_a_fall",
            "value": {"dice": "1d6", "unit": "damage"},
            "effect": {
                "kind": "damage",
                "operation": "apply",
                "damage_type_id": "damage:bludgeoning",
            },
            "scaling": {
                "per": {"value": 10, "unit": "feet"},
                "maximum": {"dice": "20d6", "unit": "damage"},
            },
            "outcomes": [
                {
                    "when": "damage_applied",
                    "effects": [
                        {
                            "kind": "condition",
                            "operation": "apply",
                            "condition_id": "condition:prone",
                        }
                    ],
                }
            ],
        }
    ]


def test_death_save_mechanics_pin_dc_and_special_rolls() -> None:
    mechanics = mechanics_for_rule("rule:damage_and_healing/death_saving_throws")
    death_check = mechanics[0]

    assert death_check["check"] == {"kind": "saving_throw", "die": "d20", "dc": 10}
    assert [outcome["when"] for outcome in death_check["outcomes"]] == [
        "success",
        "failure",
        "natural_1",
        "natural_20",
    ]
    assert mechanics[1]["value"] == {"value": 3, "unit": "successes"}
    assert mechanics[2]["value"] == {"value": 3, "unit": "failures"}
    damage_at_zero = mechanics[3]
    assert "effect" not in damage_at_zero
    assert [outcome["when"] for outcome in damage_at_zero["outcomes"]] == [
        "noncritical_damage",
        "critical_hit",
    ]
    assert [outcome["effects"][0]["value"]["value"] for outcome in damage_at_zero["outcomes"]] == [
        1,
        2,
    ]


def test_attunement_rule_is_added_once_with_source_prose_and_mechanics() -> None:
    existing = [
        {
            "name": "Example",
            "category": "Rules",
            "text": ["Example prose."],
            "page": 1,
            "source": "SRD_CC_v5.1",
        }
    ]

    augmented = add_derived_rules(existing)
    augmented_again = add_derived_rules(augmented)
    attunement = clean_rule_record(augmented[-1])

    assert len(augmented) == 2
    assert len(augmented_again) == 2
    assert attunement["id"] == "rule:magic_items/attunement"
    assert attunement["page"] == 206
    assert len(attunement["text"]) == 5
    prose = " ".join(attunement["text"])
    assert "a monster qualifies if it has spell slots" in prose
    assert "gains only its nonmagical benefits" in prose
    assert "can't be the same short rest used to learn the item's properties" in prose
    assert "Any attempt to attune to a fourth item fails" in prose
    assert "more than 100 feet away for at least 24 hours" in prose
    assert attunement["mechanics"][1] == {
        "kind": "limit",
        "name": "attuned_items_per_creature",
        "value": {"value": 3, "unit": "items"},
    }
    assert attunement["mechanics"][2]["value"] == {
        "value": 1,
        "unit": "creatures",
    }


def test_mechanics_results_are_independent_copies() -> None:
    first = mechanics_for_rule("rule:resting/short_rest")
    first[0]["value"]["value"] = 99

    assert mechanics_for_rule("rule:resting/short_rest")[0]["value"]["value"] == 1
