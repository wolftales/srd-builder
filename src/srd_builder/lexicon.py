"""Game lexicon loader for D&D terminology and aliases.

This module provides access to the game lexicon - a reference file containing
canonical terminology, abbreviations, and cross-dataset relationships for D&D 5e.

The lexicon is separate from PDF-extracted data and represents public domain
game mechanics (abbreviations, skill-ability mappings, etc.).
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

__all__ = ["get_lexicon", "get_ability_abbreviation", "get_skill_ability", "Lexicon"]


class Lexicon:
    """D&D game lexicon providing canonical terminology and relationships."""

    def __init__(self, data: dict[str, Any]):
        """Initialize lexicon from loaded JSON data.

        Args:
            data: Lexicon JSON data
        """
        self._data = data
        self._meta = data.get("_meta", {})
        self.ability_scores = data.get("ability_scores", {})
        self.skills = data.get("skills", {})
        self.damage_types = data.get("damage_types", {})
        self.weapon_properties = data.get("weapon_properties", {})

    @property
    def ruleset(self) -> str:
        """Get ruleset identifier."""
        return self._meta.get("ruleset", "unknown")

    @property
    def version(self) -> str:
        """Get lexicon version."""
        return self._meta.get("version", "0.0.0")

    def get_ability_abbreviation(self, ability_name: str) -> str | None:
        """Get canonical abbreviation for an ability score.

        Args:
            ability_name: Canonical ability name (e.g., "Strength")

        Returns:
            Primary abbreviation (e.g., "STR") or None if not found
        """
        ability_data = self.ability_scores.get(ability_name)
        if ability_data and "abbreviations" in ability_data:
            return ability_data["abbreviations"][0]  # Return primary abbreviation
        return None

    def get_ability_skills(self, ability_name: str) -> list[str]:
        """Get list of skills associated with an ability.

        Args:
            ability_name: Canonical ability name (e.g., "Strength")

        Returns:
            List of skill IDs (e.g., ["skill:athletics"])
        """
        skills = []
        for _skill_name, skill_data in self.skills.items():
            if skill_data.get("ability") == ability_name:
                skills.append(skill_data["id"])
        return skills

    def get_skill_ability(self, skill_name: str) -> str | None:
        """Get ability associated with a skill.

        Args:
            skill_name: Canonical skill name (e.g., "Acrobatics")

        Returns:
            Ability name (e.g., "Dexterity") or None if not found
        """
        skill_data = self.skills.get(skill_name)
        if skill_data:
            return skill_data.get("ability")
        return None

    def get_skill_ability_id(self, skill_name: str) -> str | None:
        """Get ability ID associated with a skill.

        Args:
            skill_name: Canonical skill name (e.g., "Acrobatics")

        Returns:
            Ability ID (e.g., "ability:dexterity") or None if not found
        """
        skill_data = self.skills.get(skill_name)
        if skill_data:
            return skill_data.get("ability_id")
        return None


@lru_cache(maxsize=4)
def get_lexicon(ruleset: str = "srd_5_1") -> Lexicon:
    """Load game lexicon for specified ruleset.

    Lexicon is cached after first load for performance.

    Args:
        ruleset: Ruleset identifier (default: "srd_5_1")

    Returns:
        Lexicon instance

    Raises:
        FileNotFoundError: If lexicon file doesn't exist
        json.JSONDecodeError: If lexicon file is malformed
    """
    # Find lexicon file
    lexicon_path = Path(__file__).parent.parent.parent / "schemas" / ruleset / "lexicon.json"

    if not lexicon_path.exists():
        raise FileNotFoundError(f"Lexicon not found for ruleset '{ruleset}' at {lexicon_path}")

    # Load and parse
    with open(lexicon_path, encoding="utf-8") as f:
        data = json.load(f)

    return Lexicon(data)


# Convenience functions for common lookups


def get_ability_abbreviation(ability_name: str, ruleset: str = "srd_5_1") -> str | None:
    """Get canonical abbreviation for an ability score.

    Args:
        ability_name: Canonical ability name (e.g., "Strength")
        ruleset: Ruleset identifier (default: "srd_5_1")

    Returns:
        Primary abbreviation (e.g., "STR") or None if not found
    """
    lexicon = get_lexicon(ruleset)
    return lexicon.get_ability_abbreviation(ability_name)


def get_skill_ability(skill_name: str, ruleset: str = "srd_5_1") -> str | None:
    """Get ability associated with a skill.

    Args:
        skill_name: Canonical skill name (e.g., "Acrobatics")
        ruleset: Ruleset identifier (default: "srd_5_1")

    Returns:
        Ability name (e.g., "Dexterity") or None if not found
    """
    lexicon = get_lexicon(ruleset)
    return lexicon.get_skill_ability(skill_name)
