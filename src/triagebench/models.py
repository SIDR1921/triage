"""Temporal split, baseline, and recall@budget."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def temporal_split(frame: pd.DataFrame, split: float = 0.8) -> tuple[pd.DataFrame, pd.DataFrame]:
    ordered = frame.sort_values("ts").reset_index(drop=True)
    cutoff = max(1, int(len(ordered) * split))
    return ordered.iloc[:cutoff].copy(), ordered.iloc[cutoff:].copy()


def fit_baseline(train: pd.DataFrame) -> dict[str, Any]:
    return {"amount_mean": float(train["amount"].mean() if not train.empty else 0.0)}


def recall_at_budget(y_true: np.ndarray, scores: np.ndarray, budget: int) -> float:
    if budget <= 0 or len(y_true) == 0:
        return 0.0
    order = np.argsort(scores)[::-1][:budget]
    hits = y_true[order].sum()
    positives = y_true.sum()
    return float(hits / positives) if positives else 0.0
