---
title: "Three-Stage Benchmark Generation Pipeline"
author: "Maksim Ilin"
date: "2025-11-01"
version: "1.0.0"
status: "Approved"
reviewers: "Dmitry Pavlyuk"
last_updated: "2025-11-01"
---

# Three-Stage Benchmark Generation Pipeline

## Executive Summary

The SCM-Cert-Bench generation follows a three-stage pipeline that systematically builds evaluation complexity, aligning with our three core evaluation objectives: (1) domain expertise testing, (2) information retrieval capability, and (3) complex multi-criteria problem-solving.

This document provides a comprehensive overview of the pipeline architecture, stage dependencies, and implementation timeline.

## Overview

### Pipeline Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                   SCM-CERT-BENCH GENERATION PIPELINE             │
└──────────────────────────────────────────────────────────────────┘

Stage 1: Domain Knowledge    Stage 2: Real-World Data    Stage 3: Complex Tasks
━━━━━━━━━━━━━━━━━━━━━━━━━    ━━━━━━━━━━━━━━━━━━━━━━━    ━━━━━━━━━━━━━━━━━━━━━━

📚 Input:                    🌐 Input:                   🧩 Input:
- ASCM CPIM Textbooks        - Parallel Platform API     - Static KB (Stage 1)
- SCM Academic Sources       - UN/LOCODE Database        - Live KB (Stage 2)
                             - OpenStreetMap             - CTT Templates
                             - Web Scraping              

🔧 Process:                  🔧 Process:                 🔧 Process:
- NotebookLM (examples)      - API Integration           - Template Instantiation
- Custom LLM Script          - Data Validation           - Multi-source Synthesis
- Knowledge Extraction       - Schema Mapping            - Tool Requirement Gen
- MCQ Generation             - Quality Assurance         - SHACL Validation

📊 Output:                   📊 Output:                  📊 Output:
- static_kb.jsonl            - live_kb.jsonl             - SCM-Cert-Bench v1.0
  (200-300 facts)              (logistics data)            (150 questions)
- Stage1_MCQ_Questions.jsonl                             - Adversarial variants
  (50-75 questions)                                        (Distractor, Contradiction)

🎯 Tests:                    🎯 Enables:                 🎯 Tests:
- Domain Expertise           - Information Retrieval     - Complex Reasoning
- Procedural Recall (PR)     - Dynamic Data Access       - Tool Orchestration
- Diagnostic Reasoning (DR)  - Structured Queries        - Multi-step Synthesis
                                                          - QMCO, QOPT, QANA
```

## Stage 1: Textbook Knowledge Extraction

**Primary ADR**: [ADR-003](../adr/003-textbook-mcq-generation.md)

### Objective

Test the MAS's understanding of foundational SCM domain knowledge from authoritative textbooks and ASCM CPIM certification materials.

### Evaluation Focus

**Can the MAS:**
- Recall established SCM principles accurately?
- Apply procedural knowledge to standard scenarios?
- Distinguish between similar but distinct concepts?
- Recognize when textbook knowledge is relevant to a problem?

### Implementation Approach

**Phase A: Gold Standard Generation (NotebookLM)**
- Select representative chapter from one key textbook
- Use NotebookLM to generate 15-20 high-quality, perfectly-grounded MCQs
- Extract 20-30 structured knowledge facts with citations
- Manual review and curation by domain experts
- Create few-shot examples for Phase B

**Phase B: Scalable Production (Custom Script)**
- Develop Python script with LLM API (Gemini 2.5 Pro or Claude 3.5 Sonnet)
- Process all chapters from 3 textbooks:
  - KB-BOOK-001: Designing and Managing the Supply Chain (Simchi-Levi et al., 2021)
  - KB-BOOK-002: Manufacturing Planning and Control (Jacobs et al., 2011)
  - KB-BOOK-003: Managing Quality: Integrating SCM (Foster, 2017)
- Extract 200-300 structured knowledge facts
- Generate 50-75 MCQs covering CTT-PR and CTT-DR
- Validate with SHACL schemas
- Export to JSONL with proper citations

### Cognitive Task Templates (CTTs)

**Primary CTTs for Stage 1:**
- **PR (Procedural Recall)**: Definition recall, formula application, process identification
- **DR (Diagnostic Reasoning - Basic)**: Concept differentiation, scenario classification

**Example Stage 1 Question:**
```json
{
  "question_id": "PR-001",
  "question_text": "According to ASCM CPIM, which MRP input file contains information about parent-component relationships?",
  "options": [
    "A) Master Production Schedule (MPS)",
    "B) Bill of Materials (BOM)",
    "C) Inventory Records File",
    "D) Routing File"
  ],
  "correct_answer": "B",
  "cognitive_template": "PR",
  "grounding_fact": {
    "fact_id": "KB-BOOK-002-MRP-015",
    "source": "Jacobs et al. (2011), Chapter 7: Material Requirements Planning",
    "text": "The Bill of Materials (BOM) file contains the product structure, showing the parent-component relationships..."
  }
}
```

### Outputs

**Primary Outputs:**
1. `data/knowledge_base/static_kb.jsonl` - Structured domain knowledge facts
2. `data/benchmark/Stage1_MCQ_Questions.jsonl` - Domain expertise MCQs

**Supporting Outputs:**
3. `generation/few_shot_examples.json` - Gold standard examples
4. `docs/reports/stage1-extraction-report.md` - Quality metrics and analysis

### Success Metrics

- 200-300 high-quality facts extracted with citations
- 50-75 MCQs with 100% SHACL validation pass rate
- Peer review confirms factual accuracy and grounding
- Coverage: All major ASCM CPIM topics represented
- Traceability: Every fact linked to source (book, chapter, page)

### Timeline

**Prototype Phase (ADR-002):**
- Week 1: Phase A (NotebookLM gold standard generation)
- Week 2: Phase B script development
- Week 3: Extraction from all 3 textbooks
- Week 4: Validation and quality review

**Duration**: 4 weeks

## Stage 2: Real-World Data Collection

### Objective

Populate the Live KB with dynamic, real-world logistics infrastructure data to enable information retrieval testing in Stage 3.

### Evaluation Focus

**Can the MAS:**
- Query structured databases accurately?
- Retrieve specific data points from large datasets?
- Handle dynamic, frequently-updated information?
- Verify data freshness and validity?

### Data Sources

**Primary Sources:**
1. **Parallel Platform API** - Port and terminal data
   - Ports, terminals, berths, storage facilities
   - Capacity, throughput, operational status
   - Geographic coordinates, UN/LOCODEs

2. **UN/LOCODE Database** - Location codes
   - Standardized location identifiers
   - Geographic and administrative information

3. **OpenStreetMap** - Geographic and routing data
   - Road, rail, maritime routes
   - Distance calculations
   - Infrastructure locations

4. **Web Scraping** - Supplementary data
   - Shipping line schedules
   - Freight rates (aggregated)
   - Regulatory information

### Implementation Approach

**Data Collection Scripts:**
```python
# scripts/collect_live_kb.py
- fetch_parallel_api_data()    # Ports, terminals
- fetch_unlocode_data()         # Location codes
- fetch_osm_routes()            # Geographic data
- validate_data_quality()       # Quality checks
- export_to_live_kb()          # JSONL export
```

**Data Schema:**
```json
{
  "fact_id": "KB-LIVE-PORT-0001",
  "fact_type": "structured",
  "category": "port",
  "content": {
    "unlocode": "NLRTM",
    "name": "Rotterdam",
    "country": "Netherlands",
    "coordinates": {"lat": 51.9244, "lon": 4.4777},
    "capacity_teu": 14350000,
    "berths": 45
  },
  "metadata": {
    "source": "Parallel Platform API",
    "collected_at": "2025-11-01T10:30:00Z",
    "freshness": "24h",
    "quality_score": 0.98
  }
}
```

### Outputs

**Primary Output:**
- `data/knowledge_base/live_kb.jsonl` - Dynamic logistics data

**Supporting Outputs:**
- `scripts/collect_live_kb.py` - Collection automation
- `docs/reports/live-kb-data-quality.md` - Data quality report
- `data/knowledge_base/live_kb_schema.json` - JSON schema

### Success Metrics

- 500+ structured data records (ports, terminals, routes)
- 95%+ data quality score (completeness, accuracy)
- Freshness: Data collected within 90 days
- Coverage: Major European and Asian logistics hubs
- Validation: All records pass schema validation

### Timeline

**MVP Phase (ADR-002):**
- Week 5: API integration and data collection scripts
- Week 6: Data validation and quality assurance
- Week 7: Schema refinement and JSONL export

**Duration**: 3 weeks (parallel with early Stage 3 development)

## Stage 3: Complex Cognitive Task Generation

### Objective

Generate the core SCM-Cert-Bench questions that test complex, multi-step reasoning, tool orchestration, and synthesis of both static and dynamic knowledge.

### Evaluation Focus

**Can the MAS:**
1. **Understand** a complex SCM scenario (drawing on both static and live KB)
2. **Decompose** the problem into logical, executable steps
3. **Recognize** the need for external tools (Python Interpreter, Maps API)
4. **Formulate** valid queries for those tools
5. **Execute** tools correctly and handle errors
6. **Synthesize** numerical and factual results into contextual answers
7. **Optimize** across multiple competing criteria

### Cognitive Task Templates (CTTs)

**Advanced CTTs for Stage 3:**

1. **QMCO (Quantitative Multi-Criteria Optimization)** - 30 questions
   - Multiple competing objectives (cost, time, sustainability)
   - Requires calculation + reasoning about trade-offs
   - Example: "Minimize transportation cost while meeting CO2 targets"

2. **QOPT (Quantitative Optimization)** - 35 questions
   - Single objective optimization with constraints
   - Mathematical calculations required
   - Example: "Determine optimal order quantity minimizing total inventory cost"

3. **QANA (Quantitative Analysis)** - 40 questions
   - Data analysis and interpretation
   - Statistical or mathematical reasoning
   - Example: "Calculate service level given demand variability and safety stock"

4. **QDES (Qualitative Design)** - 25 questions
   - System design and configuration
   - Strategic decision-making
   - Example: "Design a supply chain network for new market entry"

5. **QEVAL (Qualitative Evaluation)** - 20 questions
   - Assessment and comparison
   - Scenario evaluation
   - Example: "Evaluate supplier performance across quality, delivery, cost"

### Implementation Approach

**Template Instantiation Process:**
```python
# generation/pipeline.py

1. Load CTT template (e.g., QMCO-Transportation-Optimization)
2. Query Static KB for relevant domain facts
3. Query Live KB for real-world data (ports, routes)
4. Instantiate template with KB facts
5. Generate ground truth solution:
   a. Identify required tools (Python, Maps API)
   b. Generate step-by-step reasoning
   c. Execute calculations
   d. Formulate final answer
6. Validate with SHACL schemas
7. Generate adversarial variants (Distractor, Contradiction)
```

**Example Stage 3 Question:**
```json
{
  "question_id": "QMCO-001",
  "question_text": "A shipment of 25 tonnes must be moved from Rotterdam (NLRTM) to Barcelona (ESBCN). You have two options: (1) Rail: €1500 base + €0.85/km, CO2 0.03 kg/tonne-km; (2) Road: €1200 base + €1.10/km, CO2 0.08 kg/tonne-km. Rail travel time is 36 hours, road is 28 hours. Your company policy mandates CO2 emissions below 60 kg per tonne. Determine the most cost-effective compliant option.",
  "cognitive_template": "QMCO",
  "grounding_facts": [
    {
      "fact_id": "KB-LIVE-PORT-0042",
      "text": "Rotterdam (NLRTM): 51.9244°N, 4.4777°E"
    },
    {
      "fact_id": "KB-LIVE-PORT-0089",
      "text": "Barcelona (ESBCN): 41.3851°N, 2.1734°E"
    },
    {
      "fact_id": "KB-BOOK-001-TRANS-023",
      "text": "Transportation mode selection must consider total cost including fixed and variable components"
    }
  ],
  "required_tools": ["Maps API", "Python Interpreter"],
  "ground_truth_answer": "The most cost-effective compliant option is Rail Transport with a total cost of €3,582.50 and CO2 emissions of 58.5 kg per tonne, which is below the 60 kg policy limit.",
  "ground_truth_reasoning": "1. Use Maps API to calculate distance Rotterdam→Barcelona: ~1,700 km\n2. Calculate Rail cost: €1500 + (€0.85 × 1700) = €2,945\n3. Calculate Road cost: €1200 + (€1.10 × 1700) = €3,070\n4. Calculate Rail CO2: 25 tonnes × 1700 km × 0.03 kg/tonne-km = 1,275 kg total = 51 kg/tonne\n5. Calculate Road CO2: 25 tonnes × 1700 km × 0.08 kg/tonne-km = 3,400 kg total = 136 kg/tonne\n6. Apply constraint: Road exceeds 60 kg/tonne limit (136 > 60), eliminated\n7. Rail meets constraint (51 < 60) and is the only compliant option\n8. Final answer: Rail at €2,945"
}
```

### Hybrid Knowledge Base Integration

**Static KB Usage:**
- Domain concepts, definitions, formulas
- Standard methodologies and best practices
- ASCM CPIM principles

**Live KB Usage:**
- Current port capacities and locations
- Real transportation routes and distances
- Dynamic logistics infrastructure data

**Synthesis Example:**
```
Question requires:
├─ Static KB: Transportation cost formula (KB-BOOK-001-TRANS-023)
├─ Static KB: CO2 calculation methodology (KB-BOOK-001-SUST-041)
├─ Live KB: Rotterdam location and capacity (KB-LIVE-PORT-0042)
├─ Live KB: Barcelona location and capacity (KB-LIVE-PORT-0089)
└─ External Tool: Maps API for route distance calculation
```

### Adversarial Variants

**Variant Types:**
1. **Distractor Variant** - Add irrelevant but plausible information
2. **Contradiction Variant** - Include conflicting information requiring disambiguation

**Example Distractor:**
```json
{
  "question_id": "QMCO-001-DIST",
  "variant": "distractor",
  "modification": "Added irrelevant port congestion information for Hamburg (not in route)"
}
```

### Outputs

**Primary Outputs:**
1. `data/benchmark/SCM-Cert-Bench_v1.0-Hybrid.jsonl` - Main benchmark (150 questions)
2. `data/benchmark/SCM-Cert-Bench_v1.0-Distractor.jsonl` - Distractor variant
3. `data/benchmark/SCM-Cert-Bench_v1.0-Contradiction.jsonl` - Contradiction variant

**Supporting Outputs:**
4. `generation/templates/` - CTT template definitions
5. `generation/shacl/` - SHACL validation schemas
6. `docs/reports/benchmark-statistics.md` - Coverage and quality metrics

### Success Metrics

- 150 questions generated (distribution: QMCO:30, QOPT:35, QANA:40, QDES:25, QEVAL:20)
- 100% SHACL validation pass rate
- All questions require ≥2 reasoning steps
- 80%+ questions require external tool usage
- Adversarial variants maintain logical consistency
- Peer review confirms realistic scenarios

### Timeline

**MVP Phase (ADR-002):**
- Week 8: CTT template design and validation
- Week 9: Pipeline development and hybrid KB integration
- Week 10: Question generation (50 questions)
- Week 11: Question generation (100 questions remaining)
- Week 12: Adversarial variant generation and final validation

**Duration**: 5 weeks

## Pipeline Dependencies

```mermaid
graph TD
    A[Stage 1: Textbook Knowledge] --> C[Stage 3: Complex Tasks]
    B[Stage 2: Real-World Data] --> C
    A --> D[Static KB]
    B --> E[Live KB]
    D --> C
    E --> C
    C --> F[Final Benchmark]
    C --> G[Adversarial Variants]
```

**Critical Path:**
1. Stage 1 must complete before Stage 3 (Static KB dependency)
2. Stage 2 can run parallel to early Stage 3 development
3. Full Stage 3 question generation requires both Stage 1 and Stage 2 outputs

## Quality Assurance

### Stage 1 QA
- [ ] All facts have valid source citations
- [ ] MCQs reviewed by domain expert
- [ ] No hallucinated information
- [ ] SHACL validation passes

### Stage 2 QA
- [ ] Data freshness verified (< 90 days)
- [ ] Schema validation passes
- [ ] Quality scores > 0.95
- [ ] No duplicate records

### Stage 3 QA
- [ ] All questions have ground truth solutions
- [ ] Tool requirements correctly specified
- [ ] Reasoning steps logical and complete
- [ ] Adversarial variants maintain consistency
- [ ] SHACL validation passes

## Timeline Summary

**Total Duration: 12 weeks**

| Stage | Duration | Weeks | Status |
|-------|----------|-------|--------|
| Stage 1: Textbook Knowledge | 4 weeks | 1-4 | Planned |
| Stage 2: Real-World Data | 3 weeks | 5-7 | Planned |
| Stage 3: Complex Tasks | 5 weeks | 8-12 | Planned |

**Parallelization Opportunities:**
- Week 5-7: Stage 2 data collection + Stage 3 template design
- Reduces critical path by ~2 weeks

## References

- **[ADR-001](../adr/001-persistent-knowledge-layer.md)**: Persistent Knowledge Layer Architecture
- **[ADR-002](../adr/002-phased-kb-implementation.md)**: Phased Implementation Strategy
- **[ADR-003](../adr/003-textbook-mcq-generation.md)**: Stage 1 Textbook MCQ Generation
- **Supervisor Discussion (2025-11-01)**: Three-stage pipeline framework
- **ASCM CPIM Body of Knowledge**: Domain knowledge source

## Approval

**Approved By:** Dmitry Pavlyuk (Supervisor)  
**Approval Date:** 2025-11-01  
**Status:** Approved for Implementation

---

**Document Maintenance:**
- This plan should be updated as each stage completes
- Track actual vs. planned timelines
- Document lessons learned and adjustments
- Link to stage-specific reports in `docs/reports/`
