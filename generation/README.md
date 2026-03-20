# Generation Pipeline

This directory contains the scripts and templates for generating the SCM-Cert-Bench dataset.

## Contents

- `pipeline.py` - Main generation script
- `llm_client.py` - Multi-provider LLM client with intelligent routing
- `utils.py` - Utility functions for generation
- `templates/` - Cognitive Task Template (CTT) definitions
- `shacl/` - SHACL shapes for validation

## LLM Provider Architecture

The pipeline uses a multi-provider strategy with automatic failover:
- **Primary Provider**: Google Gemini 2.5 Flash (1000 RPM, 1M TPM)
- **Fallback Provider**: Mistral AI (1 RPS, 500k TPM)
- **Development/Fast**: Groq with Llama-3.1-8b (60 RPM, 300k daily tokens)

See `generation/llm_client.py` and [ADR-006](../docs/design-docs/adr/006-free-tier-llm-strategy.md) for implementation details.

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
