# Raw Outputs from Knowledge Extraction Tools

## Purpose

This directory stores raw outputs from various tools used in **Stage 1 (Textbook Knowledge Extraction)** of the benchmark generation pipeline. These outputs serve as:
- Audit trail for knowledge extraction process
- Source material for few-shot examples
- Quality control checkpoints before final KB population
- Training data for custom script refinement

## Structure

```
raw_outputs/
├── notebooklm/           # Google NotebookLM outputs (Phase A)
│   ├── KB-BOOK-001/      # Outputs for each book
│   ├── KB-BOOK-002/
│   └── KB-BOOK-003/
├── custom_script/        # Custom LLM script outputs (Phase B) [Future]
└── README.md             # This file
```

## NotebookLM Directory Structure

Each book directory under `notebooklm/` should contain:

### Required Files

1. **`mcq-examples.json`** - Gold standard MCQ examples
   - 15-20 high-quality, manually reviewed MCQs
   - Used as few-shot examples for Phase B custom script
   - Must include question, options, correct answer, explanation, source citation

2. **`session-metadata.yaml`** - Session documentation
   - Date, reviewer, book/chapter information
   - Status (draft, review, approved)
   - Quality notes and reviewer comments

### Optional Files

3. **`chapter-XX-title.md`** - Chapter-by-chapter extracts
   - Raw NotebookLM output for specific chapters
   - Includes extracted facts, definitions, formulas
   - Useful for traceability and auditing

4. **`extracted-facts.jsonl`** - Structured fact extraction
   - Facts ready for import to `static_kb.jsonl`
   - Each line is a complete fact with citation

## File Naming Conventions

### MCQ Examples
- **Format**: `mcq-examples.json` (consistent across all books)
- **Alternative**: `mcq-examples-chapterXX.json` (if split by chapter)

### Chapter Extracts
- **Format**: `chapter-{number}-{slug}.md`
- **Examples**: 
  - `chapter-01-introduction.md`
  - `chapter-07-mrp-systems.md`

### Session Metadata
- **Format**: `session-metadata.yaml` or `session-YYYY-MM-DD.yaml`
- Use date suffix if multiple sessions per book

### Extracted Facts
- **Format**: `extracted-facts.jsonl`
- **Alternative**: `extracted-facts-chapterXX.jsonl` (by chapter)

## Version Control

**✅ DO Commit:**
- MCQ examples (`mcq-examples.json`)
- Session metadata (`session-metadata.yaml`)
- Extracted facts (`extracted-facts.jsonl`)
- Chapter extracts (`chapter-*.md`)

These are your work products, not copyrighted source material. They represent transformed, educational content derived from textbooks.

**❌ DO NOT Commit:**
- Full textbook content (already in `source/` which is gitignored)
- Large verbatim excerpts without transformation
- Any content that violates copyright

## Usage in Pipeline

### Phase A (NotebookLM - Current Stage)
1. Upload textbook chapter to NotebookLM
2. Generate MCQs and extract facts interactively
3. Save raw output to appropriate book directory
4. Review and curate content
5. Update `session-metadata.yaml` with status

### Phase B (Custom Script - Next Stage)
1. Load `mcq-examples.json` as few-shot prompts
2. Custom script processes remaining chapters
3. Outputs saved to `custom_script/` directory
4. Both NotebookLM and script outputs merged to `static_kb.jsonl`

## Quality Standards

All raw outputs must meet documentation standards per `docs/standards/documentation.md`:

### Metadata Requirements
- **Author**: Who generated/reviewed the output
- **Date**: Generation and review dates
- **Version**: Version number if iterated
- **Status**: Draft | Review | Approved

### MCQ Quality Criteria
- Strictly grounded in source material
- No hallucinations or invented facts
- Clear, unambiguous wording
- Four plausible options (for MCQs)
- Correct answer clearly defensible
- Explanation with source citation (chapter, page)

### Fact Extraction Quality
- Precise citations (book, chapter, page)
- Atomic facts (one concept per fact)
- Proper attribution to authors
- No interpretation beyond source text

## Example Files

### `mcq-examples.json`
```json
{
  "metadata": {
    "session_id": "notebooklm-2025-11-01-kb-002",
    "book_id": "KB-BOOK-002",
    "chapter": "Chapter 7: Material Requirements Planning",
    "generated_date": "2025-11-01",
    "tool": "Google NotebookLM",
    "reviewer": "Maksim Ilin",
    "status": "approved"
  },
  "mcqs": [
    {
      "id": "mcq-001",
      "question": "Which MRP input file contains the parent-component relationships for all products?",
      "options": [
        "A) Master Production Schedule (MPS)",
        "B) Bill of Materials (BOM)",
        "C) Inventory Records File",
        "D) Routing File"
      ],
      "correct_answer": "B",
      "explanation": "The Bill of Materials (BOM) file contains the product structure, showing which components are needed for each parent item, including quantities and relationships.",
      "source_citation": "Jacobs et al. (2011), Chapter 7, pp. 153-154",
      "difficulty": "basic",
      "ctt": "PR"
    }
  ]
}
```

### `session-metadata.yaml`
```yaml
---
session_id: "notebooklm-2025-11-01-kb-002"
date: "2025-11-01"
tool: "Google NotebookLM"
book_id: "KB-BOOK-002"
book_title: "Manufacturing Planning and Control for Supply Chain Management"
chapter: "Chapter 7: Material Requirements Planning"
reviewer: "Maksim Ilin"
status: "approved"
mcqs_generated: 18
mcqs_approved: 15
mcqs_rejected: 3
rejection_reasons:
  - "Ambiguous wording (2)"
  - "Too basic/trivial (1)"
notes: |
  Generated high-quality MCQs focused on MRP fundamentals.
  Selected 15 best examples for few-shot prompts.
  Chapter 7 is excellent source for QOPT templates.
next_steps:
  - "Use these MCQs as few-shot examples for Phase B script"
  - "Extract additional facts for static_kb.jsonl"
---
```

### `extracted-facts.jsonl`
```jsonl
{"fact_id": "KB-BOOK-002-MRP-001", "text": "Material Requirements Planning (MRP) is a computer-based production planning and inventory control system used to manage manufacturing processes.", "source": "Jacobs et al. (2011)", "chapter": "7", "page": "150", "fact_type": "definition", "ctt_relevance": ["PR", "DR"]}
{"fact_id": "KB-BOOK-002-MRP-002", "text": "The three primary inputs to MRP are: Master Production Schedule (MPS), Bill of Materials (BOM), and Inventory Records File.", "source": "Jacobs et al. (2011)", "chapter": "7", "page": "153", "fact_type": "procedural", "ctt_relevance": ["PR"]}
```

## Integration with Static KB

After Phase A (NotebookLM) completes:
1. Review all raw outputs in book directories
2. Select gold standard MCQs for few-shot examples
3. Extract and consolidate facts from all books
4. Transform to `static_kb.jsonl` format with proper schema
5. Link back to raw outputs for traceability

Path: `raw_outputs/notebooklm/KB-BOOK-002/extracted-facts.jsonl` → `data/knowledge_base/static_kb.jsonl`

## Maintenance

- **Review Cycle**: Before starting Phase B
- **Archive Old Sessions**: Move to `archive/` subdirectory if regenerated
- **Version Control**: Commit after each review/approval
- **Documentation**: Update this README if new file types are added

## References

- **[ADR-003](../../../../docs/design-docs/adr/003-textbook-mcq-generation.md)**: Stage 1 Textbook MCQ Generation
- **[Three-Stage Pipeline](../../../../docs/design-docs/three-stage-generation-pipeline.md)**: Overall benchmark generation plan
- **[Documentation Standards](../../../../docs/standards/documentation.md)**: Project-wide documentation guidelines

---

**Created**: 2025-11-01  
**Last Updated**: 2025-11-01  
**Maintainer**: Project Team  
**Status**: Active (Stage 1 Phase A in progress)
