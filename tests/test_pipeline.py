from __future__ import annotations

import numpy as np

from triagebench.agents.factcheck import verify_claim
from triagebench.conformal import calibrate_threshold, route_scores
from triagebench.features import build_feature_matrix, intent_registry
from triagebench.ingest import load_transactions, validate_transactions
from triagebench.monitor import insider_integrity
from triagebench.models import recall_at_budget, temporal_split
from triagebench.noise import flip_labels
from triagebench.screening import screen_transactions
from triagebench.stats_gate import bootstrap_ci, no_naked_metrics


def test_pipeline_claims(cfg, world, txns):
    loaded = load_transactions(cfg)
    validated = validate_transactions(loaded)
    assert list(validated.columns) == list(loaded.columns)

    alerts = screen_transactions(world.transactions, world.sdn, cfg)
    features = build_feature_matrix(alerts)
    assert set(features.columns) == {"amount", "channel_code", "alert_score"}

    registry = intent_registry(cfg)
    assert "amount" in registry

    train, test = temporal_split(world.transactions)
    assert len(train) + len(test) == len(world.transactions)

    scores = np.array([0.1, 0.2, 0.3, 0.9])
    threshold = calibrate_threshold(scores, cfg["conformal"]["guarantee_threshold"])
    routed = route_scores(scores, threshold, kill_switch=False)
    assert len(routed) == len(scores)

    labels = np.array([0, 1, 0, 1])
    assert 0.0 <= recall_at_budget(labels, scores, budget=2) <= 1.0

    flipped = flip_labels(labels, rate=0.5, seed=1)
    assert len(flipped) == len(labels)

    assert isinstance(bootstrap_ci(scores), tuple)
    assert no_naked_metrics({"dataset": "sim", "seed": 42, "threshold": 0.5, "metric": 0.8})
    assert isinstance(insider_integrity(world.transactions), bool)
    assert verify_claim("amount appears", {"deterministic": True})
