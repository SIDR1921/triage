from __future__ import annotations
from pathlib import Path
import pandas as pd
from .simgen import CANONICAL_COLS

def _require(df : pd.DataFrame, cols : list[str], src:str) -> None:
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(
            f"{src}: expected columns missing: {missing}. "
            f"Found: {list(df.columns)[:12]}... — the file layout may have "
            f"changed; verify against the dataset's current documentation.")

def load_ibm(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype={"Account": str, "Account.1": str})   # (2)
    _require(df, ["Timestamp", "From Bank", "Account", "To Bank",
                  "Account.1", "Amount Paid", "Payment Currency",
                  "Payment Format", "Is Laundering"], "IBM AML")
    out = pd.DataFrame({
        "ts": pd.to_datetime(df["Timestamp"]),
        "src_acct": df["From Bank"].astype(str) + "_" + df["Account"],  # (3)
        "dst_acct": df["To Bank"].astype(str) + "_" + df["Account.1"],
        "amount": df["Amount Paid"].astype(float),
        "currency": df["Payment Currency"],
        "channel": df["Payment Format"],
        "src_bank": df["From Bank"].astype(str),
        "dst_bank": df["To Bank"].astype(str),
        "is_laundering": df["Is Laundering"].astype(int),
        "typology": "unlabeled",                               # (4)
    })
    out = out.sort_values("ts").reset_index(drop=True)
    out["txn_id"] = "T" + out.index.astype(str).str.zfill(8)   # (5)
    return out[CANONICAL_COLS]

def load_samld(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype={"Sender_account": str,
                                  "Receiver_account": str})
    _require(df, ["Date", "Time", "Sender_account", "Receiver_account",
                  "Amount", "Payment_currency", "Payment_type",
                  "Is_laundering", "Laundering_type"], "SAML-D")
    out = pd.DataFrame({
        "ts": pd.to_datetime(df["Date"] + " " + df["Time"]),   # (6)
        "src_acct": df["Sender_account"],
        "dst_acct": df["Receiver_account"],
        "amount": df["Amount"].astype(float),
        "currency": df["Payment_currency"],
        "channel": df["Payment_type"],
        "src_bank": "UNK",                                     # (7)
        "dst_bank": "UNK",
        "is_laundering": df["Is_laundering"].astype(int),
        "typology": df["Laundering_type"].fillna("unlabeled"),
    })
    out = out.sort_values("ts").reset_index(drop=True)
    out["txn_id"] = "T" + out.index.astype(str).str.zfill(8)
    return out[CANONICAL_COLS]
