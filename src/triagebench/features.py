"""Feature matrix plus intent registry."""

from __future__ import annotations

from typing import Any

import pandas as pd


def intent_registry(config: dict[str, Any]) -> list[str]:
    return list(config.get("features", {}).get("intent_registry", []))


def build_feature_matrix(alerts: pd.DataFrame) -> pd.DataFrame:
    frame = alerts.copy()
    if frame.empty:
        return pd.DataFrame(columns=["amount", "channel_code", "alert_score"])
    channel_codes = {value: index for index, value in enumerate(sorted(frame["channel"].astype(str).unique()))}
    return pd.DataFrame(
        {
            "amount": frame["amount"].astype(float),
            "channel_code": frame["channel"].astype(str).map(channel_codes).astype(int),
            "alert_score": frame["alert_score"].astype(float),
        }
    )
