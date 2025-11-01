# CPIM Raw Outputs

This directory contains raw outputs from various generation tools used to extract structured data from CPIM Exam Content Manuals.

## Structure

```
raw_outputs/
├── notebooklm/              # Outputs from NotebookLM sessions
│   ├── KB-CPIM-001/         # CPIM Part 1: Basics of Supply Chain Management
│   ├── KB-CPIM-002/         # CPIM Part 2, Book 1: SMR & MPR
│   └── KB-CPIM-003/         # CPIM Part 2, Book 2: DSP & ECO
└── README.md                # This file
```

## Purpose

Raw outputs serve multiple purposes:
1. **Source Traceability**: Maintain complete record of how structured data was extracted
2. **Quality Validation**: Review original extraction outputs for accuracy
3. **Iterative Refinement**: Compare different extraction attempts and methods
4. **Reproducibility**: Document the extraction process for future updates

## NotebookLM Sessions

The `notebooklm/` directory contains outputs from interactive NotebookLM sessions where:
- CPIM content is analyzed section by section
- MCQ examples are generated based on certification-level difficulty
- Session summaries capture key concepts and terminology
- Metadata tracks the extraction process

### Expected Files per Session

Each `KB-CPIM-XXX/` subdirectory may contain:
- `*-mcq-examples.json`: Generated multiple-choice questions
- `*-SESSION-SUMMARY.md`: Summary of concepts covered in the session
- `session-metadata.yaml`: Tracking information for the session
- `mcq-examples-template.json`: Template for consistent question structure
- `session-metadata-template.yaml`: Template for session tracking

## Usage in Pipeline

Raw outputs are:
1. **Extracted**: From NotebookLM or other generation tools
2. **Validated**: Checked for accuracy and alignment with CPIM standards
3. **Transformed**: Converted to benchmark question format
4. **Archived**: Stored here for reference and future refinement

## CPIM Coverage

### KB-CPIM-001: Part 1 - Basics of Supply Chain Management
- 10 sections (A-J) covering foundational SCM topics
- Entry-level certification content
- Focus areas: Demand management, MRP, inventory, execution, continuous improvement

### KB-CPIM-002: Part 2, Book 1 - Strategic Management & Master Planning
- Module 1: Strategic Management of Resources (8 sections)
- Module 2: Master Planning of Resources (4 sections)
- Focus areas: Strategy, finance, S&OP, advanced planning, distribution

### KB-CPIM-003: Part 2, Book 2 - Detailed Scheduling & Execution Control
- Module 3: Detailed Scheduling and Planning (5 sections)
- Module 4: Execution and Control of Operations (4 sections)
- Focus areas: Inventory management, capacity planning, scheduling, quality, design

## Best Practices

1. **Naming Conventions**: Use descriptive names that include module/section identifiers
2. **Session Organization**: Group related outputs by learning module or topic
3. **Metadata Completeness**: Always include session metadata for traceability
4. **Version Control**: DO NOT commit raw outputs to the public repository (copyrighted content)
5. **Documentation**: Include README or summary files explaining the extraction context

## Notes

- Raw outputs may contain copyrighted CPIM content and should NOT be publicly distributed
- This directory is typically .gitignored to prevent accidental publication
- Keep raw outputs for internal project use and validation only
- Follow APICS/ASCM intellectual property guidelines
