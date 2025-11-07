# The SCM-Cert-Bench

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Paper: [Link to be added]](https://img.shields.io/badge/Paper-Link%20to%20be%20added-b31b1b.svg)](https://example.com)
[![Dataset: [Link to be added]](https://img.shields.io/badge/Dataset-Link%20to%20be%20added-blue.svg)](./data/benchmark/)

**The SCM-Cert-Bench is a hybrid, standards-based benchmark for evaluating the robustness and capability of agentic AI in Supply Chain Management.**

This repository contains the official dataset, generation pipeline, and evaluation scripts for the `SCM-Cert-Bench` project, as described in our forthcoming paper:

> Ilin, M., & Pavlyuk, D. (2025). *The SCM-Cert-Bench: A Hybrid, Standards-Based Benchmark for Evaluating the Robustness and Capability of Agentic AI in Logistics*. [Conference Proceedings to be added].

## 1. Overview

The evaluation of agentic AI in high-stakes domains like SCM is hampered by a lack of benchmarks that test for robustness and complex, tool-augmented reasoning. `SCM-Cert-Bench` addresses this gap with a novel, hybrid benchmark of 150 question-answer pairs.

Its key features are:
1.  **Grounded in Professional Competencies:** Questions are programmatically generated from Cognitive Task Templates (CTTs) derived from the official **ASCM CPIM** certification body of knowledge.
2.  **Hybrid Knowledge Foundation:** The benchmark is grounded in a hybrid knowledge base, combining static textbook knowledge with live, web-extracted data on global logistics infrastructure.
3.  **Tests True Agentic Capability:** Includes tasks designed to be intractable for LLMs alone, requiring the agent to use external tools (e.g., Python Interpreter, Maps API) to solve quantitative optimization problems.

### Current Development Status

**Stage 1: Gold Standard MCQ Generation (Phase A) - In Progress (~85% complete)**

| Knowledge Source | Status | Sections Complete | Questions Generated |
|-----------------|--------|-------------------|---------------------|
| KB-CPIM-001 (Part 1: BSCM) | 🟢 Partial | 4 of 10 (C, D, E, G) | ~30 questions |
| KB-CPIM-002 (Part 2 Book 1: SMR/MPR) | 🟡 In Progress | 3 of 12 (B, F, G), 1 pending (H) | 25 questions (18 target) |
| KB-CPIM-003 (Part 2 Book 2: DSP/ECO) | ⏳ Pending | 0 of 9 | 0 questions |
| KB-BOOK-001 (Designing & Managing SC) | ✅ Complete | Multiple chapters | ~15 questions |
| KB-BOOK-002 (Manufacturing Planning) | ✅ Complete | Chapters 2, 6 | ~30 questions |
| KB-BOOK-003 (Managing Quality) | ✅ Complete | Chapters 3, 7, 9, 11 | ~15 questions |
| **Total** | **~45% Complete** | **Multiple sources** | **~115 questions** |

**Next Milestone:** Complete KB-CPIM-002 Section H and begin KB-CPIM-003 processing.

## 2. The Benchmark Dataset

The full benchmark dataset can be found in the `/data/benchmark` directory. It is provided in `.jsonl` format.

The primary file is `SCM-Cert-Bench_v1.0-Hybrid.jsonl`. Each line is a JSON object with the following structure:

```json
{
  "question_id": "QMCO-001",
  "question_text": "A shipment of 25 tonnes must be moved from Gdansk, Poland (PLGDN) to Barcelona, Spain (ESBCN)...",
  "cognitive_template": "QMCO",
  "grounding_facts": [
    {"fact_id": "KB-0123", "text": "Rail Transport Cost: €1500 base + €0.85/km"},
    ...
  ],
  "ground_truth_answer": "The most cost-effective option is Rail Transport with a total cost of €3582.50.",
  "ground_truth_reasoning": "1. Decompose the problem into two scenarios: Rail and Road...\n2. Query Maps API for rail route...\n3. Calculate rail cost...\n..."
}
```
Adversarial variants of the benchmark used for robustness testing (`-Distractor.jsonl` and `-Contradiction.jsonl`) are also provided.

A full **Datasheet for `SCM-Cert-Bench`** is available [here](./Datasheet_for_SCM-Cert-Bench.md).

## 3. Repository Structure

```
.
├── data/
│   ├── benchmark/            # The final benchmark files (JSONL)
│   └── knowledge_base/       # The static and live KBs used for generation
├── generation/
│   ├── pipeline.py           # The script for generating the benchmark
│   ├── templates/            # Definitions for the CTTs
│   └── shacl/                # SHACL shapes for validation
├── evaluation/
│   ├── harness.py            # The script to run evaluation experiments
│   └── llm_as_judge/         # Prompts and calibration data for the LLM judge
├── tests/                    # Unit tests
├── scripts/                  # Utility scripts
└── README.md                 # This file
```

**See [PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md) for detailed documentation of the repository structure.**

## 4. Architecture & Design Decisions

The SCM-Cert-Bench follows a phased development approach, balancing rapid prototyping with robust architecture:

### Knowledge Base Architecture

**Current Phase (Prototype):** The knowledge base uses simple JSONL flat files for rapid iteration and validation:
- `data/knowledge_base/static_kb.jsonl` - Curated facts from textbooks and ASCM CPIM materials
- `data/knowledge_base/live_kb.jsonl` - Dynamic data from web sources and APIs

**Future Phase (MVP):** The knowledge base will migrate to a multi-modal Persistent Knowledge Layer:
- **PostgreSQL** for structured tabular data (ports, terminals, routes)
- **Neo4j** for graph-based relational data (entity relationships, network topology)
- **Qdrant** for vectorized semantic data (textbook embeddings, document search)

This phased approach enables quick validation of the benchmark concept while preserving a clear path to production-grade infrastructure.

### Development vs. Public Release

⚠️ **Important Note for Repository Users:**

This is the **development repository** used during research and contains copyrighted textbook materials in `data/knowledge_base/textbooks/`. These materials are included temporarily to enable:
- Team collaboration and knowledge extraction validation
- Reproducibility of the research process
- Quality assurance of generated benchmark questions

**Before academic publication**, a sanitized version of this repository will be released that:
- ✅ Contains the full benchmark dataset (`data/benchmark/`)
- ✅ Includes the generation pipeline and evaluation harness
- ✅ Preserves extracted knowledge base facts (derivative work)
- ❌ Excludes copyrighted textbook source materials
- ❌ Excludes raw outputs from knowledge extraction
- ❌ Excludes any training data that could contaminate the benchmark

This approach ensures **academic integrity** (preventing benchmark hacking) and **copyright compliance** while maintaining **research reproducibility** during development. See **[ADR-004](./docs/adr/004-textbook-version-control-strategy.md)** for full details.

### Key Architectural Decisions

For detailed rationale and technical specifications, see our Architecture Decision Records (ADRs):

- **[ADR-001](./docs/adr/001-persistent-knowledge-layer.md)**: Multi-Modal Persistent Knowledge Layer - Defines the target architecture for the knowledge base using PostgreSQL, Neo4j, and Qdrant
- **[ADR-002](./docs/adr/002-phased-kb-implementation.md)**: Phased Implementation Strategy - Establishes the JSONL prototype → persistent layer migration path
- **[ADR-003](./docs/adr/003-textbook-mcq-generation.md)**: Hybrid Strategy for Generating Textbook-Grounded MCQs - Documents the two-phase approach for Stage 1 knowledge extraction
- **[ADR-004](./docs/adr/004-textbook-version-control-strategy.md)**: Textbook Version Control and Pre-Publication Data Sanitization Strategy - Explains the two-repository strategy for development vs. publication
- **[ADR-005](./docs/adr/005-llm-provider-architecture.md)**: LLM Provider Architecture (DEPRECATED) - Historical record of AgentRouter evaluation and deprecation
- **[ADR-006](./docs/adr/006-free-tier-llm-strategy.md)**: Free-Tier Multi-Provider LLM Strategy - Documents the production strategy using Gemini, Groq, and Mistral with intelligent routing and rate limit handling

Additional documentation can be found in [`docs/`](./docs/):
- `/docs/adr/` - Architecture Decision Records
- `/docs/plan/` - Project plans and roadmaps
- `/docs/report/` - Research reports and analysis

## 5. Getting Started

### Prerequisites
- Python 3.13+
- API keys for LLM providers (see Configuration section)
- Key libraries: google-genai, mistralai, groq, pytest, python-dotenv

### Configuration

The project uses multiple free-tier LLM providers for cost-effective operation:
- **Google Gemini 2.5 Flash** (primary) - For question generation and knowledge extraction
- **Groq** (Llama-3.1-8b) - For fast evaluation and development
- **Mistral AI** (fallback) - For additional capacity

You'll need to obtain free API keys from:
1. [Google AI Studio](https://ai.google.dev/) - Gemini API key
2. [Groq Console](https://console.groq.com/) - Groq API key
3. [Mistral Console](https://console.mistral.ai/) - Mistral API key

See **[ADR-006](./docs/adr/006-free-tier-llm-strategy.md)** for the complete multi-provider strategy and rate limit handling.

### Installation

1. Clone the repository:
```bash
git clone https://github.com/maksim-tsi/scm-cert-bench.git
cd scm-cert-bench
```

2. Create and activate a virtual environment with Python 3.13:
```bash
# Create virtual environment
python3.13 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure API keys:
```bash
# Copy the environment template
cp .env.example .env

# Edit .env and add your API keys:
# GOOGLE_API_KEY=your_gemini_key_here
# GROQ_API_KEY=your_groq_key_here
# MISTRAL_API_KEY=your_mistral_key_here
```

5. Test your setup:
```bash
# Run provider connectivity tests
python scripts/test_all_providers.py

# Run LLM client tests
python scripts/test_llm_client.py
```

### Running the Evaluation
To evaluate your own agent using the benchmark, you can adapt the script in `evaluation/harness.py`.

## 6. Citation

If you use `SCM-Cert-Bench` in your research, please cite our paper:

```bibtex
@inproceedings{ilin2025scmcertbench,
  title={{The SCM-Cert-Bench: A Hybrid, Standards-Based Benchmark for Evaluating the Robustness and Capability of Agentic AI in Logistics}},
  author={Ilin, Maksim and Pavlyuk, Dmitry},
  booktitle={[To be determined]},
  year={2025}
}
```

## 7. License
This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.
