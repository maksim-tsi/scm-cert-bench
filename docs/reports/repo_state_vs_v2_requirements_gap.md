# Repository State vs. v2.0 Requirements: Gap Analysis

## 1. Executive Summary
This report analyzes the gap between the current repository infrastructure (`SCM-Cert-Bench`) and the strict requirements defined in `docs/design-docs/scm-cert-bench-v2-requirements.md`. The most significant gap is the deep entrenchment of the legacy v1.0 methodology: the codebase, data assets, and execution plans (e.g., `devlog.md`, `ADR-003`) are entirely optimized for generating, standardizing, and testing static Multiple-Choice Questions (MCQs) via NotebookLM, which strictly violates the new v2.0 focus on Quantitative Multi-Criteria Optimization (QMCO) and Tool-Augmented MAS evaluation. A drastic pivot is required to shift from static MCQ storage to programmatic Cognitive Task Template (CTT) extraction and instantiation.

## 2. Asset Audit (Keep vs. Kill)

### **To Be Deprecated / Deleted (Kill)**
*   **`data/knowledge_base/cpim/raw_outputs/notebooklm/` & `data/knowledge_base/textbooks/raw_outputs/notebooklm/`:** All 258+ NotebookLM-generated JSON files and raw exports violate REQ-G1 ("Manual NotebookLM export workflows are strictly deprecated").
*   **`data/benchmark/SCM-Cert-Bench_v1.0-*.jsonl`:** The v1.0 evaluation files contain rigid MCQs that violate REQ-D2 (which mandates the new CTT schema) and Scenario A (QMCO).
*   **`scripts/migrate_kb_cpim_001_json.py`:** A dedicated script written to standardize legacy MCQ formats. It enforces a schema (`mcqs` array, `options`, `correct_answer`) that is fundamentally incompatible with REQ-D2. 
*   **Legacy CTT References:** Any prompt templates in `generation/templates/` that target `CTT-PR` (Procedural Recall) MCQs.

### **To Be Salvaged / Refactored (Keep)**
*   **`data/textbooks/` & `data/cpim/`:** These directories must be kept but remain gitignored (satisfies REQ-D1: Copyright Hygiene).
*   **`generation/llm_client.py`:** The multi-provider architecture (ADR-006) is solid. However, the `LLMTask.MCQ_GENERATION` enumerator must be removed/refactored, and the Gemini invocation should be updated to strictly enforce JSON schema extraction (`response_mime_type="application/json"`).
*   **`scripts/mistral_ocr.py`:** Useful for ingesting raw academic PDFs/images into Markdown before feeding them into the programmatic extraction pipeline (REQ-G1).
*   **`generation/pipeline.py` & `evaluation/harness.py`:** Currently empty stubs. Should be repurposed for the new v2 benchmark synthesis and evaluation logic.

## 3. Schema Proposal: The New `CTT` Object
To satisfy REQ-D2 (CTT Schema) and Scenario A (QMCO Tool-Use evaluation), the extracted knowledge must adhere to the following JSON Schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "intent": {
      "type": "string",
      "description": "The high-level goal or business logic of the task."
    },
    "required_variables": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Variables required to complete the task (e.g., EU Port Data, Inventory Levels)."
    },
    "mathematical_constraints": {
      "type": "string",
      "description": "Formulas or logic the agent must respect (e.g., 'Total Cost ≤ Budget')."
    },
    "suggested_tools": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Tools the agent should invoke (e.g., 'PythonInterpreter', 'MapsAPI')."
    },
    "condition": {
      "type": "string",
      "enum": ["standard", "contradiction_injected", "distractor_injected"],
      "description": "Evaluates adversarial robustness (REQ-E1/Scenario C)."
    },
    "expected_api_calls": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Expected tools invoked during Execution Trace."
    }
  },
  "required": [
    "intent",
    "required_variables",
    "mathematical_constraints",
    "suggested_tools"
  ]
}
```

## 4. Documentation Cleanup
The following documentation must be marked as **DEPRECATED** as it details obsolete plans violating v2.0 methodology:
*   **`docs/design-docs/adr/003-textbook-mcq-generation.md`:** This ADR explicitly advocates for a hybrid NotebookLM MCQ parsing approach, which violates REQ-G1.
*   **`docs/exec-plans/devlog.md`:** The entire tracking of 258+ MCQs ("Phase A Gold Standard Generation") and the "Phase B Scalable Production" plan to generate more MCQs are completely obsolete. The document should be archived or appended with a massive v2.0 disclaimer.
*   **`docs/reports/2025-11-07-notebooklm-mcq-generation-analysis.md`:** (Referenced in `devlog.md`). The detailed analysis of MCQ distributions is no longer relevant to the project tracking.

## 5. Action Plan (Immediate Coding Tasks)
To implement REQ-G1 (Programmatic CTT Extraction Pipeline), the following three tasks should be executed first:

1.  **Task 1: Build the Structured Extraction Script (`generation/extract_ctts.py`)**
    *   *Action:* Create the script that reads raw markdown files (`data/textbooks/`) programmatically, chunks them, and sends them to `Gemini 1.5 Pro`.
    *   *Requirement Mapping:* Fulfills REQ-G1 by completely replacing the manual NotebookLM export workflow.
2.  **Task 2: Refactor `generation/llm_client.py` for Strict JSON Responses**
    *   *Action:* Update the `GeminiClient#generate()` function to accept Pydantic models or JSON Schema definitions (setting `response_mime_type="application/json"`). Replace the `MCQ_GENERATION` task enum with `CTT_EXTRACTION`.
    *   *Requirement Mapping:* Provides the programmatic SDK backbone for REQ-G1 and REQ-D2.
3.  **Task 3: Delete & Prune Legacy Scripts and Logs**
    *   *Action:* Explicitly delete `scripts/migrate_kb_cpim_001_json.py`. Run a cleanup to deprecate the specified ADRs and archive the NotebookLM outputs from `data/knowledge_base/` so the new pipeline operates in a clean namespace.
    *   *Requirement Mapping:* Purges REQ-G1 violators from the codebase and enforces the v2.0 direction.
