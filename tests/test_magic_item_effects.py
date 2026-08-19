"""Focused tests for bounded, source-grounded magic-item effects."""

from __future__ import annotations

from srd_builder.parse.parse_magic_items import parse_magic_items


def _block(text: str) -> dict[str, str]:
    return {"text": text}


def test_potion_of_healing_ladder_is_structured_from_source_text() -> None:
    raw = {
        "items": [
            {
                "name": "Potion of Healing",
                "metadata_blocks": [_block("Potion, varies")],
                "description_blocks": [
                    _block(
                        "You regain hit points when you drink this potion. "
                        "Potions of Healing Potion of … Rarity HP Regained "
                        "Healing Common 2d4 + 2 Greater healing Uncommon 4d4 + 4 "
                        "Superior healing Rare 8d4 + 8 Supreme healing Very rare "
                        "10d4 + 20"
                    )
                ],
                "page": 234,
            }
        ]
    }

    potion = parse_magic_items(raw, "srd_5_1")[0]

    assert potion["effects"] == [
        {
            "kind": "healing",
            "trigger": "consumed",
            "options": [
                {
                    "name": "Healing",
                    "rarity": "common",
                    "value": {"formula": "2d4+2", "unit": "hit_points"},
                },
                {
                    "name": "Greater healing",
                    "rarity": "uncommon",
                    "value": {"formula": "4d4+4", "unit": "hit_points"},
                },
                {
                    "name": "Superior healing",
                    "rarity": "rare",
                    "value": {"formula": "8d4+8", "unit": "hit_points"},
                },
                {
                    "name": "Supreme healing",
                    "rarity": "very rare",
                    "value": {"formula": "10d4+20", "unit": "hit_points"},
                },
            ],
        }
    ]


def test_unsupported_item_effects_remain_prose_only() -> None:
    raw = {
        "items": [
            {
                "name": "Example Wand",
                "metadata_blocks": [_block("Wand, uncommon")],
                "description_blocks": [_block("The wand casts a spell.")],
                "page": 1,
            }
        ]
    }

    item = parse_magic_items(raw, "srd_5_1")[0]

    assert "effects" not in item
