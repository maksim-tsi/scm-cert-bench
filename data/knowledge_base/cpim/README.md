# CPIM Source Handling

This directory documents how SCM-Cert-Bench handles ASCM/APICS CPIM source materials.

## Public Repository Policy

The public repository does not include CPIM manuals, raw extraction outputs, NotebookLM sessions, or complete extracted working files. Those materials are excluded to preserve copyright compliance and benchmark integrity.

## Local-Only Sources

Maintainers with appropriate access may place local CPIM source files under:

```text
data/cpim/source/
```

This path is ignored by git. Do not commit CPIM manuals or copied source text.

## Public Derived Artifacts

Public benchmark artifacts are limited to curated datasets and normalized public inputs, such as:

- `data/benchmark/`
- `data/silver/`
- `data/gold/golden_tasks_questions_only.jsonl`
- `data/knowledge_base/static_kb.jsonl`
- `data/knowledge_base/live_kb.jsonl`

Complete Gold answers and raw extraction sessions remain private.
