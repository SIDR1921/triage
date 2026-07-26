"""Self-contained world: transactions, customers, and SDN."""

from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Any

import pandas as pd


CANONICAL_COLS = [
    "txn_id",
    "ts",
    "src_acct",
    "dst_acct",
    "amount",
    "currency",
    "channel",
    "src_bank",
    "dst_bank",
    "is_laundering",
    "typology",
    "generator",
]

FIRST_NAMES = ["Suresh", "Lakshmi", "Mohammed", "Priya", "Arjun", "Fatima", "Wei", "Elena"]
LAST_NAMES = ["Kumar", "Chaudhary", "Srinivasan", "Khan", "Patel", "Iyer", "Chen", "Petrova"]
COUNTRIES = ["IN", "US", "AE", "GB"]
CHANNELS = ["wire", "ach", "cash", "card", "upi"]
TYPOLOGIES = ["smurfing", "mule", "layering", "rapid-movement"]


@dataclass(frozen=True)
class SimWorld:
    transactions: pd.DataFrame
    customers: pd.DataFrame
    sdn: pd.DataFrame


def _rng(seed: int) -> Random:
    return Random(seed)


def make_customers(count: int, seed: int = 42) -> pd.DataFrame:
    generator = _rng(seed)
    rows = []
    for index in range(count):
        first = generator.choice(FIRST_NAMES)
        last = generator.choice(LAST_NAMES)
        rows.append(
            {
                "customer_id": f"C{index:04d}",
                "name": f"{first} {last}",
                "country": generator.choice(COUNTRIES),
                "risk_score": round(generator.uniform(0, 1), 3),
            }
        )
    return pd.DataFrame(rows)


def make_sdn(count: int, seed: int = 42) -> pd.DataFrame:
    generator = _rng(seed + 7)
    rows = []
    for index in range(count):
        first = generator.choice(FIRST_NAMES)
        last = generator.choice(LAST_NAMES)
        rows.append(
            {
                "sdn_id": f"S{index:04d}",
                "name": f"{first} {last}",
                "program": generator.choice(["OFAC", "UN", "EU"]),
            }
        )
    return pd.DataFrame(rows)


def make_transactions(count: int, seed: int = 42) -> pd.DataFrame:
    generator = _rng(seed)
    rows = []
    for index in range(count):
        rows.append(
            {
                "txn_id": f"T{index:05d}",
                "ts": pd.Timestamp("2026-01-01") + pd.Timedelta(days=index),
                "src_acct": f"A{generator.randint(1000, 9999)}",
                "dst_acct": f"A{generator.randint(1000, 9999)}",
                "amount": round(generator.uniform(10, 5000), 2),
                "currency": generator.choice(["USD", "INR", "AED"]),
                "channel": generator.choice(CHANNELS),
                "src_bank": generator.choice(["Alpha", "Beta", "Gamma"]),
                "dst_bank": generator.choice(["Alpha", "Beta", "Gamma"]),
                "is_laundering": int(generator.randint(0, 1)),
                "typology": generator.choice(TYPOLOGIES),
                "generator": "simgen",
            }
        )
    return pd.DataFrame(rows)


def build_world(config: dict[str, Any]) -> SimWorld:
    simgen_cfg = config.get("simgen", {})
    seed = int(config.get("random_seed", 42))
    transactions = make_transactions(int(simgen_cfg.get("transaction_count", 100)), seed=seed)
    customers = make_customers(int(simgen_cfg.get("customer_count", 25)), seed=seed)
    sdn = make_sdn(int(simgen_cfg.get("sdn_count", 8)), seed=seed)
    return SimWorld(transactions=transactions, customers=customers, sdn=sdn)