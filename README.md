# SCM-Cert-Bench: Logistics Competency-Grounded Benchmark for LLM Agents

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Paper: under review](https://img.shields.io/badge/Paper-under%20review-b31b1b.svg)](https://conferences.vilniustech.lt/index.php/TRANSBALTICA)
[![Dataset: answer-safe JSONL](https://img.shields.io/badge/Dataset-answer--safe%20JSONL-blue.svg)](data/gold/golden_tasks_questions_only.jsonl)

SCM-Cert-Bench is a benchmark dataset and tooling repository for evaluating large language model (LLM) agents in logistics and supply-chain decision support. It focuses on domain competence, quantitative reasoning, tool use, and provenance-aware benchmark construction.

## Paper

This repository supports the conference submission:

> Maksim Ilin and Dmitry Pavlyuk. *SCM-Cert-Bench: Logistics Competency-Grounded Benchmark for LLM Agents*. Under review for the 17th International Scientific Conference "TRANSBALTICA 2026: Transportation Science and Technology", VILNIUS TECH Faculty of Transport Engineering, Vilnius, Lithuania, September 17-18, 2026.

Authors:
- Maksim Ilin, ORCID: [0009-0006-1955-4777](https://orcid.org/0009-0006-1955-4777)
- Dmitry Pavlyuk, ORCID: [0000-0003-3710-9678](https://orcid.org/0000-0003-3710-9678)

Affiliations:
- PhD School, Transport and Telecommunication Institute, Latvia
- Data Analytics and Artificial Intelligence Research Cluster, Transport and Telecommunication Institute, Riga, Latvia

Corresponding author: Maksim Ilin, `Ilin.M@tsi.lv`

Abstract:

> Reliable deployment of large language model (LLM) agents in transportation and supply-chain decision support requires benchmarks that combine domain competence, quantitative reasoning, tool use, and reproducible provenance. SCM-Cert-Bench provides such a pipeline for logistics-oriented agents. It implements a Bronze/Silver/Gold medallion architecture, normalizing 427 Cognitive Task Templates, 2,000 retail quantitative rows, 100 port and terminal entities, and 390 economic story templates. A Triad generator combines a competency template, domain data, and a narrative scenario to synthesize tool-aware tasks. The current validated gold seed contains 119 curated tasks and an answer-safe JSONL subset for evaluation-time access. We report an experimental batch of 210 debug ledgers and 202 completed rows across four model families. LLM-as-judge scoring with tencent/hy3-preview yields average overall scores of 7.65-9.51 on evaluated subsets, while traces reveal mixed deterministic tool use and native arithmetic in completed logistics reasoning tasks and show why aggregate scores require trace-level operational interpretation for deployment.

Keywords: Supply Chain Management, Agentic AI, LLM Benchmark, Multi-Agent Systems, LLM Tools, LLM-as-judge.

## Repository Contents

Key public artifacts:
- `data/benchmark/`: benchmark release notes.
- `data/silver/`: normalized Silver-layer inputs used by the generation pipeline.
- `data/gold/golden_tasks_questions_only.jsonl`: answer-safe Gold subset for evaluation-time access.
- `generation/`: generation utilities, schemas, templates, and LLM clients.
- `evaluation/`: evaluation harness and LLM-as-judge components.
- `src/database/`: SQLAlchemy models and session utilities for the Gold PostgreSQL layer.
- `scripts/`: setup, validation, generation, and release utility scripts.
- `docs/`: public design documentation and Architecture Decision Records.

The complete Gold set with hidden answers and reasoning is intentionally not included in the public repository. This protects benchmark validity and reduces answer leakage for evaluated agents.

## Data Release Policy

This public branch excludes:
- copyrighted textbook and CPIM source materials;
- raw extraction outputs and NotebookLM session materials;
- paper drafts, internal reviews, and private discussion notes;
- complete Gold files containing hidden answers or ground-truth reasoning;
- run ledgers, debug traces, and intermediate evaluation outputs.

Local-only source materials, if legally available to a maintainer, belong under ignored paths such as `data/textbooks/` and `data/cpim/`. Generated run outputs belong under `results/` or `artifacts/`.

## Installation

Prerequisites:
- Python 3.13+
- PostgreSQL if using the Gold-layer database workflows
- Optional provider API keys for generation or judge workflows

Set up the project:

```bash
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Run a quick sanity check:

```bash
./venv/bin/python scripts/quickstart.py
```

Run tests:

```bash
./venv/bin/pytest
```

## Configuration

The benchmark database must use `SCM_BENCH_DB_URL`. Do not point this variable at any agent-memory, YAAM, or other non-benchmark database.

Optional LLM provider variables are documented in `.env.example`. The repository does not include secrets.

## Evaluation

Use `data/gold/golden_tasks_questions_only.jsonl` as the agent-facing input when evaluating systems without exposing hidden answers. The evaluation harness lives in `evaluation/`.

Before releasing new public data, run:

```bash
./venv/bin/python scripts/validate_benchmark.py
./venv/bin/python scripts/extract_gold_questions_subset.py --help
```

## Documentation

Start with:
- `docs/index.md`
- `docs/design-docs/repo-structure.md`
- `docs/design-docs/datasheet.md`
- `docs/design-docs/adr/index.md`

## Citation

The paper is under review. Until proceedings metadata is available, cite as:

```bibtex
@inproceedings{ilin2026scmcertbench,
  title = {{SCM-Cert-Bench: Logistics Competency-Grounded Benchmark for LLM Agents}},
  author = {Ilin, Maksim and Pavlyuk, Dmitry},
  booktitle = {17th International Scientific Conference TRANSBALTICA 2026: Transportation Science and Technology},
  year = {2026},
  note = {Under review}
}
```

## License

Code and public repository materials are licensed under the MIT License. See `LICENSE`.
