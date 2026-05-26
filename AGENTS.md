# SCM-Cert-Bench — Agent Instructions

## What this repo is
- Research benchmark dataset + tooling for evaluating agentic AI in supply chain management.
- Key areas:
  - `data/` datasets + knowledge base inputs
  - `data/silver/` normalized Silver layer (committed)
  - `src/database/` Gold layer (PostgreSQL) ORM
  - `generation/` generation utilities (LLM client, templates)
  - `evaluation/` evaluation harness
  - `docs/` canonical documentation map (`docs/index.md`)

## Hard rules (do not violate)
- **Do not commit copyrighted source material.**
  - Textbooks live in `data/textbooks/` (gitignored).
  - CPIM manuals live in `data/cpim/` (gitignored).
- **Do not commit secrets**: `.env`, API keys, tokens.

## Security / DB isolation
- Benchmark generation database connections must use `SCM_BENCH_DB_URL`.
- Keep the benchmark DB isolated from any YAAM / agent-memory databases to prevent train-on-test contamination.

## Golden commands
- Setup: `./scripts/setup.sh`
- Quick sanity: `./venv/bin/python scripts/quickstart.py`
- Provider connectivity: `./venv/bin/python scripts/test_all_providers.py`
- Bronze ➜ Silver ETL: `./venv/bin/python scripts/etl_bronze_to_silver.py`
- Gold bootstrap (creates tables): `./venv/bin/python -c "from src.database.session import init_db; init_db()"`
- Tests: `./venv/bin/pytest`

## Outputs
- Put run outputs in `results/` or `artifacts/` (both gitignored).

## Documentation
- Start at `docs/index.md` and keep new narrative docs under `docs/` (not repo root).
