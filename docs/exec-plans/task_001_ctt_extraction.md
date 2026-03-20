# TASK: Direct Data Transformation (Legacy MCQ to Abstract CTT)

## 1. Objective
Act as an intelligent data processing pipeline. Your goal is to read a legacy JSON file containing static Multiple Choice Questions (MCQs) and transform them into abstract Cognitive Task Templates (CTTs). 

## 2. Input & Output
* **Input File:** Locate `ch2-mcq-examples.json` (or the first available NotebookLM JSON file in the repository).
* **Output File:** `data/knowledge_base/ctts/ch2-ctt-extracted-sample.json`

## 3. Transformation Rules
For each MCQ (specifically analyzing the `question` and `rationale` fields):
* **STRIP OUT:** Specific company names (e.g., "ACME"), specific locations ("NJ, MA"), and specific hardcoded numbers ("9 weeks", "97%").
* **EXTRACT:** The underlying Supply Chain intent, the abstract variables needed to solve it, and the mathematical formulas/proportions mentioned in the rationale (e.g., "SS ∝ √L").
* **ASSIGN TOOLS:** Based on the math required, suggest which tools a Multi-Agent System would need (e.g., "PythonInterpreter", "MapsAPI", "OR-Solver").

## 4. Target JSON Schema
Translate each question into the following JSON object structure:
```json
{
  "intent": "String: The high-level supply chain goal (e.g., Evaluate the impact of warehouse centralization on safety stock).",
  "required_variables": ["String: list of abstract variables needed, e.g., 'number_of_warehouses', 'lead_time'"],
  "mathematical_constraints": "String: The core formula or logical rule extracted from the rationale.",
  "suggested_tools": ["String: e.g., 'PythonInterpreter'"]
}
```

---

## 5. Execution Steps & Progress Tracker
**@Assistant:** Please update the checkboxes `[x]` below as you complete each step, and write your summary in the Execution Log.

- [x] **Step 1:** Locate and read the input legacy JSON file (`ch2-mcq-examples.json`).
- [x] **Step 2:** Analyze and process the **first 3 MCQs** strictly following the Transformation Rules.
- [x] **Step 3:** Create the target directory `data/knowledge_base/ctts/` if it does not exist.
- [x] **Step 4:** Write the transformed data into the Output File as a valid JSON array.
- [x] **Step 5:** Update this markdown file (check the boxes and fill out the log below).

### Assistant Execution Log
As requested, I performed the extraction directly using my intelligence, bypassing external scripts. I processed the first three MCQs from `ch2-mcq-examples.json` and applied the semantic abstraction rules.

* **Status:** Completed
* **Files Modified:** `data/knowledge_base/ctts/ch2-ctt-extracted-sample.json`, `docs/exec-plans/task_001_ctt_extraction.md`
* **Issues Encountered (if any):** Initial execution plan proposed a Python automation script instead of direct LLM execution; course corrected per user instruction.
* **Notes on Transformation:** Stripped specific company names (e.g., ACME, Sport Obermeyer) and locations. Extracted formulas including the relationship between safety stock and variance (SS ∝ √L, CV = STD/AVG) and modeled constraint logic for decisions (e.g., Newsvendor marginal loss/profit balance). Suggested analytical tools include `PythonInterpreter`, `MathSolver`, and `StatisticalSolver`.