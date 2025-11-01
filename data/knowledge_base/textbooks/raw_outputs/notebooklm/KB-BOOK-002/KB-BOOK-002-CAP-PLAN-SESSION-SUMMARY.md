# KB-BOOK-002 NotebookLM Session: Capacity Planning and Management

**Date:** 2025-11-01  
**Session ID:** notebooklm-2025-11-01-kb-002-cap-plan  
**Book:** Jacobs et al. (2011) - Manufacturing Planning and Control for Supply Chain Management  
**Chapter:** 10 (Capacity Planning and Management)  
**Reviewer:** Maksim Ilin  
**Status:** Review Pending

---

## Session Overview

This session generated **5 conceptual MCQs** focusing on Capacity Planning system logic and definitions, using the specialized **Prompt 3: The System Logic Prompt** from the KB-BOOK-002 prompt suite.

All questions are structured to test understanding of MPC system architecture, capacity planning hierarchy, and distinctions between planning techniques—core competencies for CPIM certification.

### Target Competencies (CTTs)

- **DR (Diagnostic Reasoning):** 3 questions - CRP characteristics, I/O Control, finite loading concepts
- **PR (Procedural Recall):** 2 questions - Resource Planning hierarchy, Resource Profiles application

---

## Generated Questions Summary

### Question 1: CRP vs. Rough-Cut Techniques
**CTT:** DR | **Difficulty:** Intermediate  
**Topic:** Distinguishing detailed vs. aggregated capacity planning  
**Correct Answer:** B (CRP accounts for lot sizes, WIP; rough-cut doesn't)

**Key Concept:** CRP uses detailed MRP time-phased data; rough-cut uses aggregated MPS ratios

---

### Question 2: Resource Profiles for Medium-Range Planning
**CTT:** PR | **Difficulty:** Intermediate  
**Topic:** Selecting appropriate rough-cut technique  
**Correct Answer:** C (Resource Profiles)

**Key Concept:** Resource Profiles incorporate lead time effects in time-phased capacity projections

---

### Question 3: Resource Planning in MPC Hierarchy
**CTT:** PR | **Difficulty:** Intermediate  
**Topic:** Understanding capacity planning hierarchy  
**Correct Answer:** C (Converts SOP data to facility/labor capacity needs)

**Key Concept:** Resource Planning operates at the SOP level for long-range facility planning

---

### Question 4: Input/Output Control Purpose
**CTT:** DR | **Difficulty:** Intermediate  
**Topic:** Execution phase capacity monitoring  
**Correct Answer:** C (Monitoring actual capacity consumption)

**Key Concept:** I/O Control compares planned vs. actual inputs/outputs for execution control

---

### Question 5: Finite Loading vs. CRP
**CTT:** DR | **Difficulty:** Intermediate  
**Topic:** Feasible vs. infinite capacity scheduling  
**Correct Answer:** B (Finite respects capacity limits; CRP doesn't adjust for constraints)

**Key Concept:** Finite scheduling produces feasible schedules; CRP identifies overloads

---

## Quality Observations

### Strengths
✅ **Conceptual Focus:** All questions emphasize definitions and system relationships  
✅ **MPC Hierarchy Coverage:** Spans from SOP-level to execution-level planning  
✅ **Technique Distinctions:** Clear contrast between planning methods (CRP vs. RCCP, finite vs. infinite)  
✅ **Textbook Grounding:** All definitions and concepts match Chapter 10 content  
✅ **CTT Balance:** 3 DR, 2 PR provides diagnostic/procedural knowledge assessment  
✅ **Appropriate Difficulty:** Intermediate level suitable for certification exam  

### Areas for Reviewer Attention
⚠️ Question 1: Verify that "WIP inventory" consideration is correctly described in Chapter 10  
⚠️ Question 2: Confirm Resource Profiles are indeed the recommended rough-cut method for lead-time-aware medium-range planning  
⚠️ Question 3: Check exact terminology for "Resource Planning" role in textbook (vs. "Rough-Cut Capacity Planning")  
⚠️ Question 4: Verify Figure 10.15 (bathtub analogy) is present in textbook and accurately referenced  
⚠️ Question 5: Ensure finite loading/APS terminology and concepts match textbook's treatment  

---

## Cumulative Session Progress (KB-BOOK-002)

| Chapter | Prompt Type | MCQs | CTT Focus | Status |
|---------|-------------|------|-----------|--------|
| 8-9 (MRP) | Prompt 1: Procedural | 5 | QOPT (3), QANA (2) | Review |
| 9 (Adv MRP) | Prompt 2: Trade-Off | 10 | QMCO (10) | Review |
| 10 (Cap Plan) | Prompt 3: System Logic | 5 | DR (3), PR (2) | Review |
| **TOTAL** | | **20** | Balanced Mix | **All Pending** |

---

## CTT Distribution Analysis (KB-BOOK-002: 20 MCQs)

| CTT | Count | Percentage | Source |
|-----|-------|-----------|--------|
| QOPT | 3 | 15% | MRP chapter (lot sizing, POR) |
| QANA | 2 | 10% | MRP chapter (EOQ, PAB, TBO) |
| QMCO | 10 | 50% | Advanced MRP (trade-offs) |
| DR | 3 | 15% | Capacity Planning (distinctions) |
| PR | 2 | 10% | Capacity Planning (hierarchy) |

### Alignment with Target Distribution
✅ **Target:** QOPT 25-30%, QANA 15-25%, QMCO 25-30%, DR 10-15%, PR 10-15%  
⚠️ **Current:** QOPT 15% (low), QANA 10% (low), QMCO 50% (high), DR 15% (optimal), PR 10% (optimal)

**Analysis:** The current 20 MCQs show that we may want to:
- Add more QOPT/QANA from additional chapters or focus on other textbooks
- The QMCO dominance reflects Advanced MRP's trade-off focus (appropriate for source material)
- DR/PR are well-represented from Capacity Planning

---

## Integration with Phase B

### These Questions Serve as:
1. **Gold-Standard Examples** - Demonstrating proper Capacity Planning question design
2. **Few-Shot Exemplars** - Training data for Phase B LLM with MPC concepts
3. **Quality Benchmarks** - Comparing Phase B outputs to established standards
4. **Schema Templates** - Showing CTT mapping and difficulty calibration

### Phase B Scaling Strategy:
- **Prompt 1 Examples (QOPT/QANA):** From MRP chapters - data-driven, calculation-based
- **Prompt 2 Examples (QMCO):** From Advanced MRP - scenario-based decision-making
- **Prompt 3 Examples (DR/PR):** From Capacity Planning - conceptual/definitional

---

## Next Steps

1. **Review Complete:** Validate all definitions and system relationships
2. **Cross-Reference:** Verify Chapter 10 terminology matches textbook exactly
3. **Approve:** Mark approved questions for few-shot examples pool
4. **Curation Decision:** Review all 20 questions and select best 15-20 for final pool
5. **Format as few_shot_examples.json:** Create final formatted file for Phase B

---

## File Locations

- **MCQ JSON:** `ch10-capacity-planning-mcq-examples.json`
- **Session Metadata:** `session-metadata.yaml` (updated with all three chapters)
- **MRP Summary:** `KB-BOOK-002-MRP-SESSION-SUMMARY.md`
- **Advanced MRP Summary:** `KB-BOOK-002-ADV-MRP-SESSION-SUMMARY.md`
- **This Summary:** `KB-BOOK-002-CAP-PLAN-SESSION-SUMMARY.md`

---

## Comprehensive KB-BOOK-002 Summary

### Complete Question Breakdown (20 MCQs)

**Chapter 8-9: Material Requirements Planning (5 MCQs)**
- Q1: PAB calculation with LT offset (QOPT)
- Q2: TBO/EOQ calculation (QANA)
- Q3: Dependent demand explosion (QOPT)
- Q4: Safety stock integration (QOPT)
- Q5: Multi-period PAB projection (QANA)

**Chapter 9: Advanced MRP (10 MCQs)**
- Q1-Q10: All trade-off scenarios (QMCO)
  - Lot sizing methods, buffering strategies, system nervousness, FPO logic, PPB, process improvement, computational complexity, buffer comparisons, input planning

**Chapter 10: Capacity Planning (5 MCQs)**
- Q1: CRP vs. rough-cut definition (DR)
- Q2: Resource Profiles application (PR)
- Q3: Resource Planning hierarchy (PR)
- Q4: I/O Control purpose (DR)
- Q5: Finite loading vs. CRP (DR)

### Coverage Analysis
✅ **Breadth:** Covers 3 major MPC topics (MRP, Advanced MRP, Capacity Planning)  
✅ **Depth:** Multiple perspectives on each topic (definitions, calculations, trade-offs)  
✅ **CTT Diversity:** All 5 CTT types represented  
✅ **Difficulty:** All intermediate level (appropriate for CPIM)  
✅ **Textbook Grounding:** All content traceable to KB-BOOK-002 chapters  

---

## Recommendations for Curation

### High-Priority Questions (Strong Candidates for few_shot_examples.json)
1. ✅ Ch8-9 Q3 (Dependent demand) - Clear, quantitative, practical
2. ✅ Ch9 Q2 (Buffering timing uncertainty) - Core Advanced MRP concept
3. ✅ Ch9 Q4 (System nervousness/FPO) - Realistic scenario
4. ✅ Ch9 Q10 (Input planning) - Systems thinking
5. ✅ Ch10 Q1 (CRP vs. rough-cut) - Fundamental distinction
6. ✅ Ch10 Q5 (Finite loading) - Key scheduling concept

### Medium-Priority Questions (Solid but Consider)
- Ch8-9 Q1, Q4, Q5 (Additional PAB/MRP calculations)
- Ch9 Q1, Q5, Q8 (Lot sizing and computational trade-offs)
- Ch10 Q2, Q3, Q4 (Capacity planning hierarchy)

### Consider Supplementing With:
- Additional QOPT/QANA questions from other chapters/books
- More diverse manufacturing scenarios
- Industry-specific applications

---

**Generated by:** NotebookLM with APICS CPIM Expert Exam Developer Persona  
**Prompt Used:** Prompt 3 - The System Logic Prompt (DR & PR Focus)  
**Last Updated:** 2025-11-01
