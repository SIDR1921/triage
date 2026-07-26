from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from triagebench.config import load_config
from triagebench.simgen import build_world


@pytest.fixture()
def cfg() -> dict:
    return load_config("configs/base.yaml")


@pytest.fixture()
def world(cfg: dict):
    return build_world(cfg)


@pytest.fixture()
def txns(world):
    return world.transactions
