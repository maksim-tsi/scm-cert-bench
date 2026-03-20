# SCM-Cert-Bench — Agent Instructions

## What this repo is
- Research benchmark dataset + tooling for evaluating agentic AI in supply chain management.
- Key areas:
  - `data/` datasets + knowledge base inputs
  - `generation/` generation utilities (LLM client, templates)
  - `evaluation/` evaluation harness
  - `docs/` canonical documentation map (`docs/index.md`)

## Hard rules (do not violate)
- **Do not commit copyrighted source material.**
  - Textbooks live in `data/textbooks/` (gitignored).
  - CPIM manuals live in `data/cpim/` (gitignored).
- **Do not commit secrets**: `.env`, API keys, tokens.

## Golden commands
- Setup: `./scripts/setup.sh`
- Quick sanity: `./venv/bin/python scripts/quickstart.py`
- Provider connectivity: `./venv/bin/python scripts/test_all_providers.py`
- Tests: `./venv/bin/pytest`

## Outputs
- Put run outputs in `results/` or `artifacts/` (both gitignored).

## Documentation
- Start at `docs/index.md` and keep new narrative docs under `docs/` (not repo root).

