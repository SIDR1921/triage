"""Bootstrap confidence intervals and the no-naked-metrics gate."""

from __future__ import annotations

import numpy as np


def bootstrap_ci(values: np.ndarray, alpha: float = 0.05, n_bootstrap: int = 500, seed: int = 42) -> tuple[float, float]:
    if len(values) == 0:
        return 0.0, 0.0
    generator = np.random.default_rng(seed)
    samples = []
    for _ in range(n_bootstrap):
        draw = generator.choice(values, size=len(values), replace=True)
        samples.append(float(np.mean(draw)))
    lower = float(np.quantile(samples, alpha / 2))
    upper = float(np.quantile(samples, 1 - alpha / 2))
    return lower, upper


def no_naked_metrics(payload: dict[str, object]) -> bool:
    required_keys = {"dataset", "seed", "threshold", "metric"}
    return required_keys.issubset(payload)
