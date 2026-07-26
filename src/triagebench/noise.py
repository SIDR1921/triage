"""Analyst label-noise harness."""

from __future__ import annotations

import numpy as np


def flip_labels(labels: np.ndarray, rate: float, seed: int = 42) -> np.ndarray:
    generator = np.random.default_rng(seed)
    result = labels.copy()
    mask = generator.random(len(result)) < rate
    result[mask] = 1 - result[mask]
    return result
