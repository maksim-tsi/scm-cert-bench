# Gold Layer (`data/gold/`)

This directory contains public Gold-layer evaluation artifacts.

## Public Files

- `golden_tasks_questions_only.jsonl`
  - Agent-facing evaluation input.
  - Contains only `task_id`, `scenario_context`, `agent_prompt`, and `t_shirt_size`.
  - Excludes hidden answers, ground-truth reasoning, judge scores, and run internals.

## Private Files

The complete Gold set with answers and reasoning is intentionally excluded from the public repository. Maintainers may keep private copies under ignored local paths when needed for curation and scoring.
