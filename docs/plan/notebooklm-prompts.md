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

## KB-BOOK-001 Specialized Prompts (Designing and Managing the Supply Chain)

**Target Textbook:** Simchi-Levi, Kaminsky, and Simchi-Levi (2021) - Designing and Managing the Supply Chain: Concepts, Strategies, and Case Studies (4th Edition)  
**Focus:** Strategic thinking, analytical models, and complex trade-offs in supply chain design  
**Key Topics:** Inventory management, network planning, supply contracts, risk pooling, push-pull boundaries, sustainability  
**Target CTTs:** QDES (Design), QEVAL (Evaluation), QMCO (Multi-Criteria Optimization), QOPT (Optimization), QANA (Analysis)

### Overview

This textbook is a cornerstone of modern supply chain strategy, blending analytical rigor with high-level strategic concepts. It's the perfect complement to the more tactical, operations-focused *Manufacturing Planning and Control*. The prompts for this book are designed to elicit questions that test strategic thinking, understanding of complex trade-offs, and application of analytical models to business problems.

### Recommended Chapters

**Primary Strategic Chapters:**
- Chapter 2: "Inventory Management"
- Chapter 6: "Supply Chain Integration"
- Chapter 3: "Network Planning"

**Secondary Chapters:**
- Chapter 5: "The Value of Information" (Bullwhip Effect)
- Chapter 11: "Supply Chain Flexibility"
- Chapter 13: "Risk Management"

**Rationale:** These chapters contain a rich mix of analytical concepts, strategic frameworks, case studies, and trade-off scenarios ideal for QDES, QEVAL, and QMCO templates.

---

### Prompt 1: The "Case Study Diagnostic" Prompt (for DR & QEVAL)

**Target CTTs:** Diagnostic Reasoning (DR), Quantitative Evaluation (QEVAL)  
**Output:** 5 questions per chapter

```
Act as an MBA professor teaching a supply chain management course. Based *only* on the concepts and case studies in the uploaded textbook, generate **5** case-based, multiple-choice questions from **Chapter [Insert Chapter Name, e.g., The Value of Information]**.

**Each question must:**
1. Present a short scenario inspired by a classic SCM problem (e.g., the bullwhip effect at Barilla, risk pooling for HP's printers).
2. Ask the user to either **diagnose the primary cause** of the problem or **evaluate the effectiveness** of a proposed strategy described in the chapter.
3. The options should represent plausible but distinct strategic choices or analytical conclusions.

**For each question, provide:** the full scenario, four options, the correct answer letter, and a detailed rationale that explains the correct strategic logic based on the textbook's frameworks.
```

**Design Notes:**
- Leverages the book's case-based approach for realistic scenarios
- Tests ability to diagnose root causes using strategic frameworks
- Evaluates understanding of strategy effectiveness in context
- Options must represent distinct strategic or analytical conclusions
- Rationales must cite specific frameworks from the textbook

---

### Prompt 2: The "Strategic Trade-Off" Prompt (for QMCO)

**Target CTT:** Quantitative Multi-Criteria Optimization (QMCO)  
**Output:** 5 questions per chapter

```
Now, act as a senior supply chain strategist. Based *only* on the principles in **Chapter [Insert Chapter Name, e.g., Network Planning]**, create **5 scenario-based** multiple-choice questions that test a key strategic trade-off.

**Each scenario should require the user to decide between competing objectives, such as:**
- Centralizing inventory to benefit from **risk pooling** vs. decentralizing to improve **responsiveness**.
- Using a **push-based strategy** for economies of scale vs. a **pull-based strategy** for flexibility.
- Implementing a **revenue-sharing contract** vs. a **buy-back contract** to coordinate the supply chain.
- Optimizing for **cost efficiency** vs. **resilience** in network design.

**For each question, provide:** the scenario, four options representing different strategic choices, the correct answer letter, and a rationale explaining why the chosen option best resolves the trade-off in that specific context.
```

**Design Notes:**
- Tests core strategic trade-offs central to the book's philosophy
- Scenarios must present genuine competing objectives
- Options should represent valid but situationally inappropriate strategies
- Rationales must explain contextual factors that drive the optimal choice
- Reflects real-world supply chain strategy decisions

---

### Prompt 3: The "Analytical Model Application" Prompt (for QOPT & QANA)

**Target CTTs:** Quantitative Optimization (QOPT), Quantitative Analysis (QANA)  
**Output:** 5 questions per chapter

```
Let's create questions that test the application of analytical models. Based *only* on the models and frameworks in **Chapter [Insert Chapter Name, e.g., Inventory Management]**, generate **5** conceptual-quantitative, multiple-choice questions.

**Each question should:**
1. Describe a business situation (e.g., a retailer selling a seasonal fashion item, a manufacturer ordering a standard component).
2. Ask the user to identify the **most appropriate analytical model** to use (e.g., Newsvendor Model, EOQ Model) or the **most likely impact** of changing a key parameter (e.g., "What happens to the optimal order quantity if demand variability doubles?").
3. The options should represent correct and incorrect applications of the models.

**For each question, provide:** the question, four options, the correct answer letter, and a clear rationale based on the model's underlying assumptions and logic.
```

**Design Notes:**
- Tests application of quantitative models without requiring full calculations
- Focuses on model selection and parameter sensitivity understanding
- Options should include plausible but incorrect model applications
- Rationales must explain model assumptions and their implications
- Bridges strategic thinking with analytical rigor

---

### Execution Workflow for KB-BOOK-001

1. **Upload Full Textbook:** Load `designing-managing-sc.md` to NotebookLM

2. **Session 1 - Chapter 6: Supply Chain Integration:**
   - Run Prompts 1, 2, and 3 on this strategic chapter
   - Focus: Push-pull boundaries, delayed differentiation, demand-driven strategies
   - Expected output: ~15 questions (5 DR/QEVAL, 5 QMCO, 5 QOPT/QANA)

3. **Session 2 - Chapter 2: Inventory Management:**
   - Run Prompts 1, 2, and 3 on this analytical chapter
   - Focus: EOQ, Newsvendor Model, risk pooling, inventory positioning
   - Expected output: ~15 questions

4. **Session 3 (Optional) - Chapter 5: The Value of Information:**
   - Run Prompts 1 and 2 on this concepts chapter
   - Focus: Bullwhip effect, information sharing benefits, forecasting
   - Expected output: ~10 questions

5. **Curation:**
   - Review all ~30-40 questions
   - Select best 15-20 that demonstrate:
     - Perfect grounding in textbook concepts
     - Clear strategic or analytical logic
     - Realistic business scenarios
     - MBA/CPIM-appropriate difficulty
   - Ensure strong representation of QDES, QEVAL, and QMCO templates

6. **Format:** Convert to `mcq-examples.json` schema and store in:
   ```
   data/knowledge_base/textbooks/raw_outputs/notebooklm/KB-BOOK-001/
   ```

### Expected CTT Distribution for KB-BOOK-001

| CTT | Expected Count | Percentage |
|-----|----------------|------------|
| QMCO | 5-7 | 30-35% |
| QEVAL | 3-5 | 20-25% |
| QDES | 2-3 | 10-15% |
| QOPT | 2-3 | 10-15% |
| QANA | 2-3 | 10-15% |
| DR | 1-2 | 5-10% |

**Rationale:** This distribution emphasizes strategic decision-making (QMCO, QEVAL, QDES) while maintaining coverage of analytical model application (QOPT, QANA). This reflects the book's focus on high-level strategic thinking combined with analytical rigor.

---

## KB-BOOK-001 Additional Specialized Prompts (Chapters 7 & 9)

**Target Textbook:** Simchi-Levi, Kaminsky, and Simchi-Levi (2021) - Designing and Managing the Supply Chain (4th Edition)  
**Scope:** Two advanced strategic chapters covering distribution network design and procurement strategy  
**Key Topics:** Network design, centralization/decentralization, distribution modes, make-or-buy decisions, supplier selection, outsourcing risks  
**Target CTTs:** QDES (Design), QEVAL (Evaluation), QMCO (Multi-Criteria Optimization), DR (Diagnostic Reasoning), PR (Procedural Recall)

### Overview

Chapters 7 and 9 represent the strategic apex of the textbook, moving from foundational inventory management and integration concepts to high-level network design and sourcing strategy decisions. These chapters are rich in frameworks, trade-offs, and real-world examples that make them ideal candidates for generating advanced MCQs that test strategic thinking and design competency.

---

### KB-BOOK-001 Chapter 7: "Distribution Strategies" Specialized Prompts

**Recommended Chapter Focus:** Chapter 7 - Distribution Strategies (network design, warehouse strategy, reverse logistics)

**Rationale:** Distribution strategy is fundamentally about designing the physical network to balance competing objectives: inventory holding costs, transportation costs, and customer responsiveness. These trade-offs are central to supply chain design.

#### **Prompt 1: The "Strategic Application" Prompt (for QDES & QEVAL)**

**Target CTTs:** Quantitative Design (QDES), Quantitative Evaluation (QEVAL)  
**Output:** 5 questions per chapter

```
Act as a supply chain consultant designing a new distribution network. Based *only* on the frameworks in the uploaded textbook's chapter on **Distribution Strategies**, generate **5** multiple-choice questions.

**Each question must:**
1. Describe a company with a specific product type and customer base (e.g., a high-volume CPG company, a low-volume industrial parts supplier).
2. Ask the user to select the **most effective distribution strategy** (e.g., Direct Shipment, Cross-Docking, Centralized Warehousing) for that company.
3. The options should represent plausible but distinct strategic choices.

**For each question, provide:** the full scenario, four options, the correct answer letter, and a rationale explaining why that strategy is the best fit according to the textbook.
```

**Design Notes:**
- Tests application of distribution frameworks to real-world scenarios
- Requires matching product/market characteristics to optimal network design
- Options must be contextually plausible distribution strategies
- Rationales must explain how framework logic supports the chosen strategy
- Focus on distribution modes and network configuration decisions
- Scenarios should reflect diverse product types and customer requirements

---

#### **Prompt 2: The "Core Trade-Off" Prompt (for QMCO)**

**Target CTT:** Quantitative Multi-Criteria Optimization (QMCO)  
**Output:** 5 questions per chapter

```
Now, focus on the fundamental trade-offs. Based *only* on the principles in the **Distribution Strategies** chapter, create **5** multiple-choice questions that test the trade-off between inventory cost, transportation cost, and customer response time.

**Each scenario should require the user to evaluate a choice, such as:**
- The impact of moving from a centralized to a decentralized warehouse network on safety stock levels and transportation costs.
- The conditions under which the higher transportation costs of direct shipment are justified by the reduction in inventory holding costs.

**For each question, provide:** the scenario, four options reflecting different outcomes of the trade-off, the correct answer letter, and a rationale.
```

**Design Notes:**
- Tests trade-off evaluation under network design constraints
- Scenarios must present genuine competing objectives: centralization vs. decentralization, speed vs. cost, inventory vs. transportation
- Options should represent distinct strategic choices with different cost/service implications
- Rationales must explain contextual factors driving optimal choice
- Focus on network-level decisions and their system-wide cost implications
- Test understanding of how network design decisions cascade through supply chain economics

---

#### **Prompt 3: The "Framework Logic" Prompt (for DR & PR)**

**Target CTTs:** Diagnostic Reasoning (DR), Procedural Recall (PR)  
**Output:** 5 questions per chapter

```
Let's test the logic of specific distribution models. Based *only* on the definitions in the **Distribution Strategies** chapter, generate **5** multiple-choice questions.

**Each question should test the understanding of a key concept, such as:**
- What are the essential operational requirements for a successful cross-docking facility?
- In what situation is transshipment between warehouses a viable strategy?
- What are the primary cost drivers to consider in a reverse logistics network?

**For each question, provide:** the question, four distinct options, the correct answer letter, and a clear rationale based on the textbook's definitions.
```

**Design Notes:**
- Tests understanding of distribution operational models and framework definitions
- Focuses on definitional clarity and framework requirements
- Distractors should represent common misconceptions about distribution strategy
- Rationales must cite specific framework logic from textbook
- Cover key distribution concepts: cross-docking, transshipment, reverse logistics, consolidation
- Test procedural knowledge of distribution network operations and decision criteria

---

### KB-BOOK-001 Chapter 9: "Procurement and Outsourcing Strategies" Specialized Prompts

**Recommended Chapter Focus:** Chapter 9 - Procurement and Outsourcing Strategies (make/buy decisions, supplier selection, outsourcing risks)

**Rationale:** Procurement strategy decisions—particularly make-or-buy and single vs. multi-sourcing—are among the most consequential strategic choices in supply chain management. These decisions have profound implications for cost, quality, risk, and strategic flexibility.

#### **Prompt 1: The "Strategic Application" Prompt (for QDES & QEVAL)**

**Target CTTs:** Quantitative Design (QDES), Quantitative Evaluation (QEVAL)  
**Output:** 5 questions per chapter

```
Act as a Chief Procurement Officer developing a sourcing strategy. Based *only* on the frameworks in the uploaded textbook's chapter on **Procurement and Outsourcing**, generate **5** multiple-choice questions.

**Each question must:**
1. Describe a component or service with specific characteristics (e.g., a strategic, high-value component; a non-critical, commodity service).
2. Ask the user to decide whether the company should **make or buy** the item, or to select the **most appropriate sourcing strategy** (e.g., single-sourcing, multi-sourcing, dual-sourcing).
3. The options should represent plausible strategic choices grounded in the make/buy framework.

**For each question, provide:** the full scenario, four options, the correct answer letter, and a rationale based on the make/buy decision framework in the textbook.
```

**Design Notes:**
- Tests application of make/buy decision logic to realistic procurement scenarios
- Requires matching component characteristics to sourcing strategy
- Options must represent distinct strategic choices (make, single-source, multi-source, outsource, etc.)
- Rationales must explain how framework factors (cost, quality, risk, strategic importance) guide the decision

---

#### **Prompt 2: The "Core Trade-Off" Prompt (for QMCO)**

**Target CTT:** Quantitative Multi-Criteria Optimization (QMCO)  
**Output:** 5 questions per chapter

```
Now, focus on the risks and benefits of sourcing decisions. Based *only* on the principles in the **Procurement and Outsourcing** chapter, create **5** multiple-choice questions that test a key trade-off.

**Each scenario should require the user to evaluate a choice, such as:**
- The trade-off between the lower unit cost from a single supplier vs. the reduced supply risk from multiple suppliers.
- The strategic risk of outsourcing a core competency vs. the potential cost savings and operational flexibility.
- The impact of geographic supplier footprint on supply resilience and cost structure.
- The choice between building internal capability vs. leveraging external expertise.

**For each question, provide:** the scenario, four options reflecting different outcomes of the trade-off, the correct answer letter, and a rationale.
```

**Design Notes:**
- Tests trade-off evaluation in sourcing decisions
- Scenarios must present genuine competing objectives (cost vs. risk, capability vs. flexibility, internal vs. external)
- Options should represent strategically distinct sourcing approaches
- Rationales must explain how context factors (strategic importance, supply risk, cost structure) drive optimal choice

---

#### **Prompt 3: The "Framework Logic" Prompt (for DR & PR)**

**Target CTTs:** Diagnostic Reasoning (DR), Procedural Recall (PR)  
**Output:** 5 questions per chapter

```
Let's test the logic of procurement frameworks. Based *only* on the definitions and decision logic in the **Procurement and Outsourcing** chapter, generate **5** multiple-choice questions.

**Each question should test the understanding of a key concept, such as:**
- What are the key factors in the make/buy decision framework?
- What is the role of e-procurement in reducing administrative costs and cycle time?
- How does supplier footprint affect supply chain risk and resilience?
- What are the conditions under which single-sourcing is strategically justified?
- How does the strategic importance of a component influence sourcing decisions?

**For each question, provide:** the question, four distinct options, the correct answer letter, and a clear rationale based on the textbook's frameworks.
```

**Design Notes:**
- Tests understanding of procurement decision frameworks
- Focuses on definitional clarity and decision logic
- Distractors should represent common sourcing misconceptions
- Rationales must cite specific framework logic and decision factors

---

### Execution Workflow for Chapters 7 & 9

1. **Session 1 - Chapter 7: Distribution Strategies**
   - Run Prompts 1, 2, and 3 for Chapter 7
   - Expected output: ~15 questions (5 QDES/QEVAL, 5 QMCO, 5 DR/PR)
   - Focus on network design scenarios, centralization/decentralization trade-offs, distribution modes

2. **Session 2 - Chapter 9: Procurement and Outsourcing**
   - Run Prompts 1, 2, and 3 for Chapter 9
   - Expected output: ~15 questions (5 QDES/QEVAL, 5 QMCO, 5 DR/PR)
   - Focus on make/buy decisions, supplier selection, sourcing risk trade-offs

3. **Curation:**
   - After completing both chapters, review all ~30 new questions
   - Combined with existing Ch. 2 & Ch. 6 questions (30 total), you'll have ~60 MCQs
   - Select best 25-30 that demonstrate:
     - Perfect grounding in textbook frameworks
     - Clear strategic or analytical logic
     - Realistic business scenarios
     - Strong coverage of trade-offs and design competencies
     - Balanced CTT representation across all six templates

4. **Append to Few-Shot Examples:**
   - Add curated Ch. 7 & 9 questions to existing Ch. 2 & 6 examples
   - Organize by CTT type for Phase B pipeline consistency

### Expected CTT Distribution for Chapters 7 & 9 Combined

| CTT | Expected Count | Percentage |
|-----|----------------|------------|
| QMCO | 10 | 33% |
| QDES | 5-7 | 17-23% |
| QEVAL | 5-7 | 17-23% |
| DR | 3-5 | 10-17% |
| PR | 2-3 | 7-10% |

**Rationale:** Chapters 7 and 9 are fundamentally about strategic design and evaluation of competing network/sourcing options, making QMCO (trade-off analysis) and QDES/QEVAL (design and evaluation) the primary focus. DR and PR questions test understanding of specific frameworks and operational requirements.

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
| 2025-11-02 | 1.2 | Added KB-BOOK-001 specialized prompts for strategic SCM textbook (Ch. 2, 6) | Maksim Ilin |
| 2025-11-02 | 1.3 | Added KB-BOOK-001 Chapter 7 & 9 specialized prompts for distribution and procurement strategy | Maksim Ilin |

---

## CPIM Certification Content (KB-CPIM-001, KB-CPIM-002, KB-CPIM-003)

### Overview: CPIM ECM as the Gold Standard for Professional Relevance

Generating questions from the official **APICS CPIM Exam Content Manual** is the most direct way to ensure our benchmark tests industry-validated competencies. This document is the absolute core of our benchmark's claim to professional relevance.

Unlike narrative textbooks, the CPIM Exam Content Manual is a structured outline of concepts, definitions, and processes. Our prompts must transform this structured knowledge into **scenario-based, application-focused questions** that characterize the CPIM exam itself.

### Specialized Approach for CPIM Content

**Key Differences from Textbook Prompts:**
1. **Source Structure:** ECM is outline-based, not narrative
2. **Target Style:** APICS certification exam format (scenario-driven)
3. **Terminology:** Must use official APICS Dictionary definitions
4. **Difficulty:** Professional certification level (practical application)
5. **Grounding:** Direct mapping to learning objectives and competencies

---

## KB-CPIM-001: CPIM Part 1 - Basics of Supply Chain Management

### Source Document

- **File:** `data/knowledge_base/cpim/cpim-part-1.md`
- **Metadata:** `data/knowledge_base/cpim/KB-CPIM-001--part-1-bscm.md`
- **Coverage:** Module 1 (Sections A-J) - Foundational SCM concepts
- **Certification Level:** CPIM Part 1 (Entry-level)

### Recommended Starting Sections

For pilot sessions, prioritize sections with rich procedural and quantitative content:

1. **Section D: Material Requirements Planning** - Complex logic, calculations, and procedural steps
2. **Section G: Inventory Management** - Strong mix of formulas, policies, and decision criteria
3. **Section B: Demand Management** - Forecasting methods, metrics, and analytical techniques
4. **Section H: Execution and Control** - Theory of Constraints, PAC, scheduling logic

### Prerequisites for NotebookLM Session

1. Upload `cpim-part-1.md` to NotebookLM
2. Review Section structure from `KB-CPIM-001--part-1-bscm.md`
3. Note the 10 sections (A-J) and their topic breakdowns
4. Identify target section for question generation

---

### CPIM Prompt 1: The "APICS-Style Scenario" Prompt (for DR & QMCO)

**Target CTTs:** Diagnostic Reasoning (DR), Multi-Criteria Optimization (QMCO)  
**Target Sections:** All sections, especially G (Inventory), H (Execution), C (Master Planning)  
**Output:** 5 questions per section

```
Act as a certified APICS exam content developer. Based *only* on the principles and terminology outlined in the uploaded **APICS CPIM Exam Content Manual**, generate **5** multiple-choice questions from **Section [Insert Section Letter, e.g., G]: [Section Name]**.

**Each question must be a realistic scenario that requires a candidate to:**
1. Analyze a common operational situation in a manufacturing or distribution environment.
2. Apply a specific concept from the ECM (e.g., ABC classification, cycle counting, reorder point logic).
3. Select the **most appropriate action, best definition, or correct outcome** from four plausible options.

**Critical Requirements:**
- Use ONLY the terminology and concepts from the uploaded CPIM manual
- Write scenarios that reflect real-world manufacturing/operations contexts
- Ensure distractors are plausible but clearly incorrect based on APICS principles
- Frame questions at professional certification level (not academic/theoretical)

**For each question, provide:**
1. A concise scenario (2-4 sentences)
2. Four options (A, B, C, D) that are all contextually plausible
3. The letter of the correct answer
4. A clear rationale that references the specific APICS principle or terminology being tested

**Example format:**
Question: A manufacturing company is experiencing...
A) [Plausible option based on common practice]
B) [Correct answer using APICS methodology]
C) [Plausible option representing misconception]
D) [Plausible option from alternative approach]

Correct Answer: B
Rationale: According to APICS CPIM principles on [specific topic], the correct approach is... because...
```

**Design Notes:**
- Mimics actual CPIM exam question style
- Tests application, not just recall
- Scenarios should be brief but contextually complete
- All options must be professionally plausible

---

### CPIM Prompt 2: The "Quantitative Application" Prompt (for QOPT & QANA)

**Target CTTs:** Quantitative Optimization (QOPT), Quantitative Analysis (QANA)  
**Target Sections:** G (Inventory), B (Demand Management), E (Capacity), D (MRP)  
**Output:** 5 questions per section

```
Now, focus on the quantitative aspects. Based *only* on the formulas and methods described in **Section [Insert Section Letter, e.g., G]: [Section Name]**, generate **5** quantitative multiple-choice questions.

**Each question should provide a set of parameters and require the user to calculate a key metric, such as:**
- Economic Order Quantity (EOQ) given holding costs, ordering costs, and annual demand
- Reorder Point (ROP) given lead time demand and safety stock
- Safety stock given service level and demand variability
- Forecast error metrics (MAD, MAPE, tracking signal) from actual vs. forecasted data
- Capacity utilization or available-to-promise calculations
- MRP lot sizing (Lot-for-Lot, Fixed Order Quantity, Period Order Quantity)

**Critical Requirements:**
- Use ONLY formulas and calculation methods from the CPIM manual
- Provide complete data sets (no missing parameters)
- Use realistic numbers (not overly simple or complex)
- All four answer options should be numerically distinct
- Include appropriate units in answers

**For each question, provide:**
1. A brief problem statement with all necessary data clearly presented
2. Four numerical answer options (with units)
3. The correct answer letter
4. A detailed rationale showing the step-by-step calculation using APICS formulas

**Example format:**
Question: A company has annual demand of 10,000 units, ordering cost of $50 per order, and holding cost of $2 per unit per year. What is the Economic Order Quantity (EOQ)?
A) 500 units
B) 707 units
C) 1,000 units
D) 1,414 units

Correct Answer: B
Rationale: Using the EOQ formula: EOQ = √(2DS/H) = √(2 × 10,000 × 50 / 2) = √500,000 = 707 units
```

**Design Notes:**
- Tests computational proficiency with APICS formulas
- Numbers should require actual calculation (not mental math)
- Distractors should represent common calculation errors
- Always show complete work in rationale

---

### CPIM Prompt 3: The "Terminology and Concepts" Prompt (for PR)

**Target CTT:** Procedural Recall (PR)  
**Target Sections:** All sections, especially A (Introduction), D (MRP), F (Purchasing)  
**Output:** 5 questions per section

```
Let's create questions that test for precise understanding of APICS terminology. Based *only* on the definitions and concepts in **Section [Insert Section Letter, e.g., A]: [Section Name]**, generate **5** multiple-choice questions.

**Each question should test the candidate's ability to:**
1. Correctly identify official APICS definitions
2. Differentiate between closely related concepts
3. Recognize the correct application context for specific terms
4. Understand relationships between concepts

**Example concept pairs to differentiate:**
- Make-to-Stock (MTS) vs. Assemble-to-Order (ATO) vs. Make-to-Order (MTO) vs. Engineer-to-Order (ETO)
- Independent demand vs. dependent demand
- Safety stock vs. safety time
- Infinite loading vs. finite loading
- Job shop vs. batch vs. repetitive vs. continuous process
- Push system vs. pull system
- Available-to-promise (ATP) vs. capable-to-promise (CTP)

**Critical Requirements:**
- Use EXACT APICS Dictionary definitions and terminology
- Create distractors that are plausible but technically incorrect
- Focus on definitions that are frequently confused
- Test understanding, not just memorization

**For each question, provide:**
1. The question asking for a definition, distinction, or application context
2. Four options that all sound professional but only one is correct per APICS standards
3. The correct answer letter
4. A rationale that explains the correct definition and why distractors are incorrect

**Example format:**
Question: According to APICS, which manufacturing environment is characterized by producing standardized products in large volumes with dedicated equipment?
A) Job shop - produces custom products in small batches
B) Batch manufacturing - produces moderate volumes in scheduled lots
C) Repetitive manufacturing - produces standardized products continuously [CORRECT]
D) Continuous process - produces fluids or materials without discrete units

Correct Answer: C
Rationale: Repetitive manufacturing is defined by APICS as...
```

**Design Notes:**
- Tests precise knowledge of APICS terminology
- Distractors must be definitionally distinct
- Rationales should reinforce correct definitions
- Critical for establishing APICS vocabulary baseline

---

### CPIM Prompt 4: The "Process Logic" Prompt (for DR)

**Target CTT:** Diagnostic Reasoning (DR)  
**Target Sections:** D (MRP), C (Master Planning), H (Execution and Control), E (Capacity)  
**Output:** 5 questions per section

```
Create questions that test understanding of operational processes and logic flows. Based *only* on the process descriptions in **Section [Insert Section Letter]: [Section Name]**, generate **5** multiple-choice questions.

**Each question should present a scenario where:**
1. A process step has produced an output or signal
2. The candidate must determine the correct next action or interpretation
3. The answer requires understanding the logic flow, not just memorizing steps

**Example process scenarios:**
- MRP identifies a planned order release date that is in the past - what action is required?
- Available-to-promise (ATP) calculation shows negative quantity - what does this indicate?
- Tracking signal exceeds control limits - what should be done?
- Input/output control shows a growing queue at a work center - what is the diagnosis?
- Capacity requirements planning (CRP) shows overload in a period - what are the options?

**Critical Requirements:**
- Scenarios must reflect realistic operational situations
- Distractors should represent logical but incorrect process steps
- Test understanding of cause-effect relationships
- Focus on decision points and diagnostic situations

**For each question, provide:**
1. A scenario describing a process state or condition
2. Four actions or interpretations (one correct per APICS logic)
3. The correct answer letter
4. A rationale explaining the correct process logic and why alternatives fail

**Example format:**
Question: During an MRP run, the system generates a planned order release for next week, but the available inventory already exceeds the gross requirement. What should a planner do?
A) Release the order immediately to avoid stockouts
B) Investigate for data errors (e.g., unreported scrap, incorrect on-hand balance) [CORRECT]
C) Cancel the planned order and ignore the discrepancy
D) Increase the safety stock to accommodate the discrepancy

Correct Answer: B
Rationale: MRP logic should not generate a planned order when available inventory exceeds requirements. This indicates a data integrity issue...
```

**Design Notes:**
- Tests process understanding and diagnostic thinking
- Scenarios should be realistic operational problems
- Distractors represent common misunderstandings of process logic
- Emphasizes troubleshooting and problem-solving skills

---

### CPIM Prompt 5: The "Trade-off Analysis" Prompt (for QMCO)

**Target CTT:** Multi-Criteria Optimization (QMCO)  
**Target Sections:** G (Inventory), C (Master Planning), I (Physical Distribution), F (Purchasing)  
**Output:** 5 questions per section

```
Create scenario-based questions that require evaluating trade-offs between competing objectives. Based *only* on the principles in **Section [Insert Section Letter]: [Section Name]**, generate **5** multiple-choice questions.

**Each question should present a business scenario where:**
1. Multiple valid objectives or constraints exist (cost, service, flexibility, quality, speed)
2. The candidate must select the approach that best balances the trade-offs
3. The answer requires weighing pros and cons, not applying a simple rule

**Example trade-off scenarios:**
- Inventory policy: Low inventory (cost savings) vs. high service level (customer satisfaction)
- Lot sizing: Large lots (economies of scale) vs. small lots (flexibility, lower inventory)
- Transportation mode: Fast shipping (air freight) vs. low cost (ocean freight)
- Supplier strategy: Single source (volume leverage) vs. multiple sources (risk mitigation)
- Production strategy: Level production (stable workforce) vs. chase demand (minimal inventory)

**Critical Requirements:**
- Scenario must present legitimate competing objectives
- All options should be valid approaches in different contexts
- Correct answer should be "most appropriate given the scenario constraints"
- Rationale must explain the trade-off logic per APICS principles

**For each question, provide:**
1. A scenario with specific business context and constraints
2. Four strategies, each representing a different trade-off balance
3. The correct answer letter (best fit for the scenario)
4. A rationale explaining why this option best addresses the trade-offs

**Example format:**
Question: A company faces highly seasonal demand with limited warehouse space and wants to maintain stable employment. Which aggregate planning strategy is most appropriate?
A) Level production strategy with inventory buildup [CORRECT considering constraints]
B) Chase demand strategy with hiring/layoffs
C) Subcontracting during peak periods
D) Mixed strategy with overtime and minimal inventory

Correct Answer: A
Rationale: Given the constraints of limited warehouse space BUT desire for stable employment, level production is most appropriate because... The trade-off is... Other options fail because...
```

**Design Notes:**
- Tests decision-making under constraints
- Scenarios must clearly specify constraints and objectives
- All options should be defensible in some context
- Rationales must explicitly address the trade-off logic

---

### Execution Workflow for KB-CPIM-001

#### Phase 1: Core Quantitative Sections (2 Sessions)

**Session 1 - Section G: Inventory Management**
- Run Prompts 1, 2, 3, and 5
- Expected output: ~20 questions
- Focus: EOQ, ROP, ABC analysis, cycle counting, inventory trade-offs
- CTT Distribution: QOPT (5), QANA (3), PR (5), QMCO (4), DR (3)

**Session 2 - Section D: Material Requirements Planning**
- Run Prompts 1, 2, 3, and 4
- Expected output: ~20 questions
- Focus: MRP logic, lot sizing, lead time offsetting, bill of materials
- CTT Distribution: QOPT (5), DR (5), PR (5), QMCO (3), QANA (2)

#### Phase 2: Operational Sections (2 Sessions)

**Session 3 - Section H: Execution and Control**
- Run Prompts 1, 3, and 4
- Expected output: ~15 questions
- Focus: Theory of Constraints, production activity control, scheduling, input/output control
- CTT Distribution: DR (6), PR (5), QMCO (4)

**Session 4 - Section B: Demand Management**
- Run Prompts 1, 2, 3, and 4
- Expected output: ~20 questions
- Focus: Forecasting methods, tracking signals, forecast error, demand characteristics
- CTT Distribution: QOPT (5), QANA (5), PR (5), DR (5)

#### Phase 3: Strategic and Improvement Sections (2 Sessions)

**Session 5 - Section C: Master Planning**
- Run Prompts 1, 3, 4, and 5
- Expected output: ~20 questions
- Focus: S&OP, master scheduling, ATP, time fences, planning hierarchy
- CTT Distribution: DR (5), QMCO (5), PR (5), QOPT (3), QANA (2)

**Session 6 - Section J: Continuous Improvement**
- Run Prompts 1, 3, and 5
- Expected output: ~15 questions
- Focus: Lean, Six Sigma, PDCA, quality tools, TOC for improvement
- CTT Distribution: PR (5), QEVAL (5), DR (3), QMCO (2)

#### Curation and Selection

After completing all 6 sessions:
1. **Total Generated:** ~110 questions across six sections
2. **Review Criteria:**
   - Perfect grounding in CPIM manual terminology
   - Clear APICS-standard definitions and logic
   - Realistic operational scenarios
   - Appropriate certification-level difficulty
   - Balanced CTT representation
3. **Selection Target:** 40-50 best questions for few-shot examples
4. **CTT Balance Goal:**
   - QOPT: 10-12 (20-24%)
   - PR: 10-12 (20-24%)
   - DR: 8-10 (16-20%)
   - QMCO: 8-10 (16-20%)
   - QANA: 6-8 (12-16%)
   - QEVAL: 4-6 (8-12%)

#### Output Files

Store session outputs in:
```
data/knowledge_base/cpim/raw_outputs/notebooklm/KB-CPIM-001/
├── section-g-inventory-mgmt-mcq-examples.json
├── section-d-mrp-mcq-examples.json
├── section-h-execution-control-mcq-examples.json
├── section-b-demand-mgmt-mcq-examples.json
├── section-c-master-planning-mcq-examples.json
├── section-j-continuous-improvement-mcq-examples.json
├── KB-CPIM-001-SESSION-SUMMARY.md
└── session-metadata.yaml
```

---

### Expected CTT Distribution for KB-CPIM-001 (Part 1) Overall

| CTT | Target Questions | Percentage | Rationale |
|-----|------------------|------------|-----------|
| QOPT | 10-12 | 20-24% | Strong quantitative focus (EOQ, ROP, MRP, forecasting) |
| PR | 10-12 | 20-24% | Foundational terminology and definitions critical for Part 1 |
| DR | 8-10 | 16-20% | Process logic, problem diagnosis, appropriate method selection |
| QMCO | 8-10 | 16-20% | Inventory policies, lot sizing, production strategy trade-offs |
| QANA | 6-8 | 12-16% | Forecast accuracy, capacity metrics, performance measurement |
| QEVAL | 4-6 | 8-12% | Continuous improvement tool selection, process assessment |

**Rationale for Distribution:**
- CPIM Part 1 is foundational, emphasizing terminology (PR) and quantitative methods (QOPT)
- Significant procedural content requires diagnostic reasoning (DR)
- Trade-off decisions in inventory, capacity, and planning (QMCO)
- Performance metrics and analysis (QANA)
- Continuous improvement and quality tool evaluation (QEVAL)

---

### Quality Standards for CPIM Part 1 Questions

1. **APICS Terminology:** Use exact APICS Dictionary definitions
2. **Professional Context:** Frame questions in manufacturing/operations scenarios
3. **Certification Level:** Match CPIM Part 1 difficulty (foundational but professional)
4. **Calculation Clarity:** Provide complete data, show full work, verify units
5. **Grounding Validation:** Every concept must trace to specific ECM section/topic
6. **Distractor Quality:** Plausible options representing real operational choices or misconceptions
7. **Rationale Depth:** Explain not just "what" but "why" according to APICS principles

---

## Revision History

| Date | Version | Changes | Author |
|------|---------|---------|--------|
| 2025-11-01 | 1.0 | Initial prompt suite documentation | Maksim Ilin |
| 2025-11-01 | 1.1 | Added KB-BOOK-002 specialized prompts for MPC textbook | Maksim Ilin |
| 2025-11-02 | 1.2 | Added KB-BOOK-001 specialized prompts for strategic SCM textbook (Ch. 2, 6) | Maksim Ilin |
| 2025-11-02 | 1.3 | Added KB-BOOK-001 Chapter 7 & 9 specialized prompts for distribution and procurement strategy | Maksim Ilin |
| 2025-11-02 | 1.4 | Added KB-CPIM-001 specialized prompts for CPIM Part 1 certification content | Maksim Ilin |
| 2025-11-03 | 1.5 | Added KB-CPIM-001 Sections C & E prompts for core MPS->MRP->CRP planning loop | Maksim Ilin |

---

## KB-CPIM-001: Core Planning Loop Prompts (Sections C & E)

**Context:** After completing Sections D (MRP) and G (Inventory Management), these prompts focus on the two sections that complete the Manufacturing Planning and Control (MPC) system: the primary driver (MPS) and the primary constraint (Capacity).

**Coverage:** Master Production Schedule (MPS) → Material Requirements Planning (MRP) → Capacity Requirements Planning (CRP)

**Strategic Importance:** By covering Sections C and E, we create a complete evaluation of the core planning loop, testing candidates on how demand meets supply planning and how to validate plan feasibility.

---

### Section C: Master Planning

**Section Focus:** Master Production Schedule (MPS), Available-to-Promise (ATP), Sales & Operations Planning (S&OP), time fences, planning horizons, customer order promising.

**Critical for Testing:** High-level planning, trade-offs between functional plans, customer-facing commitments, demand-supply balancing at aggregate level.

---

#### Prompt C1: The "MPS & ATP Calculation" Prompt (for QOPT & QANA)

**Target CTTs:** QOPT (Quantitative Optimization), QANA (Quantitative Analysis)  
**Output:** 5 questions per session  
**Skill Tested:** MPS grid calculations, ATP logic, on-hand balance projections

```
Act as an APICS CPIM exam developer. Based *only* on the procedures in the uploaded **APICS CPIM Exam Content Manual**, generate **5** quantitative, multiple-choice questions from **Section C: Master Planning**.

**Each question must provide a Master Production Schedule (MPS) grid** with data for forecasts, customer orders, and an initial on-hand balance.

The question should require a candidate to calculate either:
1. The **Projected Available Balance** for a specific future period.
2. The **Available-to-Promise (ATP)** for a specific period.

For each question, provide:
- The full MPS grid with all relevant data
- Four numerical options (one correct, three plausible distractors)
- The correct answer letter
- A detailed rationale showing the step-by-step calculation according to APICS methodology
```

**Design Notes:**
- Tests foundational MPS calculation skills required for CPIM certification
- ATP questions test understanding of customer promise logic
- Requires distinguishing between forecast and actual customer orders
- Common errors: Confusing ATP with PAB, incorrect timing of MPS receipts
- Grid should include realistic data: lot sizes, lead times, safety stock

**Sample Calculation Elements:**
- Beginning inventory + MPS receipts - Greater of (forecast or customer orders) = PAB
- ATP = On-hand + MPS (current period) - Sum of customer orders until next MPS
- Must account for time fences and planning horizons

---

#### Prompt C2: The "S&OP Strategy" Prompt (for QMCO)

**Target CTT:** QMCO (Multi-Criteria Optimization)  
**Output:** 5 questions per session  
**Skill Tested:** Sales & Operations Planning, cross-functional trade-offs, strategic alignment

```
Now, act as a supply chain director in a Sales & Operations Planning (S&OP) meeting. Based *only* on the principles in **Section C: Master Planning**, create **5 scenario-based** multiple-choice questions.

**Each scenario should describe a conflict between different functional plans** (e.g., the sales forecast exceeds the production plan, or the financial plan cannot support the required inventory build).

The question should ask the user to select the **most appropriate action or decision** to resolve the conflict, requiring a trade-off between competing objectives like market share, profitability, and operational stability.

For each question, provide:
- A realistic S&OP scenario with conflicting functional objectives
- Four plausible strategic options (representing different functional perspectives)
- The correct answer letter
- A rationale explaining the best course of action according to APICS S&OP principles
```

**Design Notes:**
- Tests strategic decision-making and cross-functional understanding
- Scenarios should involve realistic conflicts: sales vs. operations, finance vs. marketing
- Options should represent legitimate functional viewpoints (not obviously wrong)
- Correct answer balances multiple objectives and aligns with APICS best practices
- Tests understanding of S&OP hierarchy and decision-making authority

**Common Conflict Scenarios:**
- Demand exceeds capacity: build inventory vs. extend lead times vs. lose sales
- Financial constraints: reduce inventory vs. risk stockouts vs. increase prices
- New product introduction: allocate capacity vs. maintain existing products vs. outsource
- Seasonality: build anticipation inventory vs. chase demand vs. hybrid strategy

---

### Section E: Capacity Management

**Section Focus:** Capacity Requirements Planning (CRP), work center load profiles, capacity strategies (level, chase, hybrid), rough-cut capacity planning, demonstrated capacity, load leveling.

**Critical for Testing:** Plan feasibility validation, resource constraint identification, load calculation, overload/underload resolution strategies.

---

#### Prompt E1: The "Capacity Requirements Planning (CRP)" Prompt (for QOPT & QANA)

**Target CTTs:** QOPT (Quantitative Optimization), QANA (Quantitative Analysis)  
**Output:** 5 questions per session  
**Skill Tested:** Work center load calculations, CRP logic, routing file interpretation

```
Act as a production planner responsible for validating the material plan. Based *only* on the methods in the uploaded **APICS CPIM Exam Content Manual**, generate **5** quantitative, multiple-choice questions from **Section E: Capacity Management**.

**Each question must provide:**
1. A simplified **Planned Order Release schedule** from an MRP run (showing item, quantity, release period).
2. A **routing file** showing the work centers and standard hours required per unit for the item.

The question should ask the user to calculate the **total load** on a specific work center for a given period.

For each question, provide:
- Complete MRP planned order data (item, quantity, timing)
- Routing file with work center sequence and standard hours
- Four numerical options (one correct, three plausible distractors based on common calculation errors)
- The correct answer letter
- A detailed rationale showing the load calculation step-by-step
```

**Design Notes:**
- Tests fundamental CRP calculation skills required for capacity validation
- Should include realistic routing data (multiple operations per item)
- Common errors: Wrong work center, incorrect units, forgetting to multiply quantity × hours
- May include multiple items loading the same work center in same period
- Should account for setup time + run time where applicable

**Sample Calculation Elements:**
- Total Load (hours) = Planned Order Quantity × Standard Hours per Unit
- If multiple items: Sum of all loads on the work center for that period
- Setup time + (Run time per unit × Quantity) for more complex questions
- Load must be calculated for specific time periods (week, day)

---

#### Prompt E2: The "Overload/Underload Diagnosis" Prompt (for DR)

**Target CTT:** DR (Diagnostic Reasoning)  
**Output:** 5 questions per session  
**Skill Tested:** Capacity constraint diagnosis, short-term corrective actions, resource allocation decisions

```
Now, act as a production supervisor reviewing a weekly load profile. Based *only* on the concepts in **Section E: Capacity Management**, create **5 scenario-based** multiple-choice questions.

**Each scenario should present a load profile for a work center that shows either a significant overload or an underload** compared to its rated capacity.

The question should ask the user to identify the **most appropriate short-term action** to take (e.g., authorize overtime, subcontract, re-route to an alternate work center, pull work ahead).

For each question, provide:
- A load profile showing capacity requirements vs. available capacity
- Context about the work center (type, capabilities, constraints)
- Four plausible corrective actions
- The correct answer letter
- A rationale explaining why that action is the best choice in that specific context according to APICS principles
```

**Design Notes:**
- Tests practical capacity management decision-making skills
- Scenarios should provide context: criticality, lead times, skill requirements, cost implications
- Options should all be technically feasible but vary in appropriateness
- Correct answer considers multiple factors: cost, time, quality, risk
- Tests understanding of capacity strategies: level loading, chase, hybrid

**Common Scenarios:**
- **Overload Options:** Overtime, subcontract, re-route, delay non-critical work, split operations
- **Underload Options:** Pull work ahead, cross-train workers, preventive maintenance, training
- **Constraints to Consider:** Critical path items, skill requirements, equipment limitations, cost thresholds
- **Context Factors:** Customer commitments, quality requirements, union rules, budget constraints

---

### Integration Notes: Completing the Core Planning Loop

**Why Sections C, D, E, and G Together?**

By covering these four sections with targeted NotebookLM prompts, we create comprehensive evaluation of the entire Manufacturing Planning and Control (MPC) system:

```
┌─────────────────────────────────────────────────────────┐
│        CORE MPC PLANNING LOOP (KB-CPIM-001)            │
└─────────────────────────────────────────────────────────┘

Section C: Master Planning (MPS/ATP/S&OP)
    ↓
    Drives demand at aggregate level
    ↓
Section D: Material Requirements Planning (MRP)
    ↓
    Explodes MPS into component requirements
    ↓
Section E: Capacity Management (CRP)
    ↓
    Validates material plan feasibility
    ↓
Section G: Inventory Management (Stock Policies)
    ↓
    Provides inventory rules and lot sizing for MRP
    ↑___________________________|
    (Feedback loop: capacity constraints influence MPS)
```

**Coverage Impact:**
- **Complete planning cycle:** Demand → Supply → Feasibility → Execution
- **Quantitative depth:** 40+ calculation-based questions across all four sections
- **Strategic reasoning:** S&OP trade-offs, capacity strategies, inventory policies
- **Professional scenarios:** Realistic manufacturing planning contexts

**CTT Distribution Across C, D, E, G:**
| CTT Type | Section C | Section D | Section E | Section G | Total |
|----------|-----------|-----------|-----------|-----------|-------|
| QOPT | 3 | 6 | 3 | 5 | 17 |
| QANA | 2 | 4 | 2 | 7 | 15 |
| QMCO | 5 | 2 | 0 | 6 | 13 |
| DR | 0 | 4 | 5 | 7 | 16 |
| PR | 0 | 4 | 0 | 7 | 11 |
| **Total** | **10** | **20** | **10** | **32** | **72** |

**Next Steps After Sections C & E:**
1. Process Section B (Demand Management) for forecasting techniques
2. Process Section F (Purchasing) for supplier management and procurement
3. Process Section H (Execution and Control) for shop floor control and scheduling
4. Optionally process Sections A, I, J for comprehensive coverage

---

**Note:** This prompt suite represents the operationalization of ADR-003's Phase A strategy. It is a core methodological asset that ensures reproducibility and quality consistency across all textbook and certification-based MCQ generation efforts.

---

## KB-CPIM-002 Specialized Prompts (CPIM Part 2, Book 1: Strategic Management & Master Planning)

**Target Source:** APICS CPIM Exam Content Manual - Part 2, Book 1 (Version 6.0, 2018)  
**Focus:** Strategic thinking, financial integration, and executive-level supply chain decision-making  
**Key Topics:** Business strategy, operations strategy alignment, financial analysis, S&OP, advanced planning  
**Target CTTs:** QDES (Design), QEVAL (Evaluation), QMCO (Multi-Criteria Optimization), QANA (Analysis), DR (Diagnostic Reasoning)

### Overview

CPIM Part 2, Book 1 represents the strategic apex of APICS certification, elevating professionals from tactical execution to strategic leadership. This manual introduces financial literacy, executive-level decision frameworks, and the integration of operations strategy with business strategy—competencies completely absent from Part 1.

**Critical Distinction from Part 1:**
- Part 1 answers **"How do we execute the plan?"** (MPS, MRP, CRP mechanics)
- Part 2 answers **"Why this strategy?"** and **"How does it impact the business?"** (strategic rationale, financial impact)

### Strategic Rationale

By focusing on **Module 1, Section G (Operations Strategy Alignment)** and **Module 1, Section F (Business Planning & Finance)**, we generate questions that:

1. **Test Strategic Competence:** Move beyond operational mechanics to strategic trade-offs
2. **Integrate Financial Literacy:** Connect operational decisions to financial statement impacts
3. **Evaluate Executive Judgment:** Test ability to align operations with competitive priorities
4. **Assess Business Acumen:** Require understanding of how SCM decisions affect business performance

These sections are **uniquely Part 2** and do not retread Part 1 ground. They enable us to test whether an AI agent can think like a COO or CFO, not just a production planner.

---

### Module 1, Section G: "Aligning the Operations Strategy"

**Section Focus:** Translating business strategy into operational decisions about capacity, supply networks, technology, and competitive priorities  
**Target CTTs:** QMCO (Multi-Criteria Optimization), QDES (Design), DR (Diagnostic), QEVAL (Evaluation)  
**Strategic Importance:** This is where "strategy becomes real"—the bridge between boardroom vision and factory floor execution

---

#### Prompt 1: The "Strategic Trade-Off" Prompt (for QMCO)

**Target CTT:** Quantitative Multi-Criteria Optimization (QMCO)  
**Output:** 5 questions per session

```
Act as a Chief Operations Officer (COO) presenting to the executive board. Based *only* on the principles in the uploaded **APICS CPIM Part 2 Manual**, generate **5** strategic, multiple-choice questions from **Module 1, Section G: Aligning the Operations Strategy**.

**Each question must present a scenario that requires a decision based on a key strategic trade-off, such as:**
- Choosing between a 'lead' vs. a 'lag' capacity strategy in a growing market.
- Deciding whether to optimize the supply network for 'cost' vs. 'flexibility'.
- Evaluating the trade-off between investing in process technology for efficiency vs. maintaining a flexible, less automated system.

For each question, provide the scenario, four plausible strategic choices, the correct answer letter, and a rationale explaining the best decision based on the company's stated competitive priorities.
```

**Design Notes:**
- Tests executive-level capacity strategy decisions (lead/lag/match)
- Requires understanding of operations performance objectives and their trade-offs
- Scenarios must present genuine competing objectives with contextual constraints
- Options should represent valid strategic choices with different risk/reward profiles
- Rationales must explain how competitive priorities drive optimal choice
- Focus on decisions that impact multi-year strategic plans and capital investments

**Key Strategic Trade-Offs to Test:**
- **Capacity Strategy:** Lead (growth-oriented, risky) vs. Lag (conservative, foregoes opportunities) vs. Match (balanced)
- **Supply Network:** Cost efficiency vs. Flexibility vs. Resilience
- **Process Technology:** Automation/efficiency vs. Flexibility/responsiveness
- **Make-or-Buy:** Control/capability vs. Cost/focus
- **Vertical Integration:** Control/margin vs. Flexibility/capital efficiency

**Expected Question Distribution:**
- 2 questions on capacity strategy (lead/lag/match decisions)
- 2 questions on supply network optimization (cost/flexibility/resilience)
- 1 question on process technology investment (automation vs. flexibility)

---

#### Prompt 2: The "Order Winners & Qualifiers" Prompt (for DR & QEVAL)

**Target CTTs:** Diagnostic Reasoning (DR), Qualitative Evaluation (QEVAL)  
**Output:** 5 questions per session

```
Now, focus on competitive positioning. Based *only* on the concepts in **Module 1, Section G**, create **5** multiple-choice questions that test the understanding of 'Order Qualifiers' and 'Order Winners'.

**Each scenario should:**
1. Describe a company operating in a specific market (e.g., a low-cost commodity market, a high-service B2B market).
2. Ask the user to identify which operational performance objective (Quality, Speed, Dependability, Flexibility, or Cost) is most likely the **Order Winner** for that market.

For each question, provide the scenario, four options (each being a different performance objective), the correct answer letter, and a clear rationale explaining the link between the market environment and the identified Order Winner.
```

**Design Notes:**
- Tests strategic understanding of competitive priorities framework
- Requires diagnosis of market dynamics to identify winning competitive factors
- Scenarios must clearly signal market characteristics (commodity vs. differentiated, B2B vs. B2C, etc.)
- Options represent the five operations performance objectives: Quality, Speed, Dependability, Flexibility, Cost
- Rationales must explain the distinction between order qualifiers (table stakes) and order winners (differentiators)
- Critical for testing whether AI understands strategic positioning, not just operational execution

**Order Winners vs. Qualifiers Framework:**
- **Order Qualifiers:** Minimum standards required to compete (e.g., ISO 9001 certification)
- **Order Winners:** Dimensions that actually win customer orders (e.g., fastest delivery in industry)
- **Relationship to Strategy:** Order winners drive operations strategy priorities

**Market Context Examples:**
- **Low-cost commodity market:** Cost is order winner, quality is qualifier
- **Fashion/fast-moving market:** Speed and flexibility are order winners
- **Critical safety components:** Quality and dependability are order winners
- **High-service B2B market:** Dependability and flexibility are order winners
- **Price-sensitive consumer goods:** Cost is order winner

**Expected Question Distribution:**
- 5 questions covering different market contexts
- Each question tests ability to diagnose market-appropriate competitive priority
- Mix of manufacturing and service contexts
- International and domestic market scenarios

---

### Module 1, Section F: "Business Planning and Finance"

**Section Focus:** Financial literacy for supply chain professionals—reading financial statements, understanding operational impacts on financial performance, calculating key ratios  
**Target CTTs:** QANA (Analysis), DR (Diagnostic), PR (Recall)  
**Strategic Importance:** Enables supply chain professionals to "speak CFO"—connecting operational decisions to business outcomes

**Why This Section is Critical:**
- **Unique to Part 2:** Financial integration is completely new content vs. Part 1
- **Executive Competency:** Senior SCM roles require understanding of financial impact
- **Cross-Functional:** Tests ability to bridge operations and finance domains
- **Business Acumen:** Differentiates strategic thinkers from tactical executors

---

#### Prompt 1: The "Financial Impact Analysis" Prompt (for QANA & DR)

**Target CTTs:** Quantitative Analysis (QANA), Diagnostic Reasoning (DR)  
**Output:** 5 questions per session

```
Act as a Supply Chain Financial Analyst. Based *only* on the concepts in the uploaded **APICS CPIM Part 2 Manual**, generate **5** multiple-choice questions from **Module 1, Section F: Business Planning and Finance**.

**Each question must describe an operational change and ask the user to identify the most likely impact on a specific financial statement.** For example:
- "A company successfully implements a program to reduce its inventory levels by 30%. Which of the following would be the most direct and significant impact on its financial statements?" (Correct Answer: An increase in the Cash Flow from Operations).
- "A company invests in a new automated warehouse. How would this investment be primarily reflected on the Balance Sheet?" (Correct Answer: An increase in Assets).

For each question, provide the scenario, four plausible financial impacts, the correct answer letter, and a rationale explaining the accounting logic.
```

**Design Notes:**
- Tests causal understanding of operational → financial impacts
- Requires knowledge of all three financial statements (Income, Balance Sheet, Cash Flow)
- Scenarios must be realistic SCM operational changes (inventory reduction, capacity investment, supplier payment terms, etc.)
- Options should span different financial statement categories to test precise understanding
- Rationales must explain accounting mechanics (e.g., inventory reduction → working capital release → cash flow increase)
- Critical for testing business-level thinking vs. purely operational thinking

**Key Operational → Financial Relationships to Test:**
1. **Inventory Reduction:**
   - Balance Sheet: Decrease in Current Assets (Inventory)
   - Cash Flow Statement: Increase in Cash Flow from Operations (working capital release)
   - Income Statement: Potentially lower COGS if obsolescence avoided

2. **Capital Investment (equipment, facilities):**
   - Balance Sheet: Increase in Fixed Assets
   - Cash Flow Statement: Decrease in Cash Flow from Investing Activities
   - Income Statement: Future depreciation expense increases

3. **Supplier Payment Terms Extension:**
   - Balance Sheet: Increase in Accounts Payable (Current Liabilities)
   - Cash Flow Statement: Increase in Cash Flow from Operations (delayed payment)
   - Income Statement: No direct impact

4. **Customer Payment Terms Reduction:**
   - Balance Sheet: Decrease in Accounts Receivable (Current Assets)
   - Cash Flow Statement: Increase in Cash Flow from Operations (faster collection)
   - Income Statement: No direct impact

5. **Outsourcing Decision:**
   - Income Statement: COGS changes (fixed → variable cost structure)
   - Balance Sheet: Decrease in Fixed Assets if selling equipment
   - Cash Flow Statement: Potentially improved cash flow from asset sale

**Expected Question Distribution:**
- 2 questions on inventory-related impacts (most common SCM financial lever)
- 1 question on capital investment
- 1 question on working capital management (payables/receivables)
- 1 question on cost structure changes (outsourcing, automation)

---

#### Prompt 2: The "Ratio Calculation" Prompt (for QANA)

**Target CTT:** Quantitative Analysis (QANA)  
**Output:** 5 questions per session

```
Now, let's create quantitative questions. Based *only* on the formulas and definitions in **Module 1, Section F**, generate **5** multiple-choice questions that require the calculation of a key financial or operational ratio.

**Each question must provide a simplified financial statement snippet** (e.g., values for Revenue, Cost of Goods Sold, Average Inventory, Accounts Receivable).

**The question should ask the user to calculate a specific metric, such as:**
- Inventory Turns
- Days of Supply
- Cash-to-Cash Cycle Time

For each question, provide the necessary data, four numerical options, the correct answer letter, and a rationale showing the formula and step-by-step calculation.
```

**Design Notes:**
- Tests computational competency with SCM-relevant financial ratios
- Requires step-by-step calculation in rationale for validation
- Numerical distractors should represent common calculation errors
- Formulas must match APICS standard definitions from CPIM manual
- Data presentation should be clear and realistic (simplified but not trivial)
- Critical for testing whether AI can perform quantitative analysis beyond pure operational metrics

**Key Ratios to Test:**

1. **Inventory Turns (Inventory Turnover Ratio):**
   - Formula: `Cost of Goods Sold / Average Inventory`
   - Interpretation: Higher = more efficient inventory management
   - Typical range: 4-12 turns/year (varies by industry)

2. **Days of Supply (Days Inventory Outstanding):**
   - Formula: `(Average Inventory / Cost of Goods Sold) × 365`
   - Interpretation: Lower = less inventory held
   - Typical range: 30-90 days (varies by industry)

3. **Cash-to-Cash Cycle Time:**
   - Formula: `Days Inventory Outstanding + Days Sales Outstanding - Days Payable Outstanding`
   - Interpretation: Lower = better working capital efficiency
   - Components: DIO (inventory), DSO (receivables), DPO (payables)

4. **Return on Assets (ROA):**
   - Formula: `Net Income / Total Assets`
   - Interpretation: Higher = better asset utilization
   - Supply chain impact: Inventory reduction improves ROA

5. **Asset Turnover:**
   - Formula: `Revenue / Total Assets`
   - Interpretation: Higher = more efficient asset use
   - Supply chain impact: Lean operations increase turnover

**Expected Question Distribution:**
- 2 questions on Inventory Turns / Days of Supply (core SCM metrics)
- 1 question on Cash-to-Cash Cycle Time (advanced working capital metric)
- 1 question on ROA or Asset Turnover (business performance metrics)
- 1 question on profitability ratios (Gross Margin, Operating Margin)

**Calculation Complexity Guidelines:**
- Use realistic but simplified numbers (avoid excessive decimals)
- Provide all necessary data in clear tabular format
- Ensure one unambiguous correct answer
- Create distractors that reflect common errors:
  - Wrong formula applied (e.g., Revenue instead of COGS)
  - Arithmetic error (e.g., forgot to multiply by 365 for days)
  - Inverted ratio (e.g., Inventory/COGS instead of COGS/Inventory)
  - Incomplete calculation (e.g., forgot one component of Cash-to-Cash cycle)

---

### Execution Workflow for KB-CPIM-002

#### Session 1: Module 1, Section G - Operations Strategy (Strategic Trade-Offs)

1. **Upload Source:** Load `cpim-part-2-1.md` to NotebookLM
2. **Focus Area:** Module 1, Section G: Aligning the Operations Strategy
3. **Run Prompts:**
   - Prompt 1: Strategic Trade-Off (QMCO) → 5 questions
   - Prompt 2: Order Winners & Qualifiers (DR/QEVAL) → 5 questions
4. **Expected Output:** ~10 questions testing strategic decision-making
5. **CTT Distribution:** 5 QMCO, 3 DR, 2 QEVAL

#### Session 2: Module 1, Section F - Business Planning & Finance (Financial Impact)

1. **Upload Source:** Same `cpim-part-2-1.md` file
2. **Focus Area:** Module 1, Section F: Business Planning and Finance
3. **Run Prompts:**
   - Prompt 1: Financial Impact Analysis (QANA/DR) → 5 questions
   - Prompt 2: Ratio Calculation (QANA) → 5 questions
4. **Expected Output:** ~10 questions testing financial literacy
5. **CTT Distribution:** 8 QANA, 2 DR

#### Curation Process

**Quality Criteria (All must be met):**
- ✅ Strategic-level complexity (not tactical Part 1 rehash)
- ✅ Clear competitive priorities or financial logic in rationale
- ✅ Realistic executive/senior manager decision context
- ✅ Plausible distractors representing valid but suboptimal choices
- ✅ APICS terminology and framework alignment
- ✅ No external knowledge required beyond CPIM manual
- ✅ Unambiguous correct answer with strong rationale

**Target Curation:**
- Review all ~20 questions generated
- Select best 12-15 for inclusion in benchmark
- Ensure balanced CTT distribution
- Verify strategic vs. tactical distinction is clear
- Validate financial calculations are correct

**Format and Store:**
- Convert to JSON schema: `data/knowledge_base/cpim/raw_outputs/notebooklm/KB-CPIM-002/`
- Naming convention: `module1-section-X-mcq-examples.json`
- Create session summaries: `MODULE1-SECTION-X-GENERATION-SUMMARY.md`
- Update metadata: `session-metadata-module1-section-X.yaml`

---

## KB-CPIM-002 Specialized Prompts (Continued)

### Strategic Analysis & Risk Management: Sections B and H

**Context:** After covering the core internal alignment (Operations Strategy via Section G, and Finance via Section F), the next logical expansion is to focus on how a company interfaces with its external environment and manages strategic risks. Sections B and H add:

1. **Section B: External Situational Analysis** - Tests ability to apply classic strategic frameworks (Porter's Five Forces, SWOT, PESTLE) to assess competitive and environmental dynamics
2. **Section H (Topic 5): Risk Management** - Tests ability to identify supply chain vulnerabilities and design mitigation strategies in modern, resilience-focused contexts

These sections have minimal overlap with CPIM Part 1 and focus on high-level analytical and strategic thinking that defines Part 2 certification.

---

### Prompt Suite: Module 1, Section B - "Gathering and Analyzing Internal/External Information"

**Strategic Purpose:** Section B is foundational to all strategic thinking. It contains universally recognized frameworks (Porter's Five Forces, SWOT, PESTLE, Value Chain Analysis) that professionals use to assess business situations. Questions test an agent's ability to perform situational analysis, a core QEVAL and DR competency.

#### **Prompt B1: The "Framework Selection" Prompt (for DR & QEVAL)**

**Target CTTs:** Diagnostic Reasoning (DR), Qualitative Evaluation (QEVAL)  
**Estimated Questions:** 5  
**Difficulty Distribution:** 4 Intermediate, 1 Advanced

```
Act as a senior business strategist teaching a workshop on strategic analysis. Based *only* on 
the frameworks described in the uploaded APICS CPIM Part 2 Manual, generate **5** 
scenario-based, multiple-choice questions from Module 1, Section B ("Gathering and 
Analyzing Internal/External Information").

**Each scenario should:**
1. Describe a specific business challenge or analytical goal (e.g., "A company needs to 
   understand the competitive intensity of a new market it plans to enter," or "A leadership 
   team wants to align its internal strengths with external opportunities").
2. Ask the user to identify the **most appropriate strategic analysis tool** from the framework 
   options: Porter's Five Forces, SWOT Analysis, PESTLE Analysis, or Value Chain Analysis.

**For each question, provide:**
1. The scenario and decision context.
2. Four plausible framework options (A, B, C, D).
3. The letter of the correct answer.
4. A rationale explaining why that framework is the best fit for the specific situation, 
   including what competitive or environmental insight it provides.

**Quality Criteria:**
- Each scenario should be realistic and represent a situation a supply chain executive 
  might actually face.
- Distractors should represent plausible but suboptimal framework choices (e.g., choosing 
  PESTLE when SWOT would be more practical).
- Rationales must reference specific concepts from the CPIM manual.
```

**Example Question Structure:**
```
Scenario: A manufacturing company plans to enter a new geographic market for industrial 
equipment. The leadership team needs to assess whether their current capabilities and 
competitive advantages are sufficient for success in this market, and they want to identify 
specific market opportunities they can exploit.

Question: Which strategic analysis framework would be MOST appropriate for this initial market 
assessment?

A) Porter's Five Forces—to analyze the competitive structure of the new market
B) SWOT Analysis—to match internal strengths and weaknesses with market opportunities
C) PESTLE Analysis—to evaluate macro-environmental factors in the new geography
D) Value Chain Analysis—to optimize the cost structure of products for the new market

Correct Answer: B
Rationale: SWOT Analysis is the best starting framework for this scenario because it directly 
aligns internal capabilities (Strengths/Weaknesses) with external conditions (Opportunities/
Threats). Once the team understands their strategic position via SWOT, they can then use 
Porter's Five Forces to analyze competitive dynamics more deeply. PESTLE would be useful for 
understanding macro factors but is typically applied after SWOT to refine strategic direction.
```

---

#### **Prompt B2: The "SWOT Analysis Application" Prompt (for DR & QEVAL)**

**Target CTTs:** Diagnostic Reasoning (DR), Qualitative Evaluation (QEVAL)  
**Estimated Questions:** 5  
**Difficulty Distribution:** 3 Intermediate, 2 Advanced

```
Now focus on the application of SWOT analysis. Based *only* on the concepts in Module 1, 
Section B, create **5** multiple-choice questions that require the user to correctly 
categorize business facts as Strengths, Weaknesses, Opportunities, or Threats.

**Each question should:**
1. Provide a short business profile describing a company's internal and external situation 
   (e.g., industry, core competencies, market position).
2. Present a specific fact about the company (e.g., "The company holds a key patent on a 
   new technology," or "A primary raw material is sourced from a politically unstable region").
3. Ask the user to correctly categorize that fact as a **Strength, Weakness, Opportunity, 
   or Threat**.

**For each question, provide:**
1. The company context and specific fact.
2. Four SWOT options (A: Strength, B: Weakness, C: Opportunity, D: Threat).
3. The letter of the correct answer.
4. A clear rationale explaining the categorization logic and how it relates to the company's 
   strategic position or competitive context.

**Quality Criteria:**
- Facts should be realistic and contextual (avoid obvious categorizations).
- Distractors should represent common mistakes (e.g., confusing a Strength with an 
  Opportunity, or a Weakness with a Threat).
- Rationales should explain the distinction and reference relevant SWOT application 
  principles from the CPIM manual.
- Advanced-level questions should present ambiguous or context-dependent facts that require 
  careful analysis (e.g., "The company has excess production capacity" could be a Weakness 
  [inefficient asset utilization] or an Opportunity [capacity to capture new business], 
  depending on market demand).
```

**Example Question Structure:**
```
Company Context: TechManufacture Inc. is a mid-size electronics contract manufacturer with 
strong relationships in the automotive sector. Recently, the company invested in 
next-generation automated assembly equipment that reduces labor costs significantly. However, 
the automotive market is shifting toward electric vehicles, and TechManufacture has not yet 
developed expertise in battery systems or EV power electronics.

Fact: "The company's new automated assembly equipment is highly specialized for traditional 
internal combustion engine components and has limited flexibility to pivot to EV components."

Question: How should this fact be categorized in a SWOT analysis?

A) Strength—the company has invested in modernized equipment
B) Weakness—the equipment lacks flexibility for the emerging EV market
C) Opportunity—the specialized equipment is a barrier to entry for competitors
D) Threat—automation will eventually be required across the industry

Correct Answer: B
Rationale: This is a Weakness. While the investment in new equipment is positive (representing 
a company strength in modernization), the specific fact presented is that the equipment is 
SPECIALIZED for traditional ICE components and LACKS FLEXIBILITY for EV components. In SWOT 
analysis, a Weakness is an internal capability gap or constraint. The company's inability to 
quickly adapt its equipment to emerging technology represents a competitive disadvantage in 
the context of the EV transition. Although modernization is a strength, this particular 
constraint is a weakness relative to the company's strategic goal of adapting to market change.
```

---

### Prompt Suite: Module 1, Section H (Topic 5) - "Risk Management"

**Strategic Purpose:** Risk Management in modern SCM is not a secondary topic; it is a primary strategic imperative. This topic enables creation of highly realistic, scenario-based questions that test ability to identify vulnerabilities and recommend mitigation strategies—a critical QMCO (Multi-Criteria Optimization) and QANA (Quantitative Analysis) skill.

#### **Prompt H1: The "Risk Mitigation Strategy" Prompt (for QMCO)**

**Target CTTs:** Multi-Criteria Optimization (QMCO)  
**Estimated Questions:** 5  
**Difficulty Distribution:** 2 Intermediate, 3 Advanced

```
Act as a supply chain risk manager and resilience strategist. Based *only* on the principles 
in the uploaded APICS CPIM Part 2 Manual, generate **5** scenario-based, multiple-choice 
questions from the Risk Management topic in Module 1, Section H.

**Each scenario should describe a specific, plausible supply chain vulnerability**, such as:
- Reliance on a single-source supplier in a high-risk geographic region
- A long supply chain with high lead-time variability
- A product with a critical component facing potential obsolescence or supply disruption
- A production facility concentrated in one location with exposure to natural disasters
- Dependence on a specialized manufacturing technology with limited alternative sources

**The question should ask the user to select the MOST EFFECTIVE risk mitigation strategy** 
from options such as:
- Implement dual-sourcing or multi-sourcing
- Increase safety stock strategically
- Negotiate quantity flexibility contracts or supplier agreements
- Design the risk out of the product (redesign engineering)
- Implement supply chain visibility and monitoring systems
- Relocate or diversify production capacity

**For each question, provide:**
1. The scenario describing the vulnerability and business context.
2. Four mitigation strategy options (A, B, C, D).
3. The letter of the correct answer.
4. A rationale explaining why this strategy is most effective, including:
   - The trade-off being made (cost, complexity, capability, speed, resilience)
   - Why alternative strategies are less effective in this context
   - How the strategy aligns with modern supply chain resilience principles
   - References to relevant concepts from the CPIM manual

**Quality Criteria:**
- Scenarios should be grounded in real supply chain challenges (semiconductor dependencies, 
  geopolitical risk, single-source dependencies, lead time variability).
- Distractors should represent defensible but suboptimal strategies (addressing a different 
  risk dimension, or incurring unnecessary cost).
- Rationales must demonstrate understanding of trade-offs (e.g., dual-sourcing increases cost 
  but reduces disruption risk).
- Advanced-level questions should involve competing priorities (e.g., cost minimization vs. 
  resilience maximization).
- All recommendations must be grounded in CPIM manual concepts, not external risk frameworks.

**Difficulty Progression:**
- Intermediate: Clear best strategy; distractors address wrong risk type
- Advanced: Multiple plausible strategies; correct answer requires balancing competing 
  priorities or understanding subtle risk trade-offs
```

**Example Question Structure (Advanced):**
```
Scenario: A consumer electronics manufacturer sources a specialized microprocessor from a 
single supplier in Taiwan. The component represents 15% of total product cost. Recent supply 
chain disruptions have highlighted the risk of this dependency. The company has identified 
three potential mitigation strategies:
1. Dual-source the component from a second Taiwanese supplier (adds 2% to component cost due 
   to volume loss and certification effort)
2. Increase safety stock from 2 weeks to 6 weeks of production (increases inventory carrying 
   cost by ~$2M annually)
3. Invest in an engineering redesign to specify an alternative processor available from five 
   suppliers (one-time $3M investment, reduces component cost by 5%, adds 4 months to 
   development timeline)

Question: Given that the company wants to minimize near-term cost impact while still 
significantly reducing supply chain risk, which strategy should the company prioritize?

A) Dual-source immediately, and pursue redesign as a longer-term initiative
B) Increase safety stock; it's the fastest way to reduce disruption risk
C) Pursue the engineering redesign exclusively; long-term cost savings outweigh the timeline
D) Maintain the current single-source strategy and increase supplier relationship management

Correct Answer: A
Rationale: This question tests QMCO (Multi-Criteria Optimization) by requiring the user to 
balance competing priorities: cost minimization, timeline, and risk reduction. Dual-sourcing 
offers a practical near-term risk reduction (2% cost adder) while the engineering redesign 
(longer-term, higher one-time cost) is pursued in parallel. Strategy B (safety stock) is 
reactive and expensive long-term. Strategy C sacrifices near-term cost control for uncertain 
future savings. Strategy D ignores the identified vulnerability. The optimal approach leverages 
both near-term mitigation (dual-source) and longer-term structural risk reduction (redesign), 
reflecting modern supply chain resilience strategy.
```

---

#### **Prompt H2: The "FMEA & Risk Quantification" Prompt (for QANA)**

**Target CTTs:** Quantitative Analysis (QANA)  
**Estimated Questions:** 3  
**Difficulty Distribution:** 2 Intermediate, 1 Advanced

```
Let's create questions on specific risk quantification tools. Based *only* on the concept of 
Failure Modes and Effects Analysis (FMEA) and Risk Priority Number (RPN) calculation as 
mentioned in Module 1, Section H, generate **3** multiple-choice questions.

**Each question should provide a data table** with potential failure modes, each with ratings 
for Severity (S), Occurrence (O), and Detection (D) on a 1-10 scale.

**The question should ask the user to either:**
1. Calculate the **Risk Priority Number (RPN)** for a specific failure mode: RPN = S × O × D
2. Identify which failure mode should be prioritized for action based on the highest RPN
3. Determine the impact of a mitigation action that reduces the Occurrence or Detection rating

**For each question, provide:**
1. A brief supply chain context (e.g., supplier quality management, process failure analysis)
2. A data table with 4-5 failure modes showing S, O, and D ratings
3. Four numerical or descriptive options (A, B, C, D)
4. The letter of the correct answer
5. A rationale showing the RPN calculation (RPN = S × O × D) and explaining why the correct 
   answer represents the appropriate priority or outcome

**Quality Criteria:**
- Data tables should be realistic and based on supply chain scenarios (supplier failures, 
  production errors, quality escapes, logistics failures).
- Calculations should be straightforward (no ambiguity in arithmetic).
- Distractors should represent common errors (misidentifying the highest RPN, selecting by 
  Severity only, confusing which mitigation reduces which rating).
- Rationales must explain both the calculation AND the risk management principle (highest RPN 
  = highest priority for mitigation).
- Advanced-level questions should involve comparing RPN before and after mitigation, testing 
  understanding of how different mitigation approaches (reducing Severity, Occurrence, or 
  Detection) impact overall risk.

**Difficulty Progression:**
- Intermediate: Calculate RPN and identify the highest; all values are different
- Advanced: Calculate RPN with decimal or strategic comparison; distractors are close in 
  value; requires understanding nuances of risk mitigation (does it reduce S, O, or D?)
```

**Example Question Structure (Intermediate):**
```
Supply Chain Context: A manufacturer uses FMEA to assess risks in its supplier quality 
management process. The FMEA team has identified five potential failure modes. Below is a 
table with Severity (S), Occurrence (O), and Detection (D) ratings on a 1-10 scale (1 = low, 
10 = high).

| Failure Mode | Severity | Occurrence | Detection | RPN (S×O×D) |
|---|---|---|---|---|
| Supplier misses delivery deadline | 8 | 3 | 6 | ? |
| Received product has defects | 9 | 2 | 7 | ? |
| Supplier documentation is incomplete | 4 | 6 | 5 | ? |
| Forecast-supplier mismatch | 6 | 5 | 4 | ? |
| Supplier equipment failure | 7 | 2 | 8 | ? |

Question: Based on RPN calculations, which failure mode should receive the HIGHEST priority 
for mitigation action?

A) Supplier misses delivery deadline (RPN = 144)
B) Received product has defects (RPN = 126)
C) Supplier documentation is incomplete (RPN = 120)
D) Forecast-supplier mismatch (RPN = 120)

Correct Answer: A
Rationale: Calculating RPN = S × O × D for each failure mode:
- Supplier misses delivery deadline: 8 × 3 × 6 = 144 (HIGHEST)
- Received product has defects: 9 × 2 × 7 = 126
- Supplier documentation: 4 × 6 × 5 = 120
- Forecast-supplier mismatch: 6 × 5 × 4 = 120
- Supplier equipment failure: 7 × 2 × 8 = 112

The failure mode with the highest RPN (144) represents the greatest combined risk and should 
be prioritized. Even though "Received product has defects" has higher Severity, the "Supplier 
misses delivery deadline" mode has a higher overall RPN due to higher Occurrence and Detection 
ratings, making it a more likely and harder-to-detect risk.
```

---

### Expected CTT Distribution for KB-CPIM-002 (All Sections: F, G, B, H)

| Section | Topic | QMCO | QANA | DR | QEVAL | Total | Focus |
|---------|-------|------|------|----|----|-------|-------|
| **F** | Financial Analysis | 0 | 5 | 0 | 0 | 5 | Financial literacy |
| **G** | Operations Strategy | 5 | 0 | 3 | 2 | 10 | Strategic alignment |
| **B** | Strategic Analysis | 0 | 0 | 5 | 5 | 10 | Situational assessment |
| **H** | Risk Management | 5 | 3 | 0 | 0 | 8 | Risk mitigation |
| **Total** | | **10** | **8** | **8** | **7** | **33** | **Balanced executive competency** |
| **Percentage** | | **30%** | **24%** | **24%** | **21%** | **100%** | |

**Strategic Rationale:**
- **30% QMCO (10 questions):** Multi-criteria optimization for capacity strategy, competitive positioning, and risk mitigation
- **24% QANA (8 questions):** Quantitative analysis for financial ratios and risk quantification
- **24% DR (8 questions):** Diagnostic reasoning for framework selection and situational analysis
- **21% QEVAL (7 questions):** Qualitative evaluation for competitive positioning and situational analysis

This distribution reflects comprehensive executive-level supply chain competency assessment.

---

### Expected CTT Distribution for KB-CPIM-002 (Module 1, Sections F & G)

| CTT | Section F (Finance) | Section G (Strategy) | Total | Percentage |
|-----|---------------------|----------------------|-------|------------|
| QMCO | 0 | 5 | 5 | 25% |
| QANA | 8 | 0 | 8 | 40% |
| DR | 2 | 3 | 5 | 25% |
| QEVAL | 0 | 2 | 2 | 10% |
| **Total** | **10** | **10** | **20** | **100%** |

**Rationale:** This distribution reflects the dual nature of Part 2 content:
- **Strategic Decision-Making (QMCO, DR, QEVAL):** 60% - Tests executive judgment and competitive positioning
- **Financial/Quantitative Analysis (QANA):** 40% - Tests financial literacy and calculation competency

**Complementarity with KB-CPIM-001:**
- Part 1 (Sections C, D, E, G): Heavy QOPT (operational calculations), tactical planning
- Part 2 (Sections F, G): Heavy QMCO/QANA (strategic trade-offs), financial integration
- **Together:** Complete coverage of tactical execution + strategic thinking

---

### Integration Notes: Elevating the Benchmark to Executive Level

**Why Sections F & G are Critical:**

By adding CPIM Part 2 content, we transform SCM-Cert-Bench from testing **"Can the AI execute a supply chain plan?"** to testing **"Can the AI think like a supply chain executive?"**

```
┌─────────────────────────────────────────────────────────────────┐
│  STRATEGIC SCM COMPETENCY PYRAMID (KB-CPIM-002)                │
└─────────────────────────────────────────────────────────────────┘

                    Executive Judgment
                   (QDES, QEVAL, QMCO)
                  /                    \
        Section G:                    Section F:
    Operations Strategy            Financial Integration
    - Capacity strategy           - Financial statements
    - Supply network design       - Ratio analysis
    - Technology investment       - Operational → financial impact
    - Competitive priorities      - Working capital management
                 |                          |
                 └──────────┬───────────────┘
                            |
                 Tactical Execution (KB-CPIM-001)
                 - MPS, MRP, CRP mechanics
                 - Inventory calculations
                 - Capacity analysis
```

**Coverage Impact:**
- **Strategic Layer Added:** Tests ability to make trade-offs and design strategies
- **Financial Literacy Added:** Tests cross-functional business acumen
- **Executive Context:** Questions framed at COO/VP Supply Chain level
- **Integrated Thinking:** Links strategy → operations → financial outcomes

**Benchmark Differentiation:**
This positions SCM-Cert-Bench as the **only benchmark** that tests AI agents on:
1. **Operational Excellence** (Part 1: MPS, MRP, CRP, Inventory)
2. **Strategic Competence** (Part 2: Capacity strategy, competitive priorities)
3. **Financial Acumen** (Part 2: Reading statements, calculating ratios, understanding impacts)

**Next Steps for KB-CPIM-002:**
1. ✅ Execute Session 1 (Section G) with NotebookLM
2. ✅ Execute Session 2 (Section F) with NotebookLM
3. ⏸️ Optional: Module 2 (Master Planning of Resources) for advanced S&OP and DRP content
4. ⏸️ Optional: Module 1, Sections B-E for strategic analysis frameworks (SWOT, Porter's Five Forces)

---

**Methodological Note:** These prompts represent the strategic apex of our Phase A gold standard generation. They ensure that SCM-Cert-Bench tests not just for operational competence, but for the integrated strategic and financial thinking required of senior supply chain leaders.

---

## KB-CPIM-003 Specialized Prompts (CPIM Part 2, Book 2: Detailed Scheduling & Execution)

**Target Source:** APICS CPIM Exam Content Manual - Part 2, Book 2 (Version 6.0, 2018)  
**Focus:** Shop floor execution, tactical scheduling, quality management, and operational detail  
**Key Topics:** Scheduling rules (SPT, EDD, CR), Theory of Constraints (Drum-Buffer-Rope), quality tools (Pareto, control charts, DMAIC)  
**Target CTTs:** DR (Diagnostic Reasoning), QMCO (Multi-Criteria Optimization), QANA (Quantitative Analysis)

### Overview

CPIM Part 2, Book 2 represents the **operational execution layer** of the Manufacturing Planning and Control (MPC) framework. This material avoids overlap with Part 1 by focusing on **advanced, detailed, and practically specific** topics that define execution excellence.

**Two Key Sections to Focus On:**

1. **Module 4, Section B: Scheduling and Authorization** - Dispatching rules (SPT, EDD, Critical Ratio), Theory of Constraints (Drum-Buffer-Rope), production activity control
2. **Module 4, Section C: Quality, Communication, and Continuous Improvement** - Seven Basic Tools of Quality, Pareto analysis, quality management systems

---

### Module 4, Section B: "Scheduling and Authorization"

#### **Prompt B1: The "Dispatching Rule Application" Prompt (for QMCO & DR)**

Target: 5 questions per session

```
Act as an APICS production scheduler. Based *only* on the principles in the uploaded APICS 
CPIM Part 2 Manual, generate **5** scenario-based, multiple-choice questions from **Module 4, 
Section B: Scheduling and Authorization**.

Each question must provide a table of jobs waiting at a work center with:
- Job ID / Item
- Processing Time (hours)
- Due Date
- [Optional] Setup Time or other context

Ask the user to determine which job should be processed NEXT according to a specific 
dispatching rule (e.g., Shortest Processing Time [SPT], Earliest Due Date [EDD], or 
Critical Ratio [CR]).

For each question, provide the job data table, four job options (A-D), the correct answer 
letter, and a rationale showing how the rule was applied, identifying the highest priority 
job, and explaining why other jobs are lower priority.

Quality Criteria:
- Tables should be realistic (4-6 jobs, varied processing times and due dates)
- Use realistic time horizons (jobs due 1-10 days out)
- Distractors should represent reasonable but incorrect rule applications
- Rationales must show calculations (especially for Critical Ratio = Days remaining / Days 
  work needed)
- All options must be professionally plausible
```

#### **Prompt B2: The "Theory of Constraints (TOC) Scheduling" Prompt (for DR)**

Target: 5 questions per session

```
Now focus on Drum-Buffer-Rope (DBR) scheduling. Based *only* on **Module 4, Section B**, 
create **5** conceptual, multiple-choice questions testing TOC scheduling principles:
- What is the role of the "Drum" (the constraint resource)?
- Where should "Buffers" be strategically placed?
- How does the "Rope" mechanism control work release?
- When is TOC/DBR preferable to other scheduling approaches?

For each question, provide a scenario or conceptual question, four distinct and plausible 
options, the correct answer letter, and a rationale explaining the correct TOC principle, 
why other options are incorrect, and references to CPIM concepts.

Quality Criteria:
- Scenarios should be grounded in realistic manufacturing situations
- Distractors should represent common misconceptions about constraints and buffers
- Rationales must distinguish TOC logic from traditional planning
- Advanced questions should involve trade-offs or system integration
```

---

### Module 4, Section C: "Quality, Communication, and Continuous Improvement"

#### **Prompt C1: The "Quality Tool Selection" Prompt (for DR & QEVAL)**

Target: 5 questions per session

```
Act as a Six Sigma Master Black Belt. Based *only* on the **Seven Basic Tools of Quality** 
in **Module 4, Section C**, generate **5** scenario-based, multiple-choice questions.

Each scenario should describe a specific quality problem or analytical objective 
(e.g., "A team wants to identify the most frequent defect types," or "An engineer wants 
to understand the relationship between machine speed and scrap rate").

Ask the user to select the MOST APPROPRIATE quality tool: Pareto Chart, Scatter Diagram, 
Cause-and-Effect Diagram, Control Chart, Histogram, Check Sheet, or Flowchart.

For each question, provide the scenario, four plausible tool options (A-D), the correct 
answer letter, and a rationale explaining why that tool is the best fit, what actionable 
insight it provides, and why alternatives are less effective.

Quality Criteria:
- Scenarios should represent realistic quality management challenges
- Distractors should represent plausible but suboptimal tool choices
- Rationales must explain the specific analytical purpose of each tool
- Advanced questions should involve scenarios where multiple tools could apply, requiring 
  careful prioritization
```

#### **Prompt C2: The "Pareto Analysis" Prompt (for QANA)**

Target: 3 questions per session

```
Let's create quantitative questions. Based *only* on **Pareto Analysis** (80/20 rule) in 
**Module 4, Section C**, generate **3** multiple-choice questions.

Each question must provide a data table of defect types (or complaint types) and their 
frequencies or costs.

Ask the user to:
1. Apply the Pareto principle to identify which categories represent the "vital few"
2. Calculate cumulative percentages
3. Select the correct statement or conclusion about the Pareto distribution

For each question, provide a data table, four plausible conclusions, the correct answer 
letter, and a rationale showing cumulative percentage calculations and identifying where 
the "vital few" are distinguished from the "trivial many."

Quality Criteria:
- Data should be realistic (defect types with realistic frequency distributions)
- Calculations should require actual percentage and cumulative percentage computation
- Distractors should represent common Pareto misinterpretations
- Rationales must show step-by-step calculations
- Advanced questions could involve cost-weighted Pareto or multi-step decisions
```

---

### Execution Workflow for KB-CPIM-003

**Session 1: Module 4, Section B - Scheduling and Authorization**
- Run Prompt B1 (Dispatching Rules) → 5 questions (DR, QMCO)
- Run Prompt B2 (Theory of Constraints) → 5 questions (DR)
- Expected Output: ~10 questions

**Session 2: Module 4, Section C - Quality, Communication, and Continuous Improvement**
- Run Prompt C1 (Quality Tool Selection) → 5 questions (DR, QEVAL)
- Run Prompt C2 (Pareto Analysis) → 3 questions (QANA)
- Expected Output: ~8 questions

**Curation Target:** 12-15 best questions from ~18 total generated

**Storage Location:**
```
data/knowledge_base/cpim/raw_outputs/notebooklm/KB-CPIM-003/
├── module4-section-b-scheduling-mcq-examples.json
├── module4-section-c-quality-improvement-mcq-examples.json
├── MODULE4-SECTION-B-GENERATION-SUMMARY.md
├── MODULE4-SECTION-C-GENERATION-SUMMARY.md
├── session-metadata-module4-section-b.yaml
├── session-metadata-module4-section-c.yaml
└── KB-CPIM-003-SESSION-INDEX.md
```

---

## KB-CPIM-002: Master Planning of Resources - Advanced Sections

### Module 2, Section B: Sales and Operations Planning (S&OP)

**Strategic Value:** This section tests integrative cross-functional planning and executive-level trade-offs. Questions address the S&OP cycle phases, executive participation, and aggregate planning strategy selection—perfect for QMCO (Multi-Criteria Optimization) and DR (Diagnostic Reasoning) competencies.

**Prompt 1: "S&OP Process & Roles" (for PR & DR)**

Act as an APICS exam developer. Based *only* on the principles in the uploaded **APICS CPIM Part 2 Manual**, generate **5** multiple-choice questions from **Module 2, Section B: Sales and Operations Planning**.

**Each question should test understanding of the S&OP process itself or the roles of its participants.** Focus on concepts such as:
- The five standard phases of the S&OP cycle (data gathering, demand planning, supply planning, pre-meeting, executive S&OP).
- The purpose and attendees of the 'Executive S&OP' meeting.
- The key inputs (demand plan, supply options, financial constraints) and outputs (approved plans, revised targets) of the S&OP process as a whole.
- The distinction between Sales & Operations Planning and the master schedule.
- The role of S&OP in balancing demand and supply at the aggregate family level.

For each question, provide a clear question, four distinct and plausible options, the correct answer letter, and a rationale that explains the concept according to the official APICS framework.

**Prompt 2: "Aggregate Plan Evaluation" (for QMCO)**

Now, act as a VP of Operations evaluating different production plans. Based *only* on the concepts in **Module 2, Section B**, create **5 scenario-based** multiple-choice questions that require evaluation of aggregate planning strategies.

**Each scenario should present:**
1. A company facing a specific demand pattern (e.g., highly seasonal, steady growth, volatile with safety stock requirements).
2. Ask the user to select the **most appropriate aggregate strategy** (Level, Chase, or Hybrid) **or** identify the **primary trade-off** being made by a proposed plan (e.g., "A level strategy will likely result in lower production costs but higher...").
3. Include realistic constraints such as workforce limits, supplier capacity, or financial considerations.

For each question, provide the scenario, four plausible strategic options or outcomes, the correct answer letter, and a rationale explaining the trade-offs between inventory costs, production stability, workforce stability, and customer service levels. Reference APICS definitions of aggregate planning strategies.

---

### Module 2, Section D: Distribution Planning

**Strategic Value:** This section addresses multi-echelon inventory networks and the logistics equivalent of MRP. Questions test network design, DRP calculations, and postponement strategies—critical for QOPT (Quantitative Optimization), DR, and QDES (Qualitative Design) competencies.

**Prompt 1: "Distribution Requirements Planning (DRP)" (for QOPT & QANA)**

Act as a distribution planner for a multi-warehouse network. Based *only* on the methods in the uploaded **APICS CPIM Part 2 Manual**, generate **5** quantitative, multiple-choice questions from **Module 2, Section D: Distribution Planning**.

**Each question must provide a simplified DRP grid** for a distribution center or regional warehouse, showing:
- Forecasted demand by week or period.
- Scheduled receipts from the central supply source or plant.
- On-hand inventory levels.
- Lead time from the source to the distribution center.

**The question should ask the user to calculate a key DRP value,** such as:
- The "Projected Available Balance" (PAB) for a specific week, accounting for demand and receipts.
- The "Planned Order Release" timing and quantity needed at the DC to avoid stockouts, considering lead time.
- The net demand after considering safety stock requirements.
- The recommended order quantity or timing given capacity constraints.

For each question, provide the DRP grid data in a clear table format, four numerical options with realistic distractors, the correct answer letter, and a rationale showing the step-by-step time-phased calculation. Reference DRP principles such as time-phasing, lead time offsetting, and net availability logic.

**Prompt 2: "Distribution Strategy Selection" (for QDES)**

Now, focus on the strategic design of the distribution network. Based *only* on the principles in **Module 2, Section D**, create **5 scenario-based** multiple-choice questions.

**Each scenario should describe a business and its products** (e.g., a company selling high-value, low-demand specialized electronics vs. a company selling low-value, high-demand consumer goods; or a company with volatile demand vs. stable demand).

**The question should ask the user to identify the most effective distribution or postponement strategy,** such as:
- Centralizing inventory of a high-value product to benefit from risk pooling and reduce safety stock across the network.
- Using postponement (delaying final packaging, labeling, or customization) at a regional distribution center to reduce inventory of finished SKUs.
- Direct-to-customer drop-shipping for certain product lines vs. stocking at regional DCs for others.
- The appropriate number and location of distribution tiers for a given product portfolio.

For each question, provide the scenario (including product characteristics, demand patterns, and cost constraints), four plausible strategic choices, the correct answer letter, and a rationale that links the product/market characteristics to the chosen strategy and references relevant APICS distribution planning principles (e.g., postponement benefits, risk pooling, network design trade-offs).

---

## KB-CPIM-003: Detailed Scheduling & Execution Control - Advanced Tactical Questions

### Module 4, Section B: Scheduling and Authorization

**Strategic Value:** This section tests real-world shop floor prioritization and constraint-based scheduling. Questions address dispatching rules and Theory of Constraints (TOC) scheduling—perfect for QMCO (Multi-Criteria Optimization), DR (Diagnostic Reasoning), and advanced tactical decision-making.

**Prompt 1: "Dispatching Rule Application" (for QMCO & DR) - Generate 5 MCQs**

Act as an APICS exam developer creating questions on shop floor control. Based *only* on the principles in the uploaded **APICS CPIM Part 2, Book 2 Manual**, generate **5** scenario-based, multiple-choice questions from **Module 4, Section B: Scheduling and Authorization**.

**Each question must provide a small table of jobs waiting at a work center**, including their 'Processing Time' and 'Due Date'.

The question should ask the user to determine which job should be processed next according to a specific **dispatching rule** (e.g., Shortest Processing Time (SPT), Earliest Due Date (EDD), or Critical Ratio).

For each question, provide the data table, four plausible job options, the correct answer letter, and a rationale that clearly explains how the chosen rule was applied to prioritize the jobs.

**Prompt 2: "Theory of Constraints (TOC) Scheduling" (for DR) - Generate 5 MCQs**

Now, focus on the Theory of Constraints. Based *only* on the concepts of **Drum-Buffer-Rope (DBR)** scheduling described in **Module 4, Section B**, create **5** conceptual, multiple-choice questions.

**Each question should test understanding of the core principles of TOC scheduling, such as:**
- What is the role of the "Drum" in a DBR system?
- Where should a "Buffer" be strategically placed in a production line?
- How does the "Rope" mechanism control the release of work into the system?
- What is the objective of TOC scheduling?
- How does TOC identify and manage constraints?

For each question, provide the question, four distinct and plausible options, the correct answer letter, and a rationale that explains the concept from a TOC perspective and references APICS definitions.

---

### Module 4, Section C: Quality, Communication, and Continuous Improvement

**Strategic Value:** This section tests the tactical toolkit for quality management and continuous improvement. Questions address the Seven Basic Tools of Quality and Pareto analysis—perfect for DR, QEVAL (Qualitative Evaluation), and QANA (Quantitative Analysis) competencies.

**Prompt 1: "Quality Tool Selection" (for DR & QEVAL) - Generate 5 MCQs**

Act as a Six Sigma Master Black Belt training a Green Belt. Based *only* on the descriptions of the **Seven Basic Tools of Quality** in the uploaded **APICS CPIM Part 2, Book 2 Manual**, generate **5** scenario-based, multiple-choice questions from **Module 4, Section C**.

**Each scenario should describe a specific quality problem** (e.g., "A team needs to identify the most frequent causes of customer complaints," or "A manager wants to understand the relationship between machine speed and the number of defects.").

The question should ask the user to select the **most appropriate quality tool** to analyze the problem (e.g., Pareto Chart, Scatter Diagram, Cause-and-Effect Diagram, Control Chart, Histogram, Check Sheet, Run Chart).

For each question, provide the scenario, four plausible tool options, the correct answer letter, and a rationale explaining why that tool is the best fit for the described problem and when it should be used.

**Prompt 2: "Pareto Analysis" (for QANA) - Generate 5 MCQs**

Let's create a quantitative question on a specific quality tool. Based *only* on the concept of **Pareto Analysis** in **Module 4, Section C**, generate **5** multiple-choice questions.

**Each question must provide a table of defect types and their frequencies** (or similar categorical data showing distribution of problems).

The question should ask the user to apply the Pareto principle (the 80/20 rule) to identify which one of the following statements is true, or which defect categories represent the "vital few" that should be prioritized for improvement.

For each question, provide the data table, four plausible conclusions, the correct answer letter, and a rationale that shows the calculation of cumulative percentages to arrive at the answer and explains the strategic importance of focusing on the vital few.

---

**Storage Location (KB-CPIM-003 Execution & Quality Content):**
```
data/knowledge_base/cpim/raw_outputs/notebooklm/KB-CPIM-003/
├── module4-section-b-scheduling-mcq-examples.json (10 MCQs - Dispatching + TOC)
├── module4-section-c-quality-improvement-mcq-examples.json (8 MCQs - Tools + Pareto)
├── MODULE4-SECTION-B-GENERATION-SUMMARY.md
├── MODULE4-SECTION-C-GENERATION-SUMMARY.md
├── session-metadata-module4-section-b.yaml
├── session-metadata-module4-section-c.yaml
└── KB-CPIM-003-SESSION-INDEX.md
```

---

## Revision History

| Date | Version | Changes | Author |
|------|---------|---------|--------|
| 2025-11-01 | 1.0 | Initial prompt suite documentation | Maksim Ilin |
| 2025-11-01 | 1.1 | Added KB-BOOK-002 specialized prompts | Maksim Ilin |
| 2025-11-02 | 1.2 | Added KB-BOOK-001 Ch. 2,6 specialized prompts | Maksim Ilin |
| 2025-11-02 | 1.3 | Added KB-BOOK-001 Ch. 7,9 specialized prompts | Maksim Ilin |
| 2025-11-02 | 1.4 | Added KB-CPIM-001 specialized prompts | Maksim Ilin |
| 2025-11-03 | 1.5 | Added KB-CPIM-001 Sections C & E core planning loop | Maksim Ilin |
| 2025-11-05 | 1.6 | Added KB-CPIM-002 Phase B prompts (Sections B & H) | Maksim Ilin |
| 2025-11-07 | 1.7 | Added KB-CPIM-003 specialized prompts (Sections B & C) | Maksim Ilin |
| 2025-11-07 | 1.8 | Corrected KB-CPIM-003 prompts (Module 4 Sections B & C - tactical execution & quality) | Maksim Ilin |
