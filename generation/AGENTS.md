# Generation — Agent Instructions

## Purpose
- LLM-facing generation utilities and templates for producing benchmark items.

## Determinism
- Default to `temperature=0` unless a task explicitly requires sampling.

## Local setup
- Ensure keys exist in `.env` (not committed):
  - `GOOGLE_API_KEY`, `MISTRAL_API_KEY`, `GROQ_API_KEY`

## Commands
- Provider sanity: `./venv/bin/python scripts/test_all_providers.py`
- LLM client behavior: `./venv/bin/python scripts/test_llm_client.py`

## Gold layer integration (PostgreSQL)
- When generation code starts querying the Gold layer, use `SCM_BENCH_DB_URL` via `src/database/` (do not use any YAAM/agent-memory DB URL).
