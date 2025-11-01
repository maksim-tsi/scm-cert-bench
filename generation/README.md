# Generation Pipeline

This directory contains the scripts and templates for generating the SCM-Cert-Bench dataset.

## Contents

- `pipeline.py` - Main generation script
- `utils.py` - Utility functions for generation
- `templates/` - Cognitive Task Template (CTT) definitions
- `shacl/` - SHACL shapes for validation

## Generation Process

1. Load knowledge base (static + live data)
2. Load cognitive task templates
3. Generate questions by instantiating templates with KB facts
4. Apply adversarial transformations (distractor, contradiction)
5. Validate with SHACL shapes
6. Export to JSONL format

## Usage

```bash
# Activate virtual environment
source ../venv/bin/activate

# Run generation pipeline
python pipeline.py --output ../data/benchmark/ --num-questions 150
```

## Template Structure

Each cognitive task template defines:
- Template ID and category
- Required cognitive skills
- Input parameters (with types and constraints)
- Required grounding facts from KB
- Tool requirements (Python, Maps API, etc.)
- Question generation pattern
- Expected answer format
