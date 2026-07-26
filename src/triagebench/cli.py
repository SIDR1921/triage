"""One entry point for the pipeline."""

from __future__ import annotations

import argparse

from .config import load_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/base.yaml")
    args = parser.parse_args(argv)
    load_config(args.config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
