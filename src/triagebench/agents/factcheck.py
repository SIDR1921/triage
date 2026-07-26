"""Deterministic claim verification."""

from __future__ import annotations


def verify_claim(claim: str, evidence: dict[str, object]) -> bool:
    return bool(claim and evidence.get("deterministic", False))
