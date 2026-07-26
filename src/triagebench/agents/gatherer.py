"""Deterministic evidence bundle builder."""

from __future__ import annotations

from typing import Any


def evidence_bundle(claim: str, context: dict[str, Any]) -> dict[str, Any]:
    return {"claim": claim, "context": context, "deterministic": True}
