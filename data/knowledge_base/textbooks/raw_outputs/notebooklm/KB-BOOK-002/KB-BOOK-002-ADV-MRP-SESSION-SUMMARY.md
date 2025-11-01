# KB-BOOK-002 NotebookLM Session: Advanced Material Requirements Planning

**Date:** 2025-11-01  
**Session ID:** notebooklm-2025-11-01-kb-002-adv-mrp  
**Book:** Jacobs et al. (2011) - Manufacturing Planning and Control for Supply Chain Management  
**Chapter:** 9 (Advanced MRP)  
**Reviewer:** Maksim Ilin  
**Status:** Review Pending

---

## Session Overview

This session generated **10 high-quality scenario-based MCQs** focusing on Advanced MRP principles and managerial decision-making, using the specialized **Prompt 2: The Trade-Off Scenario Prompt** from the KB-BOOK-002 prompt suite.

All questions are structured to test the critical trade-offs inherent in manufacturing planning systems, reflecting the real-world decisions faced by CPIM-certified professionals.

### Target Competency (CTT)

- **QMCO (Quantitative Multi-Criteria Optimization):** 10 questions - all scenario-based trade-off analysis

---

## Generated Questions Summary

### Question 1: Lot Sizing under Lumpy Demand
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** EOQ vs. discrete lot-sizing methods  
**Correct Answer:** B (Switch to PPB or Wagner-Whitin)

**Trade-off Tested:** Optimization accuracy (matching orders to discrete lumpy requirements) vs. simplicity (uniform demand assumption of EOQ)

---

### Question 2: Buffering against Supply Timing Uncertainty
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Safety lead time for variable vendor performance  
**Correct Answer:** C (Safety lead time)

**Trade-off Tested:** Inventory investment vs. service level achievement when uncertainty is timing-based

---

### Question 3: Buffering against Demand Quantity Uncertainty
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Safety stock for independent/service part demand  
**Correct Answer:** C (Safety stock)

**Trade-off Tested:** Inventory carrying cost vs. stockout risk/customer service level for quantity uncertainty

---

### Question 4: Managing System Nervousness with Firm Planned Orders
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** FPO for schedule stability  
**Correct Answer:** C (FPO)

**Trade-off Tested:** System flexibility/responsiveness vs. schedule stability and transaction cost control

---

### Question 5: Part Period Balancing (PPB) Trade-off
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** PPB equates ordering and carrying costs  
**Correct Answer:** B (4-week quantity at $550)

**Trade-off Tested:** Ordering costs vs. inventory carrying costs through discrete lot-sizing optimization

---

### Question 6: Lead Time Reduction Strategy
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Process improvement reduces need for safety stock  
**Correct Answer:** C (Safety stock need decreases)

**Trade-off Tested:** Process improvement investment vs. ongoing inventory carrying costs

---

### Question 7: Controlling System Nervousness with POQ
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** FPO for multi-level BOM nervousness  
**Correct Answer:** B (FPO for component)

**Trade-off Tested:** System flexibility and responsiveness vs. stability and execution cost control

---

### Question 8: Computational Complexity vs. Marginal Savings
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Wagner-Whitin algorithm for low-cost items  
**Correct Answer:** B (Reject for low-value items)

**Trade-off Tested:** Optimization accuracy/savings vs. computational complexity and resource cost

---

### Question 9: Comparative Buffering Effectiveness
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Safety lead time efficiency for timing uncertainty  
**Correct Answer:** B (Safety lead time requires less inventory)

**Trade-off Tested:** Inventory investment vs. service level achievement; buffer type selection

---

### Question 10: Controlling System Inputs to Reduce Nervousness
**CTT:** QMCO | **Difficulty:** Intermediate  
**Topic:** Forecast unplanned demands to stabilize plan  
**Correct Answer:** B (Incorporate spare parts forecast)

**Trade-off Tested:** Forecast conservatism/inflation vs. system stability and execution predictability

---

## Quality Observations

### Strengths
✅ **Scenario-Driven:** All 10 questions present realistic manufacturing situations  
✅ **Managerial Decision-Focus:** Each question tests what a planner/manager would actually decide  
✅ **Trade-off Clarity:** Every question explicitly identifies competing objectives  
✅ **CPIM-Aligned:** Questions reflect core certification competencies  
✅ **Consistent CTT Mapping:** All QMCO (100% for Advanced MRP chapter - appropriate)  
✅ **Textbook Grounding:** All scenarios reference specific concepts from Chapter 9  

### Areas for Reviewer Attention
⚠️ Question 2 & 9: Verify experimental findings on safety lead time vs. safety stock are accurately cited from Chapter 9  
⚠️ Question 4 & 7: Confirm FPO mechanism and its effects on system nervousness match textbook description  
⚠️ Question 5: Verify PPB formula interpretation and the specific calculation example aligns with textbook  
⚠️ Question 8: Check if Wagner-Whitin algorithm is actually covered in Chapter 9, or if this should reference earlier chapters  
⚠️ All questions: Cross-reference trade-off framing with textbook's treatment of each concept  

---

## Cumulative Session Progress (KB-BOOK-002)

| Chapter | Prompt Type | MCQs Generated | CTT Focus | Status |
|---------|-------------|----------------|-----------|--------|
| 8-9 (MRP) | Prompt 1: Procedural | 5 | QOPT (3), QANA (2) | Review Pending |
| 9 (Advanced MRP) | Prompt 2: Trade-Off | 10 | QMCO (10) | Review Pending |
| **Subtotal** | | **15** | Mix | **All Pending** |

---

## Integration with Overall KB-BOOK-002 Strategy

### Current Composition (15 MCQs)
- **QOPT:** 3 (from basic MRP chapter)
- **QANA:** 2 (from basic MRP chapter)
- **QMCO:** 10 (from advanced MRP chapter)

### Anticipated Additions (Next Chapters)
- **Prompt 3 (System Logic):** DR and PR coverage needed
- **MPS Chapter:** Likely to generate additional QMCO and some DR questions
- **Capacity Planning Chapter:** Mix of QANA, QOPT, and DR

### Target Distribution After Full Curation (15-20 questions)
- **QOPT:** 25-30% (4-6 questions)
- **QANA:** 15-25% (3-5 questions)
- **QMCO:** 25-30% (4-6 questions)
- **DR:** 10-15% (2-3 questions)
- **PR:** 10-15% (2-3 questions)

*Current distribution weighted toward QMCO (Advanced MRP emphasis). Subsequent chapters should balance with PR/DR coverage.*

---

## Next Steps

1. **Review Complete:** Validate scenario realism and trade-off framing
2. **Cross-Reference:** Verify all citations match textbook Chapter 9 exactly
3. **Approve:** Mark approved questions for few-shot examples pool
4. **Generate Master Production Scheduling (MPS) Chapter:** Run Prompts 1-3 on Chapter 10 (or applicable MPS chapter)
5. **Generate Capacity Planning:** Run Prompts 1-2 on Capacity Planning chapter
6. **Curation:** Select best 15-20 questions from all sessions for Phase B few-shot examples

---

## File Locations

- **MCQ JSON:** `ch09-advanced-mrp-mcq-examples.json`
- **Session Metadata:** `session-metadata.yaml` (updated with both Chapter 8-9 and Chapter 9 data)
- **MRP Summary:** `KB-BOOK-002-MRP-SESSION-SUMMARY.md`
- **This Summary:** `KB-BOOK-002-ADV-MRP-SESSION-SUMMARY.md`

---

## Pedagogical Value

These Advanced MRP questions serve to:
- **Deepen Understanding:** Move beyond calculations to strategic decision-making
- **Prepare for Certification:** CPIM exam emphasizes real-world trade-offs
- **Train Phase B LLM:** Demonstrate how to frame manufacturing planning scenarios
- **Provide Gold-Standard Examples:** Show excellent scenario writing for few-shot learning

---

## Notable Question Pairs

- **Q2 & Q3:** Contrast timing vs. quantity uncertainty buffering (same CTT, different strategies)
- **Q4 & Q7:** Both use FPO as solution, but different nervousness root causes
- **Q6 & Q9:** Both involve inventory vs. service level, but different mechanisms
- **Q1 & Q5:** Both involve lot-sizing trade-offs (discrete vs. formula-based methods)

These natural pairings can be useful for teaching related concepts or explaining complementary strategies.

---

**Generated by:** NotebookLM with APICS CPIM Expert Exam Developer Persona  
**Prompt Used:** Prompt 2 - The Trade-Off Scenario Prompt (QMCO Focus)  
**Last Updated:** 2025-11-01
