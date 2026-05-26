# Data — Agent Instructions

## Source materials (local-only)
- **Textbook sources**: `data/textbooks/source/` (gitignored)
- **CPIM source manuals**: `data/cpim/source/` (gitignored)

`data/knowledge_base/**` contains metadata and derived artifacts that are safe to commit.

## Don’t commit
- Any copyrighted source manuals/books (even if converted to Markdown).
- Any raw dumps that contain extensive verbatim excerpts from copyrighted sources.

## Preferred locations
- Benchmark datasets: `data/benchmark/`
- KB artifacts: `data/knowledge_base/static_kb.jsonl`, `data/knowledge_base/live_kb.jsonl`
- Silver layer (normalized, committed): `data/silver/`
- Gold validated benchmark set (selected/reviewed tasks): `data/gold/`

## Gold directory policy
- Use `data/gold/` for selected and validated benchmark tasks only.
- Keep artifacts in this directory stable and review-approved.
- Do not use `data/gold/` for draft, generated-but-unvalidated, or exploratory outputs.

## Shareable Gold Subset Policy
- Use `data/gold/golden_tasks_questions_only.jsonl` when sharing benchmark inputs with agents/LLMs.
- Keep exact key names and include exactly four keys per row:
	- `task_id`
	- `scenario_context`
	- `agent_prompt`
	- `t_shirt_size`
- Never include answer or eval-internal fields in this shareable subset.
- Explicitly drop and guard against fields like `ground_truth_answer`, `python_result`, `is_match`, `ground_truth_reasoning`, `required_skills`, and any non-approved extra key.
