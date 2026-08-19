"""Focused regression tests for disease save extraction."""

from __future__ import annotations

from srd_builder.parse.parse_diseases import parse_disease_records


def test_infection_save_is_selected_when_disease_has_multiple_saves() -> None:
    text = (
        "Stress forces a DC 13 Constitution saving throw. "
        "A nearby humanoid must succeed on a DC 10 Constitution saving throw "
        "or also become infected with the disease."
    )
    result = parse_disease_records(
        [{"name": "Cackle Fever", "raw_text": text, "page": 199}],
        "srd_5_1",
    )

    assert result[0]["save"] == {
        "ability": "constitution",
        "ability_id": "ability:constitution",
        "dc": 10,
        "role": "infection",
    }


def test_sight_rot_dc_first_save_is_extracted() -> None:
    text = (
        "A beast or humanoid that drinks tainted water must succeed on a "
        "DC 15 Constitution saving throw or become infected. "
        "One day after infection, the creature's vision starts to become blurry."
    )
    result = parse_disease_records(
        [{"name": "Sight Rot", "raw_text": text, "page": 199}],
        "srd_5_1",
    )

    assert result[0]["save"] == {
        "ability": "constitution",
        "ability_id": "ability:constitution",
        "dc": 15,
        "role": "infection",
    }
    assert result[0]["incubation"] == {"value": 1, "unit": "day"}
    assert result[0]["contagion"]["methods"] == ["ingestion"]


def test_cackle_fever_symptom_check_is_structured() -> None:
    text = (
        "Symptoms manifest 1d4 hours after infection and include fever. "
        "The infected creature gains one level of exhaustion. "
        "Any event that causes the infected creature great stress forces the creature "
        "to make a DC 13 Constitution saving throw. On a failed save, the creature "
        "takes 5 (1d10) psychic damage and becomes incapacitated with mad laughter "
        "for 1 minute. The creature can repeat the saving throw at the end of each "
        "of its turns, ending the incapacitated condition on a success. "
        "Any humanoid creature that starts its turn within 10 feet of an infected "
        "creature must succeed on a DC 10 Constitution saving throw or also become infected. "
        "At the end of each long rest, an infected creature can make a DC 13 "
        "Constitution saving throw. On a successful save, the DC for this save and "
        "for the save to avoid an attack of mad laughter drops by 1d6. When the "
        "saving throw DC drops to 0, the creature recovers from the disease. A "
        "creature that fails three of these saving throws gains a randomly determined "
        "form of indefinite madness, as described later."
    )
    disease = parse_disease_records(
        [{"name": "Cackle Fever", "raw_text": text, "page": 199}], "srd_5_1"
    )[0]

    assert disease["incubation"] == {"dice": "1d4", "unit": "hour"}
    assert disease["effects"]["conditions"] == [
        "condition:exhaustion",
        "condition:incapacitated",
    ]
    assert disease["contagion"]["methods"] == ["proximity"]
    assert disease["checks"] == [
        {
            "role": "symptom",
            "ability": "constitution",
            "ability_id": "ability:constitution",
            "dc": 13,
            "trigger": "when the infected creature experiences great stress",
            "on_failure": {
                "damage": {
                    "average": 5,
                    "formula": "1d10",
                    "type": "psychic",
                    "type_id": "damage:psychic",
                },
                "conditions": ["condition:incapacitated"],
                "duration": {"value": 1, "unit": "minute"},
            },
        },
        {
            "role": "recovery",
            "ability": "constitution",
            "ability_id": "ability:constitution",
            "dc": 13,
            "trigger": "end of each turn while incapacitated with mad laughter",
            "repeat": "end_of_each_turn",
            "on_success": {"ends_conditions": ["condition:incapacitated"]},
        },
        {
            "role": "recovery",
            "ability": "constitution",
            "ability_id": "ability:constitution",
            "dc": 13,
            "trigger": "end of each long rest while infected",
            "repeat": "end_of_long_rest",
            "on_success": {
                "dc_reduction": {
                    "formula": "1d6",
                    "targets": ["this_check", "symptom_check"],
                },
                "recovers_at_dc": 0,
            },
            "on_failure": {
                "failure_threshold": {
                    "count": 3,
                    "effect": "gains a randomly determined form of indefinite madness, as described later",
                }
            },
        },
    ]
