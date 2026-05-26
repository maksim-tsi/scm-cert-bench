# Scripts

Utility scripts for setup, validation, public-release checks, generation, and provider connectivity.

## Public Scripts

- `setup.sh`: bootstrap a local Python environment and `.env`.
- `quickstart.py`: run local sanity checks for Python, dependencies, structure, and config.
- `validate_benchmark.py`: validate benchmark JSONL files.
- `extract_gold_questions_subset.py`: build an answer-safe Gold subset from a private complete Gold source.
- `prepare_public_release.sh`: remove tracked private/raw/internal artifacts from a release branch.
- `generate_synthetic_tasks.py`: generate synthetic tasks into `artifacts/generated_tasks/`.
- `seed_gold_layer.py`: seed the Gold PostgreSQL layer.
- `test_all_providers.py`: run provider connectivity checks.
- `test_infrastructure.py`: run PostgreSQL connectivity and isolation checks.
- `test_llm_client.py`: exercise multi-provider client behavior.
- `test_gemini.py`, `test_groq.py`, `test_mistral.py`: standalone provider smoke tests.
- `test_openrouter_client.py`, `test_openrouter_grok_reasoning.py`: OpenRouter smoke tests.
- `test_judge_prompt.py`: judge prompt sanity check.

## Gold Subset Usage

The public repository contains only `data/gold/golden_tasks_questions_only.jsonl`.
Maintainers can regenerate it from a private complete Gold file:

```bash
./venv/bin/python scripts/extract_gold_questions_subset.py \
  --source artifacts/hidden/complete_gold_source.jsonl \
  --output data/gold/golden_tasks_questions_only.jsonl
```

The script enforces approved output keys and rejects hidden answer, reasoning, and judge fields.

## Infrastructure Checks

```bash
./venv/bin/python scripts/test_infrastructure.py
./venv/bin/python scripts/test_infrastructure.py --check-schema
```

`SCM_BENCH_DB_URL` must point to the isolated benchmark database, not an agent-memory or YAAM database.
