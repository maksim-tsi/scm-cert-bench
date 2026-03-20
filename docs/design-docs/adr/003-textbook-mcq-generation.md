# **ADR-003: Hybrid Strategy for Generating Textbook-Grounded MCQs (Stage 1: Domain Knowledge Testing)**

*   **Status:** Accepted
*   **Date:** 2025-09-27
*   **Deciders:** Maksim Ilin, Dmitry Pavlyuk
*   **Last Updated:** 2025-11-01

> **Note**: This ADR describes **Stage 1** of a three-stage benchmark generation pipeline. Stage 1 focuses on extracting domain knowledge facts and generating MCQs from textbooks to populate the Static KB. Stages 2 (Real-World Data Collection) and 3 (Complex Cognitive Task Generation) will build upon this foundation.

---
## **1. Context**

The generation of the `SCM-Cert-Bench` follows a three-stage pipeline aligned with our evaluation objectives:

**Stage 1 (This ADR):** Generate textbook-grounded multiple-choice questions (MCQs) and extract domain knowledge facts to populate the Static KB. These test **domain expertise and procedural recall**.

**Stage 2:** Collect real-world logistics data (ports, terminals, routes) via Parallel Platform API to populate the Live KB. This enables **information retrieval testing**.

**Stage 3:** Generate complex cognitive tasks (QMCO, QOPT, QANA) that require multi-step reasoning, tool usage, and synthesis of both static and dynamic knowledge. This tests **complex problem-solving**.

This ADR addresses Stage 1: creating high-quality, textbook-grounded MCQs and knowledge base facts. A preliminary research report ("Comparative Analysis of Three Approaches...") evaluated three potential methods for this task:

1.  **Google AI Studio:** An interactive UI with some automation features but significant usage limits.
2.  **Google NotebookLM:** An interactive UI specifically designed for source-grounded reasoning, offering excellent fidelity but no programmatic automation.
3.  **Custom Python Script with LLM API:** A fully programmatic, scalable, and reproducible approach that places the burden of ensuring source-grounding on the developer.

The core challenge is to select a method that balances **scalability and reproducibility** (essential for academic rigor) with the **quality and factual grounding** of the generated questions (essential for the benchmark's validity).

---
## **2. Decision**

We have decided to adopt a **hybrid, two-phase strategy** that combines the strengths of Approach 2 and Approach 3 for **Stage 1 (Textbook Knowledge Extraction)**:

*   **Phase A (Pilot & Example Generation):** We will use **Google NotebookLM** to:
    1. Generate a small, "gold standard" set of 15-20 high-quality, perfectly-grounded MCQs from a single representative textbook chapter
    2. Extract structured knowledge facts with proper citations
    3. Create examples that will serve as few-shot prompts for Phase B

*   **Phase B (Scalable Production):** We will use a **Custom Python Script with a commercial LLM API** (e.g., Gemini 2.5 Pro or Claude 3.5 Sonnet) to:
    1. Extract domain knowledge facts from all textbook chapters
    2. Generate MCQs for Procedural Recall (PR) and basic Diagnostic Reasoning (DR) CTTs
    3. Populate `data/knowledge_base/static_kb.jsonl` with structured facts
    4. Create initial benchmark questions for domain knowledge testing

**Scope of Stage 1 Output:**
- 50-75 textbook-grounded MCQs testing ASCM CPIM concepts
- 200-300 structured knowledge base facts in `static_kb.jsonl`
- Foundation for Stage 3 complex cognitive task generation

**Integration with Later Stages:**
- Stage 2 will add real-world data to `live_kb.jsonl` (independent of this process)
- Stage 3 will use both Static KB and Live KB to generate complex QMCO/QOPT/QANA questions requiring tool usage

---
## **3. Rationale & Consequences**

**Rationale:**
*   **Mitigates Primary Risk:** The main weakness of a fully scripted approach (Approach 3) is the risk of the LLM hallucinating or generating questions that are not strictly grounded in the provided context. By using NotebookLM's superior grounding capability to create our few-shot examples, we are effectively "teaching" our scalable script how to perform the task correctly, significantly reducing this risk.
*   **Achieves Stage 1 Objectives:** This hybrid strategy meets all requirements for domain knowledge extraction:
    *   **Quality & Grounding:** Ensured by the high-fidelity examples from NotebookLM.
    *   **Scalability & Automation:** Achieved through the custom script's ability to use batch APIs and run programmatically.
    *   **Reproducibility:** The final generation process is fully encapsulated in a version-controlled Python script with a fixed set of few-shot examples, making it deterministic and reproducible.
    *   **Cost-Effectiveness:** The script will leverage features like prompt caching and batch APIs to minimize costs during the large-scale generation run.
*   **Best of Both Worlds:** This approach strategically uses the interactive, high-fidelity tool for the task it does best (quality) and the programmatic tool for the task it does best (scale).
*   **Foundation for Complex Tasks:** The structured knowledge facts extracted in Stage 1 will serve as grounding for the complex QMCO/QOPT/QANA questions generated in Stage 3, ensuring those advanced tasks are rooted in authoritative domain knowledge.

**Consequences:**
*   **Positive:** 
    - High-quality, factually grounded Static KB facts for use across all benchmark questions
    - Set of domain expertise MCQs tests foundational ASCM CPIM knowledge
    - Reproducible, auditable process strengthens methodological rigor
    - Creates foundation for Stage 3's complex cognitive tasks
    - Structured facts with citations enable traceability back to source material
*   **Negative:** 
    - Upfront effort slightly higher due to manual Phase A generation and curation
    - Stage 1 MCQs alone don't test tool usage or complex reasoning (addressed in Stage 3)
    - Requires careful version control between Static KB facts and generated MCQs
*   **Risk Mitigation:** 
    - Clear separation of concerns: Stage 1 = domain knowledge, Stage 3 = complex reasoning
    - Static KB facts are reusable across multiple question types
    - MCQs can be validated independently before proceeding to Stages 2-3

---
## **4. Implementation Plan**

The implementation will be executed in two distinct phases:

| Phase | Tool/Environment | Tasks | Deliverable |
| :--- | :--- | :--- | :--- |
| **Phase A** | **Google NotebookLM** | 1. Upload one chapter of a key SCM textbook (in PDF/Markdown).<br>2. Interactively prompt NotebookLM to generate 20-30 MCQs.<br>3. Manually review all generated questions for quality, relevance, and strict grounding.<br>4. Select the best 15-20 examples and format them as a JSON array. | `few_shot_examples.json` |
| **Phase B** | **MacBook (for development), SKZ-STG (for execution)** | 1. Develop the `pipeline.py` script locally on the MacBook.<br>2. The script will be designed to:<br>   a. Read the `few_shot_examples.json`.<br>   b. Iterate through chapters of the source textbooks.<br>   c. Construct a system prompt incorporating the few-shot examples and the context of the current chapter.<br>   d. Call the chosen LLM API (with caching/batching) to generate knowledge facts and MCQs.<br>   e. Parse and validate the JSONL responses.<br>   f. Export to `data/knowledge_base/static_kb.jsonl` and Stage 1 MCQ file.<br>3. Deploy and run the finalized script on the `skz-stg` server for the full-scale generation. | `static_kb.jsonl` + `Stage1_MCQ_Questions.jsonl` |

---
## **5. Integration with Three-Stage Pipeline**

This ADR describes **Stage 1** of the complete SCM-Cert-Bench generation pipeline. Understanding its role in the broader context:

### **Stage 1: Textbook Knowledge Extraction (This ADR)**
**Objective:** Test understanding of textbook knowledge (domain expertise)

**Approach:** Hybrid NotebookLM + Custom Script
- Extract structured knowledge facts from ASCM CPIM textbooks
- Generate 50-75 MCQs for Procedural Recall (PR) and basic Diagnostic Reasoning (DR)
- Populate `static_kb.jsonl` with 200-300 domain knowledge facts

**CTT Focus:** Procedural Recall (PR), Diagnostic Reasoning (DR) - basic level

**Output:**
- `data/knowledge_base/static_kb.jsonl` - Structured facts with citations
- `data/benchmark/Stage1_MCQ_Questions.jsonl` - Domain knowledge MCQs

**Evaluation Target:** Can the MAS recall and apply established SCM principles?

### **Stage 2: Real-World Data Collection**
**Objective:** Enable information retrieval capabilities testing

**Approach:** Parallel Platform API + Web Scraping
- Collect live logistics infrastructure data (ports, terminals, routes)
- Populate `live_kb.jsonl` with dynamic, real-world data
- Integrate UN/LOCODE, OpenStreetMap, and other authoritative sources

**CTT Focus:** Enables Stage 3 questions requiring live data lookup

**Output:**
- `data/knowledge_base/live_kb.jsonl` - Dynamic logistics data

**Evaluation Target:** Can the MAS query external data sources accurately?

### **Stage 3: Complex Cognitive Task Generation**
**Objective:** Test synthesis and complex problem-solving (multi-criteria reasoning)

**Approach:** CTT Template Instantiation with Hybrid KB
- Generate QMCO (Multi-Criteria Optimization) questions requiring tool usage
- Generate QOPT (Quantitative Optimization) questions with calculations
- Generate QANA (Quantitative Analysis) questions with data synthesis
- Combine Static KB (from Stage 1) + Live KB (from Stage 2)

**CTT Focus:** QMCO, QOPT, QANA, QDES, QEVAL - advanced level

**Output:**
- `data/benchmark/SCM-Cert-Bench_v1.0-Hybrid.jsonl` - Final 150 questions

**Evaluation Target:** Can the MAS:
- Understand complex scenarios (drawing on both static and live KB)
- Decompose problems into logical steps
- Recognize need for external tools (Python, Maps API)
- Execute tools and synthesize results into contextual answers

### **Pipeline Flow Diagram**

```
Stage 1 (ADR-003)          Stage 2                   Stage 3
─────────────────          ───────                   ───────
Textbooks                  Parallel API              Hybrid KB
    │                           │                         │
    ├─NotebookLM           ├─Web Scraping            ├─CTT Templates
    │  (Phase A)           │                         │  (QMCO/QOPT/QANA)
    │                      │                         │
    ├─Custom Script        ├─Data Validation         ├─Question Generation
    │  (Phase B)           │                         │  (pipeline.py)
    │                      │                         │
    ▼                      ▼                         ▼
static_kb.jsonl        live_kb.jsonl           SCM-Cert-Bench
+ Stage1 MCQs                                  (150 questions)
                                               + Adversarial variants
```

### **Why This Staged Approach?**

1. **Separation of Concerns:** Each stage addresses a distinct evaluation objective
2. **Incremental Validation:** Can validate domain knowledge extraction before complex task generation
3. **Reusability:** Static KB facts are used across multiple question types
4. **Flexibility:** Can iterate on Stage 1 independently of Stage 3
5. **Clear Dependencies:** Stage 3 depends on both Stage 1 (static facts) and Stage 2 (live data)

### **Timeline Integration**

Aligns with ADR-002's phased implementation:
- **Prototype Phase:** Complete Stage 1 (4 weeks) → Validate MCQ quality
- **MVP Phase:** Complete Stages 2-3 (8 weeks) → Generate full 150-question benchmark

---
## **6. References**

- **ADR-001**: Persistent Knowledge Layer Architecture (target for MVP)
- **ADR-002**: Phased KB Implementation (JSONL prototype → persistent layer)
- **Supervisor Discussion (2025-11-01)**: Three-stage pipeline framework
- **ASCM CPIM Body of Knowledge**: Source material for domain knowledge
- **Textbook Manifest**: `data/knowledge_base/textbooks/manifest.json`
- **NotebookLM Prompt Suite**: `docs/references/prompts/notebooklm-prompts.md` (Phase A operational prompts)

---
## **7. Success Criteria**

**Phase A Complete:**
- [ ] 15-20 gold standard MCQs generated via NotebookLM
- [ ] 20-30 example knowledge facts with proper citations
- [ ] Few-shot examples validated by supervisor

**Phase B Complete:**
- [ ] Custom script extracts facts from all 3 textbooks
- [ ] 200-300 structured facts in `static_kb.jsonl`
- [ ] 50-75 MCQs testing ASCM CPIM concepts
- [ ] All outputs pass SHACL validation
- [ ] Process documented and reproducible

**Stage 1 Integration:**
- [ ] Static KB facts successfully referenced by Stage 3 questions
- [ ] MCQs demonstrate adequate coverage of CTT-PR and CTT-DR
- [ ] Peer review confirms quality and grounding
- [ ] Ready to proceed to Stages 2-3
