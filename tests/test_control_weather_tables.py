"""Source-truth tests for the three Control Weather stage ladders."""

from __future__ import annotations

from srd_builder.postprocess.derive_reference_tables import _CONTROL_WEATHER_TABLES


def test_control_weather_tables_match_srd_5_1() -> None:
    tables = {table["id"]: table for table in _CONTROL_WEATHER_TABLES}

    assert tables["table:control_weather_precipitation"]["rows"] == [
        [1, "Clear"],
        [2, "Light clouds"],
        [3, "Overcast or ground fog"],
        [4, "Rain, hail, or snow"],
        [5, "Torrential rain, driving hail, or blizzard"],
    ]
    assert tables["table:control_weather_temperature"]["rows"] == [
        [1, "Unbearable heat"],
        [2, "Hot"],
        [3, "Warm"],
        [4, "Cool"],
        [5, "Cold"],
        [6, "Arctic cold"],
    ]
    assert tables["table:control_weather_wind"]["rows"] == [
        [1, "Calm"],
        [2, "Moderate wind"],
        [3, "Strong wind"],
        [4, "Gale"],
        [5, "Storm"],
    ]

    assert all(table["page"] == 131 for table in tables.values())
