"""Bounded, source-grounded mechanics for representative SRD 5.1 rules.

This module is intentionally a ruleset-specific postprocess, not a universal
RPG ontology. Source prose remains on every rule record; these tagged values
cover only the v1 contract cases that consumers otherwise retype as constants.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any

_RULE_MECHANICS: dict[str, list[dict[str, Any]]] = {
    "rule:the_environment/falling": [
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
    ],
    "rule:resting/short_rest": [
        {
            "kind": "duration",
            "name": "minimum_short_rest",
            "value": {"value": 1, "unit": "hours"},
        },
        {
            "kind": "cost",
            "name": "spend_hit_die",
            "trigger": "at_the_end_of_a_short_rest",
            "value": {"value": 1, "unit": "hit_dice"},
            "outcomes": [
                {
                    "when": "always",
                    "effects": [
                        {
                            "kind": "healing",
                            "operation": "add",
                            "value": {
                                "formula": "hit_die + constitution_modifier",
                                "unit": "hit_points",
                            },
                        }
                    ],
                }
            ],
        },
    ],
    "rule:resting/long_rest": [
        {
            "kind": "duration",
            "name": "minimum_long_rest",
            "value": {"value": 8, "unit": "hours"},
        },
        {
            "kind": "duration",
            "name": "strenuous_activity_interrupts_rest",
            "value": {"value": 1, "unit": "hours"},
        },
        {
            "kind": "effect",
            "name": "restore_hit_points",
            "trigger": "at_the_end_of_a_long_rest",
            "effect": {
                "kind": "healing",
                "operation": "restore",
                "value": {"formula": "hit_point_maximum", "unit": "hit_points"},
            },
        },
        {
            "kind": "effect",
            "name": "restore_hit_dice",
            "trigger": "at_the_end_of_a_long_rest",
            "effect": {
                "kind": "restore_resource",
                "operation": "restore",
                "resource": "hit_dice",
                "value": {
                    "formula": "max(1, floor(total_hit_dice / 2))",
                    "unit": "hit_dice",
                },
            },
        },
        {
            "kind": "limit",
            "name": "long_rest_benefit_frequency",
            "value": {"value": 1, "unit": "rests"},
            "period": {"value": 24, "unit": "hours"},
            "requirements": ["at_least_1_hit_point_at_start"],
        },
    ],
    "rule:damage_and_healing/death_saving_throws": [
        {
            "kind": "check",
            "name": "death_saving_throw",
            "trigger": "start_turn_with_0_hit_points",
            "check": {"kind": "saving_throw", "die": "d20", "dc": 10},
            "outcomes": [
                {
                    "when": "success",
                    "effects": [
                        {
                            "kind": "counter",
                            "operation": "add",
                            "counter": "death_save_successes",
                            "value": {"value": 1, "unit": "successes"},
                        }
                    ],
                },
                {
                    "when": "failure",
                    "effects": [
                        {
                            "kind": "counter",
                            "operation": "add",
                            "counter": "death_save_failures",
                            "value": {"value": 1, "unit": "failures"},
                        }
                    ],
                },
                {
                    "when": "natural_1",
                    "effects": [
                        {
                            "kind": "counter",
                            "operation": "add",
                            "counter": "death_save_failures",
                            "value": {"value": 2, "unit": "failures"},
                        }
                    ],
                },
                {
                    "when": "natural_20",
                    "effects": [
                        {
                            "kind": "healing",
                            "operation": "add",
                            "value": {"value": 1, "unit": "hit_points"},
                        }
                    ],
                },
            ],
        },
        {
            "kind": "threshold",
            "name": "stabilize_after_successes",
            "value": {"value": 3, "unit": "successes"},
            "effect": {"kind": "state", "operation": "set", "state": "stable"},
        },
        {
            "kind": "threshold",
            "name": "die_after_failures",
            "value": {"value": 3, "unit": "failures"},
            "effect": {"kind": "death", "operation": "apply"},
        },
        {
            "kind": "effect",
            "name": "damage_at_0_hit_points",
            "trigger": "take_damage_while_at_0_hit_points",
            "outcomes": [
                {
                    "when": "noncritical_damage",
                    "effects": [
                        {
                            "kind": "counter",
                            "operation": "add",
                            "counter": "death_save_failures",
                            "value": {"value": 1, "unit": "failures"},
                        }
                    ],
                },
                {
                    "when": "critical_hit",
                    "effects": [
                        {
                            "kind": "counter",
                            "operation": "add",
                            "counter": "death_save_failures",
                            "value": {"value": 2, "unit": "failures"},
                        }
                    ],
                },
            ],
        },
    ],
    "rule:damage_and_healing/instant_death": [
        {
            "kind": "effect",
            "name": "massive_damage_instant_death",
            "trigger": "remaining_damage_at_0_hit_points_is_at_least_hit_point_maximum",
            "effect": {"kind": "death", "operation": "apply"},
        }
    ],
    "rule:damage_and_healing/stabilizing_a_creature": [
        {
            "kind": "check",
            "name": "administer_first_aid",
            "check": {
                "kind": "ability_check",
                "dc": 10,
                "ability_id": "ability:wisdom",
                "skill_id": "skill:medicine",
            },
            "outcomes": [
                {
                    "when": "success",
                    "effects": [{"kind": "state", "operation": "set", "state": "stable"}],
                }
            ],
        },
        {
            "kind": "duration",
            "name": "stable_creature_regains_hit_point",
            "trigger": "stable_and_not_healed",
            "value": {"dice": "1d4", "unit": "hours"},
            "outcomes": [
                {
                    "when": "always",
                    "effects": [
                        {
                            "kind": "healing",
                            "operation": "add",
                            "value": {"value": 1, "unit": "hit_points"},
                        }
                    ],
                }
            ],
        },
    ],
    "rule:magic_items/attunement": [
        {
            "kind": "duration",
            "name": "attune_to_item",
            "trigger": "focus_on_one_item_while_in_physical_contact",
            "value": {"value": 1, "unit": "short_rests"},
        },
        {
            "kind": "limit",
            "name": "attuned_items_per_creature",
            "value": {"value": 3, "unit": "items"},
        },
        {
            "kind": "limit",
            "name": "creatures_per_attuned_item",
            "value": {"value": 1, "unit": "creatures"},
        },
        {
            "kind": "limit",
            "name": "copies_of_same_item_per_creature",
            "value": {"value": 1, "unit": "items"},
        },
        {
            "kind": "duration",
            "name": "voluntarily_end_attunement",
            "value": {"value": 1, "unit": "short_rests"},
            "requirements": ["item_is_not_cursed"],
        },
    ],
}


def mechanics_for_rule(rule_id: str) -> list[dict[str, Any]]:
    """Return an independent copy of the mechanics emitted for ``rule_id``."""

    return deepcopy(_RULE_MECHANICS.get(rule_id, []))


def add_derived_rules(rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Append the missing Attunement rule while avoiding future duplication."""

    if any(str(rule.get("name", "")).casefold() == "attunement" for rule in rules):
        return list(rules)
    source = next((str(rule["source"]) for rule in rules if rule.get("source")), "SRD_CC_v5.1")
    attunement = {
        "name": "Attunement",
        "category": "Magic Items",
        "text": [
            "Some magic items require a creature to form a bond with them before their magical properties can be used. This bond is called attunement, and certain items have a prerequisite for it. If the prerequisite is a class, a creature must be a member of that class to attune to the item. (If the class is a spellcasting class, a monster qualifies if it has spell slots and uses that class's spell list.) If the prerequisite is to be a spellcaster, a creature qualifies if it can cast at least one spell using its traits or features, not using a magic item or the like.",
            "Without becoming attuned to an item that requires attunement, a creature gains only its nonmagical benefits, unless its description states otherwise. For example, a magic shield that requires attunement provides the benefits of a normal shield to a creature not attuned to it, but none of its magical properties.",
            "Attuning to an item requires a creature to spend a short rest focused on only that item while being in physical contact with it (this can't be the same short rest used to learn the item's properties). This focus can take the form of weapon practice (for a weapon), meditation (for a wondrous item), or some other appropriate activity. If the short rest is interrupted, the attunement attempt fails. Otherwise, at the end of the short rest, the creature gains an intuitive understanding of how to activate any magical properties of the item, including any necessary command words.",
            "An item can be attuned to only one creature at a time, and a creature can be attuned to no more than three magic items at a time. Any attempt to attune to a fourth item fails; the creature must end its attunement to an item first. Additionally, a creature can't attune to more than one copy of an item. For example, a creature can't attune to more than one ring of protection at a time.",
            "A creature's attunement to an item ends if the creature no longer satisfies the prerequisites for attunement, if the item has been more than 100 feet away for at least 24 hours, if the creature dies, or if another creature attunes to the item. A creature can also voluntarily end attunement by spending another short rest focused on the item, unless the item is cursed.",
        ],
        "page": 206,
        "source": source,
    }
    return [*rules, attunement]
