# TriageBench

TriageBench is a config-driven AML triage benchmark. It supports simulated and real-data modes, routes uncertain cases to humans, and keeps metrics auditable.

## Headline Numbers

- One YAML config controls the full pipeline.
- 2 input modes: `simgen` and real-data ingestion.
- 4 output roots: `data/processed/`, `reports/raw/`, `reports/final/`, and `state/`.

## Limitations

- This repo is a benchmark scaffold, not a production AML system.
- LLM-backed agents are optional and require an API key.
- Real-data mode expects the source CSVs to be present under `data/raw/`.

## Quickstart

```bash
make test
make all
```
