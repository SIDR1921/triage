"""R4 fuzzy sanctions screening."""

from __future__ import annotations

from difflib import SequenceMatcher
from typing import Iterable


def fuzzy_score(left: str, right: str) -> int:
    return int(SequenceMatcher(None, left.lower(), right.lower()).ratio() * 100)


def best_match(name: str, candidates: Iterable[str]) -> tuple[str | None, int]:
    best_name: str | None = None
    best_score = -1
    for candidate in candidates:
        score = fuzzy_score(name, candidate)
        if score > best_score:
            best_name = candidate
            best_score = score
    return best_name, best_score
