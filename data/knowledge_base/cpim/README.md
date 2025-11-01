# ASCM CPIM Exam Content Manuals

This directory contains the official **APICS/ASCM CPIM Exam Content Manuals (ECM)** used as authoritative source material for generating benchmark questions aligned with professional certification standards.

## Contents

| File | Module | Description |
|------|--------|-------------|
| `cpim-part-1.md` | Module 1: Basics of Supply Chain Management | Entry-level supply chain training covering foundational SCM concepts |
| `cpim-part-2-1.md` | Module 2: Part 1 | Internal operations training (first half) |
| `cpim-part-2-2.md` | Module 2: Part 2 | Internal operations training (second half) |

## Purpose

These materials serve as the **gold standard** for:
1. **Cognitive Task Template (CTT) Definitions** - Professional competencies that define what agentic AI should be able to do
2. **Domain Knowledge Validation** - Ensuring benchmark questions align with industry certification standards
3. **Terminology Consistency** - Using official ASCM/APICS terminology and concepts
4. **Difficulty Calibration** - Setting appropriate challenge levels for professional-grade evaluation

## CPIM Certification Structure

**CPIM Part 1 (Module 1):**
- Basics of Supply Chain Management
- Entry-level competencies
- Foundational concepts and terminology

**CPIM Part 2 (Module 2):**
- Comprehensive internal operations training
- Advanced production and inventory management
- Integration with supply chain planning

## Usage in SCM-Cert-Bench

### CTT Development
The cognitive competencies tested in CPIM exams inform our **Cognitive Task Templates**:
- **PR** (Procedural Recall) - Knowledge of standard procedures and definitions
- **DR** (Diagnostic Reasoning) - Identifying problems and selecting solutions
- **QMCO** (Multi-Criteria Optimization) - Evaluating trade-offs in operational decisions
- **QOPT** (Optimization) - Finding optimal solutions under constraints
- **QANA** (Quantitative Analysis) - Applying formulas and statistical methods
- **QEVAL** (Evaluation) - Assessing performance and identifying improvements

### Question Generation
1. **CTT Extraction**: Map CPIM learning objectives to our CTT framework
2. **Terminology Alignment**: Use CPIM-standard terminology in questions
3. **Difficulty Matching**: Calibrate question difficulty to CPIM exam levels
4. **Scope Definition**: Ensure questions test competencies within CPIM body of knowledge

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

- **ADR-003**: [Hybrid Strategy for Textbook-Grounded MCQs](../../docs/adr/003-textbook-mcq-generation.md)
- **ADR-004**: [Textbook Version Control Strategy](../../docs/adr/004-textbook-version-control-strategy.md)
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
