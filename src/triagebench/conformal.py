"""Guarantee threshold and kill-switch routing."""

from __future__ import annotations

import numpy as np


def calibrate_threshold(scores: np.ndarray, guarantee_threshold: float) -> float:
    if len(scores) == 0:
        return 1.0
    percentile = max(0.0, min(1.0, 1.0 - guarantee_threshold))
    return float(np.quantile(scores, percentile))


def route_scores(scores: np.ndarray, threshold: float, kill_switch: bool = False) -> np.ndarray:
    if kill_switch:
        return np.array(["human"] * len(scores), dtype=object)
    return np.where(scores >= threshold, "auto", "human")
