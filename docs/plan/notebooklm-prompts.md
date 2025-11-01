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

**Note:** This prompt suite represents the operationalization of ADR-003's Phase A strategy. It is a core methodological asset that ensures reproducibility and quality consistency across all textbook-based MCQ generation efforts.
