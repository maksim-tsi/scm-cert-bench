---
id: "KB-BOOK-002"
title: "Manufacturing Planning and Control for Supply Chain Management"
subtitle: "APICS/CPIM Certification Edition"
authors:
  - "F. Robert Jacobs"
  - "William L. Berry"
  - "D. Clay Whybark"
  - "Thomas E. Vollmann"
year: 2011
publisher: "McGraw-Hill Education"
isbn: "978-0-07-175032-5"
edition: "APICS/CPIM Certification Edition"
source_file: "/Users/max/Documents/code/scm-cert-bench/data/knowledge_base/textbooks/source/manufacturing-planning.md"
license: "Copyright © 2011 by The McGraw-Hill Companies, Inc. All rights reserved."
topics:
  - "manufacturing"
  - "planning"
  - "supply chain management"
  - "APICS"
  - "CPIM"
  - "MRP"
  - "production planning"
  - "capacity planning"
  - "inventory management"
summary: |
  Comprehensive textbook on manufacturing planning and control systems aligned with APICS CPIM certification.
  Covers MPC frameworks, demand management, master production scheduling, material requirements planning,
  capacity planning, production activity control, and supply chain integration. Written by leading experts
  in operations management and supply chain, this edition integrates contemporary supply chain management
  concepts with traditional MPC topics.
expected_use: |
  Primary source for generating questions related to:
  - QMCO (Multi-Criteria Optimization): Production planning trade-offs, capacity vs. demand scenarios
  - QOPT (Quantitative Optimization): MRP calculations, lot sizing, safety stock optimization
  - QANA (Quantitative Analysis): Capacity planning, utilization analysis, inventory calculations
  - QDES (Qualitative Design): MPC system design, supply chain configuration
  - QEVAL (Qualitative Evaluation): Strategy assessment, system selection
  
  Key chapters for fact extraction:
  - Master Production Scheduling (MPS)
  - Material Requirements Planning (MRP)
  - Capacity Planning
  - Production Activity Control
  - Just-in-Time and Lean Manufacturing
notes: |
  This book is the foundational text for APICS CPIM certification and contains authoritative
  definitions, formulas, and methodologies used in the professional supply chain management field.
  
  Author affiliations:
  - F. Robert Jacobs: Kelley School of Business, Indiana University
  - William L. Berry: The Ohio State University (Emeritus)
  - D. Clay Whybark: University of North Carolina (Emeritus)
  - Thomas E. Vollmann: IMD (International Institute for Management Development)
---

# Manufacturing Planning and Control for Supply Chain Management

**Note**: The full content of this copyrighted textbook is stored in the source file referenced above
and is NOT committed to this repository. This file serves as a metadata reference for the generation pipeline.

## Book Structure

This textbook covers comprehensive manufacturing planning and control (MPC) systems including:
- Demand Management
- Sales and Operations Planning
- Master Production Scheduling
- Material Requirements Planning
- Capacity Planning and Management
- Production Activity Control
- Supply Chain Integration
- Just-in-Time and Lean Systems

## Usage in Benchmark Generation

The generation pipeline will:
1. Read the source markdown file from the path specified in `source_file`
2. Extract relevant facts, definitions, and formulas
3. Map content to appropriate Cognitive Task Templates (CTTs)
4. Generate grounding facts with proper citations
5. Create questions based on APICS/CPIM competencies

## Citation Format

When generating grounding facts from this book, use the format:
```
{
  "fact_id": "KB-BOOK-002-{section}-{number}",
  "text": "...",
  "source": "Jacobs et al. (2011), Manufacturing Planning and Control for Supply Chain Management, McGraw-Hill",
  "chapter": "...",
  "page": "..."
}
```
