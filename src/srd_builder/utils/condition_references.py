"""High-precision condition references derived from SRD prose."""

from __future__ import annotations

import re
from collections.abc import Iterable

from ..constants import SRD_CONDITION_NAMES

_CONDITION_RE = re.compile(
    rf"\b({'|'.join(SRD_CONDITION_NAMES)})\b",
    re.IGNORECASE,
)
_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")
_NEGATIVE_APPLICATION_RE = re.compile(
    r"\b(?:isn't|aren't|wasn't|weren't|not|no longer|can't|cannot|neither|"
    r"immune|immunity|cured?|removes?|release[sd]?|unaffected|"
    r"resistance|neutraliz(?:e|es|ed|ing)|advantage on saving throws against|"
    r"condition can be|suppress(?:es|ed|ing)?|protected?|prevents?|already|"
    r"resumes?)\b|"
    r"\b(?:creature|target|humanoid)\b[^.!?]{0,100}\bthat is\b",
    re.IGNORECASE,
)
_POSITIVE_APPLICATION_RE = re.compile(
    r"\b(?:be|being|become|becomes|is|are|remain|remains|fall|falls|land|lands|"
    r"knocked|rendered)\s+(?:either\s+|also\s+)?(?:already\s+)?"
    rf"(?:{'|'.join(SRD_CONDITION_NAMES)})\b|"
    rf"\bsubjected to the (?:{'|'.join(SRD_CONDITION_NAMES)}) condition\b",
    re.IGNORECASE,
)
_NON_CREATURE_SUBJECT_RE = re.compile(
    r"\b(?:portal|sensor|object|glyph|entrance|area|light)\b[^.!?]{0,80}"
    r"\b(?:is|are|becomes?|remains?|turns?)\s+(?:either\s+|also\s+)?"
    rf"(?:{'|'.join(SRD_CONDITION_NAMES)})\b",
    re.IGNORECASE,
)


def find_condition_references(texts: Iterable[str]) -> list[str]:
    """Return every named SRD condition as a resolving id, in source order."""

    references: list[str] = []
    for text in texts:
        for match in _CONDITION_RE.finditer(text):
            reference = f"condition:{match.group(1).lower()}"
            if reference not in references:
                references.append(reference)
    return references


def find_applied_conditions(text: str) -> list[str]:
    """Return conditions the prose positively applies, omitting immunity/removal."""

    references: list[str] = []
    for sentence in _SENTENCE_RE.split(text):
        matches = list(_CONDITION_RE.finditer(sentence))
        if (
            not matches
            or _NEGATIVE_APPLICATION_RE.search(sentence)
            or _NON_CREATURE_SUBJECT_RE.search(sentence)
        ):
            continue
        if not _POSITIVE_APPLICATION_RE.search(sentence):
            continue
        for match in matches:
            reference = f"condition:{match.group(1).lower()}"
            if reference not in references:
                references.append(reference)
    return references
