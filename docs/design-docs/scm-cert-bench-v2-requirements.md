# SCM-Cert-Bench v2.0: Architecture, User Scenarios, and System Requirements

## 1. Executive Summary
This document outlines the methodological pivot from a static, MCQ-based benchmark (v1.0) to an adversarial, tool-augmented evaluation framework for Multi-Agent Systems (v2.0). The legacy pipeline (extracting MCQs via NotebookLM) is officially DEPRECATED. The new architecture is based on the extraction of abstract Cognitive Task Templates (CTTs) and the evaluation of the "Agent Skills Continuum."

## 2. Core User Scenarios (The "Why")

### Scenario A: Evaluating Tool-Augmented MAS (QMCO Tasks)
**Context:** Current LLMs hallucinate logistics math.
**Scenario:** Instead of asking the agent a multiple-choice question, the benchmark presents a Quantitative Multi-Criteria Optimization (QMCO) problem. The agent must synthesize a plan by actively invoking external tools (e.g., Python Interpreter, MapsAPI, OR-solvers) via the Model Context Protocol (MCP). 
**Requirement Implication:** The benchmark data schema must support Tool-Use evaluation (tracking `expected_tools`, `required_variables`, and `expected_api_calls` rather than just `correct_option: A`).

### Scenario B: The Agent Skills Continuum & Data Isolation
**Context:** Training an agent on the exact test benchmark causes "Data Contamination".
**Scenario:** We extract abstract business logic (CTTs) from CPIM textbooks. We use these CTTs to generate a `Dev-Bench` (using synthetic/US data) where the agent refines its "Micro-Skills" (tool SOPs). Finally, we evaluate the agent on the unseen `SCM-Cert-Bench` (using live EU port data).
**Requirement Implication:** The generation pipeline must separate the abstraction (CTT) from the instantiation (Data Points). We need programmatic extraction of CTTs into a strict JSON schema.

### Scenario C: Adversarial Robustness & Safe Refusal
**Context:** Real-world logistics data is noisy and contradictory.
**Scenario:** The benchmark injects "Poisoned RAG" distractors (e.g., a fake port strike) into the context. If the data is mathematically contradictory, the MAS must invoke a `Terminal Infeasibility Check` and safely refuse to plan, rather than hallucinating an answer.
**Requirement Implication:** The benchmark schema must track adversarial conditions (e.g., `condition: contradiction_injected`) to evaluate if the agent correctly identified the impossibility of the task.

## 3. System Requirements (The "What")

### 3.1 Data Layer Requirements
* **REQ-D1 (Copyright Hygiene):** No copyrighted text (CPIM, textbooks) may be tracked in git. They must reside in gitignored `data/textbooks/` and `data/cpim/` directories.
* **REQ-D2 (CTT Schema):** Extracted knowledge must be stored as JSON objects containing at minimum: `intent`, `required_variables` (array), `mathematical_constraints` (string), and `suggested_tools` (array). Legacy MCQ JSON formats are obsolete.
* **REQ-D3 (Live Data):** The system must support integrating `.csv` or `.json` files of real-world logistics hubs (e.g., EU Terminals) to instantiate CTTs.

### 3.2 Generation Pipeline Requirements
* **REQ-G1 (Programmatic Extraction):** The pipeline must programmatically chunk Markdown files (`source/*.md`) and send them to the Gemini 1.5 Pro API using `response_mime_type="application/json"` to extract CTTs. Manual NotebookLM export workflows are strictly deprecated.
* **REQ-G2 (Benchmark Synthesis):** The generator must combine a CTT + Live Data + Adversarial Condition into a final `SCM-Cert-Bench.jsonl` item.

### 3.3 Evaluation / Output Requirements
* **REQ-E1 (Execution Traces):** The benchmark output format must evaluate "Execution Reward" (did the agent use the right tools?) and "Safe Refusal Rate" (did the agent stop when facing a contradiction?).