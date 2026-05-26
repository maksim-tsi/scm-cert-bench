# Data

This directory contains benchmark datasets and knowledge base inputs.

Key entrypoints:
- Silver (normalized) layer: `data/silver/README.md`
- Gold validated benchmark set: `data/gold/`
- Public benchmark notes: `data/benchmark/README.md`

Gold directory purpose:
- `data/gold/` stores the curated golden set of benchmark tasks.
- Only selected and validated tasks belong here.
- This directory is for stable, review-approved benchmark artifacts.

Shareable evaluation subset:
- `data/gold/golden_tasks_questions_only.jsonl` is the agent/LLM-facing subset.
- Each JSONL row must contain exactly these keys: `task_id`, `scenario_context`, `agent_prompt`, `t_shirt_size`.
- This subset intentionally excludes answers and evaluation internals.

Local-only source materials (not committed):
- Textbook sources: `data/textbooks/source/` (gitignored)
- CPIM source manuals: `data/cpim/source/` (gitignored)
- Raw Bronze inputs and run outputs are not part of the public release.
