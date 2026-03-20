# ASCM CPIM Exam Content Manuals

This directory contains the official **APICS/ASCM CPIM Exam Content Manuals (ECM)** used as authoritative source material for generating benchmark questions aligned with professional certification standards.

## Contents

### Source Files (local-only, not in git)

| File | Module | Description |
|------|--------|-------------|
| `data/cpim/source/cpim-part-1.md` | CPIM Part 1: Module 1 | Basics of Supply Chain Management (BSCM) - Entry-level supply chain training covering foundational SCM concepts |
| `data/cpim/source/cpim-part-2-1.md` | CPIM Part 2: Modules 1-2 | Strategic Management of Resources (SMR) and Master Planning of Resources (MPR) |
| `data/cpim/source/cpim-part-2-2.md` | CPIM Part 2: Modules 3-4 | Detailed Scheduling and Planning (DSP) and Execution and Control of Operations (ECO) |

These manuals are copyrighted and must not be committed. Place local copies under `data/cpim/source/`
(see `data/cpim/README.md`). The metadata files (`KB-CPIM-*.md`) reference these sources via `source_file`.

### Metadata Documentation

| File | Coverage | Description |
|------|----------|-------------|
| `KB-CPIM-001--part-1-bscm.md` | Part 1, Module 1 | High-level metadata for Basics of Supply Chain Management |
| `KB-CPIM-002--part-2-book-1-smr-mpr.md` | Part 2, Book 1, Modules 1-2 | High-level metadata for Strategic Management and Master Planning |
| `KB-CPIM-003--part-2-book-2-dsp-eco.md` | Part 2, Book 2, Modules 3-4 | High-level metadata for Detailed Scheduling and Execution Control |

The metadata documentation files follow the same structure as textbook documentation (e.g., `KB-BOOK-001--designing-managing-sc.md`) and provide comprehensive information about content structure, topics, expected use cases, and citation formats for the generation pipeline.

### Raw Outputs

The `raw_outputs/` directory stores outputs from generation tools (e.g., NotebookLM) used to extract structured data from CPIM content:

```
raw_outputs/
├── notebooklm/
│   ├── KB-CPIM-001/         # Part 1 session outputs
│   ├── KB-CPIM-002/         # Part 2, Book 1 session outputs
│   ├── KB-CPIM-003/         # Part 2, Book 2 session outputs
│   ├── mcq-examples-template.json
│   ├── session-metadata-template.yaml
│   └── README.md
└── README.md
```

Raw outputs provide traceability, quality validation, and reproducibility for the extraction process. See the README files in `raw_outputs/` for detailed documentation.

## Purpose

These materials serve as the **gold standard** for:
1. **Cognitive Task Template (CTT) Definitions** - Professional competencies that define what agentic AI should be able to do
2. **Domain Knowledge Validation** - Ensuring benchmark questions align with industry certification standards
3. **Terminology Consistency** - Using official ASCM/APICS terminology and concepts
4. **Difficulty Calibration** - Setting appropriate challenge levels for professional-grade evaluation
5. **Authoritative Source** - CPIM content represents industry consensus on essential supply chain knowledge

## CPIM Certification Structure

**CPIM Part 1:**
- Module 1: Basics of Supply Chain Management (BSCM)
- Entry-level competencies covering foundational concepts
- 10 sections: Introduction to SCM, Demand Management, Master Planning, MRP, Capacity Management, Purchasing, Inventory Management, Execution and Control, Physical Distribution, Continuous Improvement

**CPIM Part 2 - Book 1:**
- Module 1: Strategic Management of Resources (SMR) - Business and operations strategy
- Module 2: Master Planning of Resources (MPR) - Advanced demand management and S&OP
- 8 sections in Module 1, 4 sections in Module 2
- Focus: Strategic thinking and advanced planning

**CPIM Part 2 - Book 2:**
- Module 3: Detailed Scheduling and Planning (DSP) - Inventory, MRP, capacity, projects, procurement
- Module 4: Execution and Control of Operations (ECO) - Production control, scheduling, quality, design
- 5 sections in Module 3, 4 sections in Module 4
- Focus: Detailed operations and execution excellence

### Certification Path
1. Complete CPIM Part 1 (recommended first)
2. Complete CPIM Part 2 (both books/all 4 modules)
3. Earn CPIM designation (Certified in Production and Inventory Management)

## Metadata Documentation

The `KB-CPIM-*.md` files provide comprehensive metadata about each CPIM source document, following the same structure as textbook documentation files. Each metadata file includes:

### Structured Metadata (YAML Frontmatter)
- **Identification**: ID, title, subtitle, authors, organization
- **Publication Details**: Year, publisher, version, certification level
- **Source Reference**: Path to full content file
- **Topics**: Comprehensive topic list for searchability
- **Summary**: Overview of content scope and purpose
- **Structure**: Detailed outline of modules, sections, and topics
- **Expected Use**: Guidance for CTT mapping and question generation
- **Notes**: Context about certification program and content value
- **Citation Format**: Templates for proper attribution

### Content Sections
- **About Information**: Context about the certification and content
- **Module/Section Descriptions**: Detailed coverage summaries
- **Usage Guidelines**: How to use the content in benchmark generation
- **Integration Notes**: Relationships with other knowledge base sources

### Benefits for Generation Pipeline
1. **Discoverability**: Easy to search and navigate CPIM content structure
2. **Context**: Rich metadata provides context for question generation
3. **Consistency**: Standardized format across all knowledge base sources
4. **Attribution**: Clear citation formats for proper source tracking
5. **CTT Mapping**: Explicit guidance on cognitive task template alignment

## Usage in SCM-Cert-Bench

### CTT Development
The cognitive competencies tested in CPIM exams inform our **Cognitive Task Templates**:
- **PR** (Procedural Recall) - Knowledge of standard procedures and definitions
- **DR** (Diagnostic Reasoning) - Identifying problems and selecting solutions
- **QMCO** (Multi-Criteria Optimization) - Evaluating trade-offs in operational decisions
- **QOPT** (Optimization) - Finding optimal solutions under constraints
- **QANA** (Quantitative Analysis) - Applying formulas and statistical methods
- **QDES** (Qualitative Design) - Designing systems, processes, and strategies
- **QEVAL** (Evaluation) - Assessing performance and identifying improvements

### Question Generation
1. **CTT Extraction**: Map CPIM learning objectives to our CTT framework
2. **Terminology Alignment**: Use CPIM-standard terminology in questions
3. **Difficulty Matching**: Calibrate question difficulty to CPIM exam levels
4. **Scope Definition**: Ensure questions test competencies within CPIM body of knowledge
5. **Metadata Guidance**: Use KB-CPIM-*.md files for content structure and CTT mapping

### Knowledge Base Population
CPIM content informs `static_kb.jsonl` with:
- Standard definitions and terminology
- Industry best practices
- Procedural knowledge (e.g., MRP logic, EOQ calculations)
- Regulatory and standards information

## Copyright and Usage

**Status:** Copyrighted material - ASCM/APICS

**Internal Use:** These materials are used under fair use for research and educational purposes during development.

**Public Release:** Per **ADR-004**, these source materials will be **excluded from the public repository** to:
- Maintain copyright compliance
- Prevent benchmark contamination
- Ensure academic integrity

Only **derivative works** (extracted facts in `static_kb.jsonl`, generated questions) will be included in the public release.

## File Format

Files are in Markdown format, converted from the original PDF Exam Content Manuals for easier processing and knowledge extraction.

**Conversion Notes:**
- Image references (e.g., `![img-0.jpeg](img-0.jpeg)`) retained but images not included
- Section structure preserved
- Tables and diagrams described in text where applicable

## Integration with Other Sources

CPIM materials complement other knowledge base sources:

| Source Type | Purpose | Location |
|-------------|---------|----------|
| **CPIM ECMs** | Professional competencies & standards | `data/knowledge_base/cpim/` |
| **Textbooks** | Detailed conceptual knowledge | `data/knowledge_base/textbooks/` |
| **Live Data** | Real-world logistics infrastructure | `data/knowledge_base/live_kb.jsonl` |
| **Web Sources** | Current operational data | External APIs |

## Related Documentation

- **ADR-003**: [Hybrid Strategy for Textbook-Grounded MCQs](../../docs/design-docs/adr/003-textbook-mcq-generation.md)
- **ADR-004**: [Textbook Version Control Strategy](../../docs/design-docs/adr/004-textbook-version-control-strategy.md)
- **Textbooks Manifest**: `../textbooks/manifest.json`
- **Knowledge Base Overview**: `../README.md`

## Extraction Status

| Module | Facts Extracted | MCQs Generated | CTTs Mapped | Status |
|--------|----------------|----------------|-------------|---------|
| Module 1 | TBD | TBD | TBD | 📋 Pending |
| Module 2 (Part 1) | TBD | TBD | TBD | 📋 Pending |
| Module 2 (Part 2) | TBD | TBD | TBD | 📋 Pending |

---

**Note:** These materials represent the authoritative foundation for ensuring that SCM-Cert-Bench questions align with industry-recognized professional certification standards. They bridge the gap between academic textbook knowledge and real-world professional competencies.
