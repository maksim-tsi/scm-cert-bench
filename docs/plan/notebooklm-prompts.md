# NotebookLM Prompt Suite for Phase A MCQ Generation

**Status:** Active  
**Date Created:** 2025-11-01  
**Related ADR:** [ADR-003: Hybrid Strategy for Textbook-Grounded MCQs](../adr/003-textbook-mcq-generation.md)  
**Phase:** Stage 1 - Phase A (Pilot & Example Generation)

---

## Overview

This document contains the structured prompt suite used in **Phase A** of our hybrid MCQ generation strategy. These prompts are designed for use with **Google NotebookLM** to generate high-quality, textbook-grounded multiple-choice questions that serve as gold-standard examples for Phase B's scalable production pipeline.

### Purpose

The prompts are structured to elicit different types of questions that map directly to our **Cognitive Task Templates (CTTs)**, ensuring that the examples we generate are diverse and cover the full spectrum of required competencies for the SCM-Cert-Bench.

### Target Output

From these prompts, we generate a curated set of **15-20 high-quality MCQs** per textbook that will populate `few_shot_examples.json` for use in Phase B's custom Python script with commercial LLM APIs.

---

## Prompt Suite

### Prerequisites

1. Upload the full textbook markdown file (e.g., `managing-quality-integrating-scm.md`) to NotebookLM
2. Select a representative chapter rich in distinct concepts (recommended: Chapter 2 "Quality Theory" or Chapter 10 "Quality Tools")
3. Apply each prompt in sequence to build a diverse question pool

---

### Prompt 1: The "Direct Question" (for PR and DR)

**Target CTTs:** Procedural Recall (PR), Diagnostic Reasoning (DR)  
**Output:** 5 questions per chapter

```
Act as an expert exam designer for the ASCM CPIM certification. Based *only* on the content of the uploaded textbook, generate **5** challenging multiple-choice questions from **Chapter [Insert Chapter Number]**.

**For each question, you must provide:**
1. The question itself.
2. Four plausible options (A, B, C, D).
3. The letter of the correct answer.
4. A brief rationale explaining *why* the answer is correct, citing the specific concept from the text.

Ensure the questions test for understanding of key theories, tools, or processes, not just simple definitions.
```

**Design Notes:**
- Tests foundational knowledge and comprehension
- Focuses on "understanding why" rather than memorization
- Requires citation to specific textbook concepts for grounding validation

---

### Prompt 2: The "Scenario-Based" Prompt (for MCO)

**Target CTT:** Multi-Criteria Optimization (MCO)  
**Output:** 5 questions per chapter

```
Now, act as a senior quality manager creating a training assessment. Based *only* on the content of **Chapter [Insert Chapter Number]**, create **5 scenario-based** multiple-choice questions.

**Each scenario should:**
1. Briefly describe a realistic supply chain or operational problem.
2. Ask the user to select the **most appropriate** tool, theory, or course of action from four plausible options, based on the principles discussed in the chapter.
3. The correct answer should require evaluating a trade-off (e.g., cost vs. quality, speed vs. accuracy).

**For each question, provide:** the question, four options, the correct answer letter, and a rationale.
```

**Design Notes:**
- Tests application of knowledge to realistic scenarios
- Requires trade-off evaluation (core MCO skill)
- Options must be contextually plausible to test true decision-making ability

---

### Prompt 3: The "Misconception" Prompt (for DR)

**Target CTT:** Diagnostic Reasoning (DR)  
**Output:** 5 questions per chapter

```
Let's create some diagnostic questions. Based *only* on the content of **Chapter [Insert Chapter Number]**, generate **5** multiple-choice questions where the incorrect options represent common misconceptions about the topics.

For example, an incorrect option for a question about Deming's philosophy might suggest that "mass inspection is the best way to improve quality."

**For each question, provide:** the question, four options (where the distractors are common errors in thinking), the correct answer letter, and a rationale that not only explains the correct answer but also briefly clarifies why one of the distractors is a common misconception.
```

**Design Notes:**
- Advanced diagnostic testing through misconception identification
- Distractors are pedagogically valuable (represent real misunderstandings)
- Rationales provide teaching moments by explaining why misconceptions are wrong

---

### Prompt 4: The "Quantitative Application" Prompt (for QANA)

**Target CTT:** Quantitative Analysis (QANA)  
**Output:** 5 questions per chapter  
**Applicable Chapters:** 11 (Variables Control Charts), 12 (Attributes Control Charts), 13 (Process Capability)

```
Act as a university professor writing an exam for a statistical quality control course. Based *only* on the formulas and methods described in **Chapter [Insert Chapter Number]**, generate **5 quantitative** multiple-choice questions.

**Each question should:**
1. Provide a small, clear dataset or a set of parameters (e.g., process mean, standard deviation, specification limits).
2. Ask the user to calculate a specific metric (e.g., control limits for an X-bar chart, process capability index Cpk).
3. Provide four numerical options, one of which is the correct result of the calculation.

**For each question, provide:** the problem statement, four options, the correct answer letter, and a rationale showing the step-by-step calculation.
```

**Design Notes:**
- Tests computational competency with realistic data
- Requires step-by-step calculation in rationale for validation
- Only applicable to technical/statistical chapters

---

## Execution Workflow

### Recommended Process

1. **Select First Chapter:** Start with Chapter 2 ("Quality Theory")
   - Run Prompts 1, 2, and 3
   - Expected output: ~15 questions

2. **Select Second Chapter:** Choose Chapter 10 ("Quality Tools")
   - Run Prompts 1, 2, and 3
   - Expected output: ~15 questions

3. **Select Technical Chapter (Optional):** Choose Chapter 11 or 12
   - Run Prompt 4
   - Expected output: ~5 quantitative questions

4. **Curate:** Review all generated questions (~30-35 total)
   - Verify textbook grounding (all facts cited correctly)
   - Check answer correctness
   - Assess distractor plausibility
   - Ensure CTT diversity
   - Select best 15-20 questions

5. **Format:** Convert curated questions to `few_shot_examples.json` schema

### Quality Criteria for Selection

Questions must meet ALL criteria:
- ✅ **Perfect Grounding:** Every fact traceable to specific textbook passage
- ✅ **Clear Rationale:** Explanation cites exact concept from text
- ✅ **Plausible Distractors:** Wrong options are contextually reasonable
- ✅ **CTT Alignment:** Question clearly maps to one primary CTT
- ✅ **CPIM-Level Difficulty:** Appropriate for professional certification

---

## Output Specifications

### Expected Results per Textbook

| Textbook | Chapters Used | Questions Generated | Questions Curated | CTT Coverage |
|----------|---------------|---------------------|-------------------|--------------|
| KB-BOOK-003 | Ch. 3, 9, 11, 12 | 45 | 30 | PR, DR, QOPT, QDES, QMCO, QEVAL, QANA |
| KB-BOOK-001 | TBD | ~30 | ~15-20 | TBD |
| KB-BOOK-002 | TBD | ~30 | ~15-20 | TBD |

### File Outputs

Generated questions are stored in:
```
data/knowledge_base/textbooks/raw_outputs/notebooklm/KB-BOOK-XXX/
├── mcq-examples.json            # Chapter 1 MCQs
├── chN-mcq-examples.json        # Additional chapter MCQs
└── SESSION-COMPLETE.md          # Session documentation
```

Curated examples are compiled into:
```
generation/templates/
└── few_shot_examples.json       # Gold standard examples for Phase B
```

---

## Usage Notes

### When to Use These Prompts

- ✅ Phase A: Generating gold-standard examples from new textbooks
- ✅ Quality validation: Creating reference set for Phase B output comparison
- ✅ Expanding few-shot library: Adding domain-specific examples

### When NOT to Use These Prompts

- ❌ Phase B: Use custom Python script with LLM API instead
- ❌ Large-scale generation: NotebookLM is for pilot/examples only
- ❌ Non-textbook sources: Prompts assume structured textbook input

### Customization

To adapt prompts for different textbooks:
1. Replace "[Insert Chapter Number]" with actual chapter number
2. Adjust context in Prompt 2 (e.g., "quality manager" → "logistics coordinator" for different domain)
3. Modify example misconceptions in Prompt 3 based on textbook content
4. Ensure Prompt 4 is only used for quantitative/technical chapters

---

## Validation Checklist

After generating questions, verify:

- [ ] All facts cited are verbatim from textbook
- [ ] Correct answers are unambiguously correct per textbook
- [ ] Distractors are plausible but clearly incorrect
- [ ] Rationales explain both correct answer and why distractors are wrong
- [ ] Questions span difficulty levels (basic to advanced)
- [ ] CTT distribution is balanced across question set
- [ ] No questions require external knowledge beyond textbook

---

## Integration with Phase B

The curated questions from Phase A serve as:
1. **Few-shot examples** for Phase B LLM prompts
2. **Quality benchmarks** for evaluating Phase B outputs
3. **Schema templates** for structured MCQ format
4. **Grounding exemplars** showing proper citation style

Phase B scripts will use these examples to maintain the same quality level while scaling to full textbook coverage.

---

## KB-BOOK-002 Specialized Prompts (Manufacturing Planning and Control)

**Target Textbook:** Jacobs et al. (2011) - Manufacturing Planning and Control for Supply Chain Management  
**Focus:** Quantitative and procedural aspects of MPC systems  
**Key Topics:** MRP, MPS, Capacity Planning, BOM structures  
**Target CTTs:** QOPT, QANA, QMCO (heavy quantitative focus)

### Overview

This textbook is the bedrock of traditional MPC systems and central to the CPIM certification. These prompts are tailored to extract calculation-based questions essential for testing quantitative optimization and analysis competencies.

### Recommended Chapters

**Primary Chapters:**
- Material Requirements Planning (MRP)
- Master Production Scheduling (MPS)
- Capacity Planning

**Rationale:** These chapters are rich in calculations, procedures, and trade-off decisions that align with QOPT, QANA, and QMCO templates.

---

### Prompt 1: The "Procedural Calculation" Prompt (for QOPT & QANA)

**Target CTTs:** Quantitative Optimization (QOPT), Quantitative Analysis (QANA)  
**Output:** 5 questions per chapter

```
Act as an APICS CPIM exam developer. Based *only* on the formulas and procedures in the uploaded textbook, generate **5** quantitative, multiple-choice questions from the chapter on **[Insert Chapter Name, e.g., Material Requirements Planning]**.

**Each question must:**
1. Provide a clear data table, such as an MRP grid, a Bill of Materials (BOM), or an inventory status file with parameters like 'On-hand balance', 'Lead Time', and 'Lot Size'.
2. Ask the user to calculate a specific value (e.g., 'Planned Order Release quantity and timing', 'Projected Available Balance for period 3', 'Available-to-Promise (ATP) for period 2').
3. Provide four plausible numerical options, with only one being correct.

**For each question, provide:** the full problem setup, four options, the correct answer letter, and a detailed rationale showing the step-by-step calculation using the MRP logic.
```

**Design Notes:**
- Tests computational competency with MPC-specific calculations
- Requires tabular data presentation (MRP grids, BOMs)
- Step-by-step rationale validates correct calculation methodology
- Numerical distractors should represent common calculation errors

---

### Prompt 2: The "Trade-Off Scenario" Prompt (for QMCO)

**Target CTT:** Quantitative Multi-Criteria Optimization (QMCO)  
**Output:** 5 questions per chapter

```
Now, act as a senior production planner creating a training module. Based *only* on the principles in the chapter on **[Insert Chapter Name, e.g., Master Production Scheduling]**, create **5 scenario-based** multiple-choice questions.

**Each scenario should:**
1. Describe a common manufacturing challenge (e.g., a sudden increase in demand for a key product, a capacity constraint at a work center, a change in a customer order inside the planning time fence).
2. Ask the user to identify the **most appropriate action** or the **most likely impact** on the production plan, based on the MPC framework.
3. The correct answer should require evaluating a trade-off (e.g., overtime cost vs. customer service, inventory holding cost vs. production stability).

**For each question, provide:** the scenario, four plausible options, the correct answer letter, and a rationale explaining the trade-off.
```

**Design Notes:**
- Tests decision-making under MPC constraints
- Scenarios must reflect realistic manufacturing situations
- Trade-offs should be explicit (cost vs. service, stability vs. flexibility)
- Options must be contextually plausible but distinctly different outcomes

---

### Prompt 3: The "System Logic" Prompt (for DR & PR)

**Target CTTs:** Diagnostic Reasoning (DR), Procedural Recall (PR)  
**Output:** 5 questions per chapter

```
Let's create some questions about system logic. Based *only* on the definitions and concepts in the chapter on **[Insert Chapter Name, e.g., Capacity Planning]**, generate **5** multiple-choice questions.

**Each question should test the understanding of a key MPC concept, such as:**
- The difference between 'Rough-Cut Capacity Planning (RCCP)' and 'Capacity Requirements Planning (CRP)'.
- The role of a 'planning time fence' in stabilizing the MPS.
- The purpose of 'safety stock' vs. 'safety lead time'.

**For each question, provide:** the question, four distinct options, the correct answer letter, and a clear rationale based on the textbook's definitions.
```

**Design Notes:**
- Tests understanding of MPC terminology and system architecture
- Focuses on definitional clarity and conceptual distinctions
- Distractors should represent common conceptual confusions
- Rationales must cite specific textbook definitions

---

### Execution Workflow for KB-BOOK-002

1. **Upload Full Textbook:** Load `manufacturing-planning.md` to NotebookLM

2. **Session 1 - MRP Chapter:**
   - Run Prompts 1, 2, and 3 on the MRP chapter
   - Expected output: ~15 questions (5 QOPT/QANA, 5 QMCO, 5 DR/PR)

3. **Session 2 - MPS Chapter:**
   - Run Prompts 1, 2, and 3 on the MPS chapter
   - Expected output: ~15 questions

4. **Session 3 (Optional) - Capacity Planning:**
   - Run Prompts 1, 2, and 3 on Capacity Planning chapter
   - Expected output: ~15 questions

5. **Curation:**
   - Review all ~30-45 questions
   - Select best 15-20 that demonstrate:
     - Perfect calculation accuracy
     - Clear tabular data presentation
     - Realistic manufacturing scenarios
     - CPIM-appropriate difficulty
   - Ensure heavy representation of QOPT, QANA, and QMCO templates

6. **Format:** Convert to `mcq-examples.json` schema and store in:
   ```
   data/knowledge_base/textbooks/raw_outputs/notebooklm/KB-BOOK-002/
   ```

### Expected CTT Distribution for KB-BOOK-002

| CTT | Expected Count | Percentage |
|-----|----------------|------------|
| QOPT | 4-6 | 25-30% |
| QANA | 3-5 | 15-25% |
| QMCO | 4-6 | 25-30% |
| DR | 2-3 | 10-15% |
| PR | 2-3 | 10-15% |

**Rationale:** This distribution reflects the quantitative nature of MPC systems while maintaining coverage of conceptual/diagnostic competencies.

---

## Related Documentation

- **ADR-003:** [Hybrid Strategy for Generating Textbook-Grounded MCQs](../adr/003-textbook-mcq-generation.md)
- **Pipeline Overview:** [Three-Stage Generation Pipeline](./three-stage-generation-pipeline.md)
- **Session Logs:** `data/knowledge_base/textbooks/raw_outputs/notebooklm/KB-BOOK-003/SESSION-COMPLETE.md`

---

## Revision History

| Date | Version | Changes | Author |
|------|---------|---------|--------|
| 2025-11-01 | 1.0 | Initial prompt suite documentation | Maksim Ilin |
| 2025-11-01 | 1.1 | Added KB-BOOK-002 specialized prompts for MPC textbook | Maksim Ilin |

---

**Note:** This prompt suite represents the operationalization of ADR-003's Phase A strategy. It is a core methodological asset that ensures reproducibility and quality consistency across all textbook-based MCQ generation efforts.
