"""PSI drift and insider integrity checks."""

from __future__ import annotations

import numpy as np
import pandas as pd


def psi(reference: pd.Series, actual: pd.Series, bins: int = 5) -> float:
    ref = pd.cut(reference, bins=bins, duplicates="drop")
    act = pd.cut(actual, bins=ref.cat.categories)
    ref_dist = ref.value_counts(normalize=True).sort_index()
    act_dist = act.value_counts(normalize=True).reindex(ref_dist.index, fill_value=0.0)
    ref_dist = ref_dist.replace(0, 1e-6)
    act_dist = act_dist.replace(0, 1e-6)
    return float(((act_dist - ref_dist) * np.log(act_dist / ref_dist)).sum())


def insider_integrity(frame: pd.DataFrame, peer_count_minimum: int = 2) -> bool:
    if frame.empty:
        return False
    peer_counts = frame.groupby("src_acct").size()
    return bool((peer_counts < peer_count_minimum).any())
