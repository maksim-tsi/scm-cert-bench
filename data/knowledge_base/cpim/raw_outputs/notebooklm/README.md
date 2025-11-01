# NotebookLM Outputs for CPIM Content

This directory contains outputs from NotebookLM sessions used to generate MCQ examples and extract structured knowledge from APICS CPIM Exam Content Manuals.

## Directory Structure

```
notebooklm/
├── KB-CPIM-001/    # CPIM Part 1: Basics of Supply Chain Management (BSCM)
├── KB-CPIM-002/    # CPIM Part 2, Book 1: Strategic Management & Master Planning
├── KB-CPIM-003/    # CPIM Part 2, Book 2: Detailed Scheduling & Execution Control
└── README.md       # This file
```

## NotebookLM Session Workflow

### 1. Session Setup
- Upload relevant CPIM content section to NotebookLM
- Define the module/section scope for the session
- Set certification-level difficulty expectations

### 2. Question Generation
- Use NotebookLM to generate MCQ examples covering key concepts
- Request questions that span different cognitive levels (recall, application, analysis)
- Focus on professional certification-level rigor

### 3. Output Capture
- Save generated questions in JSON format
- Document session summary with key concepts covered
- Track metadata (date, section, coverage, quality notes)

### 4. Validation
- Review questions for accuracy against CPIM content
- Check alignment with APICS terminology standards
- Verify appropriate difficulty level

## File Naming Conventions

### MCQ Examples
Format: `{module-section}-mcq-examples.json`

Examples:
- `part1-section-a-topic-1-mcq-examples.json` (Part 1, Section A, Topic 1)
- `module1-section-d-mcq-examples.json` (Part 2, Module 1, Section D)
- `module3-inventory-mgmt-mcq-examples.json` (Part 2, Module 3, Inventory)

### Session Summaries
Format: `KB-CPIM-XXX-{MODULE-SECTION}-SESSION-SUMMARY.md`

Examples:
- `KB-CPIM-001-SECTION-B-SESSION-SUMMARY.md`
- `KB-CPIM-002-MODULE-1-SECTION-A-SESSION-SUMMARY.md`

### Metadata Files
- `session-metadata.yaml` - Actual session tracking data
- `session-metadata-template.yaml` - Template for new sessions
- `mcq-examples-template.json` - Template for question structure

## Expected Content per Directory

### KB-CPIM-001 (Part 1)
Focus on foundational SCM concepts across 10 sections:
- Section A: Introduction to Supply Chain Management
- Section B: Demand Management
- Section C: Master Planning
- Section D: Material Requirements Planning
- Section E: Capacity Management
- Section F: Purchasing
- Section G: Inventory Management
- Section H: Execution and Control
- Section I: Physical Distribution
- Section J: Continuous Improvement

### KB-CPIM-002 (Part 2, Book 1)
Strategic and planning content across 2 modules:
- Module 1: Strategic Management of Resources (Sections A-H)
- Module 2: Master Planning of Resources (Sections A-D)

### KB-CPIM-003 (Part 2, Book 2)
Detailed operations content across 2 modules:
- Module 3: Detailed Scheduling and Planning (Sections A-E)
- Module 4: Execution and Control of Operations (Sections A-D)

## Quality Guidelines

1. **APICS Terminology**: Use official APICS Dictionary definitions
2. **Certification Level**: Match CPIM exam difficulty and style
3. **Practical Application**: Focus on real-world scenarios, not just recall
4. **Concept Coverage**: Ensure comprehensive coverage of learning objectives
5. **Distractor Quality**: Create plausible distractors that test understanding

## Integration with Benchmark Pipeline

NotebookLM outputs serve as:
1. **Raw Material**: Initial question bank for refinement
2. **Concept Validation**: Verify coverage of CPIM learning objectives
3. **Difficulty Calibration**: Establish baseline for certification-level questions
4. **CTT Mapping**: Identify which cognitive task templates apply
5. **Terminology Reference**: Extract official definitions and formulas

## Copyright Notice

⚠️ **IMPORTANT**: CPIM content is copyrighted by APICS/ASCM. Raw outputs containing substantial CPIM content should:
- NOT be committed to public repositories
- Be kept for internal project use only
- Follow APICS/ASCM intellectual property guidelines
- Be properly attributed when generating derivative works

## Templates

Template files are provided to ensure consistency:
- `mcq-examples-template.json`: Standard question JSON structure
- `session-metadata-template.yaml`: Standard session tracking format

Copy templates to create new session files with consistent structure.
