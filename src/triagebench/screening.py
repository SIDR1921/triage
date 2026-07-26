"""R1/R3 rules plus R4 wiring to the alert store."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from .names import best_match


def screen_transactions(transactions: pd.DataFrame, sdn: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    rules = config.get("rules", {})
    screening_cfg = config.get("screening", {})
    amount_threshold = float(rules.get("amount_rule_threshold", 1000.0))
    channel_blocklist = set(rules.get("channel_blocklist", []))
    review_threshold = float(screening_cfg.get("review_score_threshold", 0.75))
    sdn_names = sdn.get("name", pd.Series(dtype=str)).tolist()

    alerts: list[dict[str, Any]] = []
    for record in transactions.to_dict(orient="records"):
        reasons: list[str] = []
        score = 0.0
        if record["amount"] >= amount_threshold:
            score += 0.5
            reasons.append("R1_AMOUNT")
        if record["channel"] in channel_blocklist:
            score += 0.25
            reasons.append("R3_CHANNEL")
        match_name, match_score = best_match(str(record["src_acct"]), sdn_names)
        if match_score >= int(review_threshold * 100):
            score += 0.25
            reasons.append("R4_SANCTIONS")
        if reasons:
            alerts.append({**record, "alert_score": round(score, 3), "alert_reasons": reasons, "sdn_match": match_name})
    return pd.DataFrame(alerts)


def write_alerts(alerts: pd.DataFrame, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    alerts.to_parquet(path, index=False)
