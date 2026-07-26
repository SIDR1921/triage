"""Dual-mode ingest: simgen or real-data with validation gate."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import pandas as pd

from .config import load_config
from .loaders import load_ibm, load_samld
from .simgen import build_world


CANONICAL_COLUMNS = [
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


def validate_transactions(frame: pd.DataFrame) -> pd.DataFrame:
    missing = [column for column in CANONICAL_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"missing canonical columns: {', '.join(missing)}")
    return frame.loc[:, CANONICAL_COLUMNS].copy()


def load_transactions(config: dict[str, Any]) -> pd.DataFrame:
    data_cfg = config.get("data", {})
    source = data_cfg.get("source", "simgen")
    if source == "simgen":
        return validate_transactions(build_world(config).transactions)

    if source == "ibm":
        ibm_path = Path(data_cfg.get("ibm_path", "data/raw/ibm/HI-Small_Trans.csv"))
        return validate_transactions(load_ibm(ibm_path))
    if source == "samld":
        samld_path = Path(data_cfg.get("samld_path", "data/raw/samld/SAML-D.csv"))
        return validate_transactions(load_samld(samld_path))
    raise ValueError(f"unsupported data source: {source}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/base.yaml")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    load_transactions(config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
