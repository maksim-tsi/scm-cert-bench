# Evaluation — Agent Instructions

## Purpose
- Evaluate an agent implementation against SCM-Cert-Bench datasets.

## Output policy
- Write results to `results/` (gitignored) by default.

## Agent interface (expected)
- `answer_question(question: dict) -> str`
- `get_trace() -> list`

