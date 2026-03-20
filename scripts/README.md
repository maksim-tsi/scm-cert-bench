# Scripts Directory

This directory contains utility scripts for setup, provider checks, data validation, and maintenance workflows.

## Scripts Index

- `setup.sh`: Bootstraps local development by creating/activating `venv`, installing `requirements.txt`, and creating `.env` from template.
- `quickstart.py`: Runs environment and project sanity checks (Python version, venv, dependencies, structure, config).
- `validate_benchmark.py`: Validates benchmark JSONL files for JSON structure, required fields, and key format constraints.
- `prepare_public_release.sh`: Creates a sanitized public release branch by removing copyright-sensitive/training artifacts.
- `mistral_ocr.py`: Converts a Mistral uploaded file to markdown and saves it to a caller-provided output path.
- `migrate_kb_cpim_001_json.py`: Migrates KB-CPIM-001 JSON files to the standardized benchmark schema.
- `test_all_providers.py`: Runs connectivity/configuration checks across Gemini, Groq, and Mistral providers.
- `test_llm_client.py`: Exercises the multi-provider client behavior (selection, fallback, usage tracking).
- `test_gemini.py`: Standalone connectivity and basic completion test for Google Gemini.
- `test_groq.py`: Standalone connectivity and basic completion test for Groq.
- `test_mistral.py`: Standalone connectivity and basic completion test for Mistral.
- `test_auth_methods.py`: Deprecated AgentRouter authentication experiment placeholder.
- `test_auth_simple.py`: Deprecated AgentRouter authentication diagnostic placeholder.

## Mistral OCR Usage

Script: `scripts/mistral_ocr.py`

Purpose:
- Convert an already uploaded Mistral file into markdown using Mistral OCR.
- Save the converted markdown to a path you provide.

### Prerequisites

1. Virtual environment is available and healthy:
   - `python3.13 -m venv venv` (if missing)
   - `./venv/bin/pip install -r requirements.txt`
2. `.env` exists in repo root and contains:
   - `MISTRAL_API_KEY=...`
3. You already have a Mistral `file_id` for a document uploaded to your Mistral account.

### Required Parameters

The script requires all three parameters:
- `--file_id`: Mistral file ID to OCR
- `--file_name`: Logical name for the document metadata
- `--output_path`: Path where markdown will be written

### Command

```bash
./venv/bin/python scripts/mistral_ocr.py \
  --file_id YOUR_FILE_ID \
  --file_name YOUR_DOC_NAME \
  --output_path data/knowledge_base/cpim/raw_outputs/YOUR_DOC_NAME.md
```

### Behavior

- Loads `MISTRAL_API_KEY` from `.env`
- Requests a signed URL for `file_id`
- Runs OCR with model `mistral-ocr-latest`
- Concatenates markdown from OCR pages
- Creates parent directories for `output_path` if needed
- Writes UTF-8 markdown output to `output_path`

### Exit Codes

- `0`: Success
- `1`: Failure (missing API key, import/API issue, invalid OCR response, or write failure)

### Quick Checks

```bash
./venv/bin/python scripts/mistral_ocr.py --help
./venv/bin/python -m py_compile scripts/mistral_ocr.py
```

### Troubleshooting

- If import fails for Mistral client, reinstall deps in venv:
  - `./venv/bin/pip install -r requirements.txt`
- If venv python is broken after local Python upgrades, recreate venv:
  - `mv venv venv.broken.$(date +%Y%m%d%H%M%S)`
  - `python3.13 -m venv venv`
  - `./venv/bin/pip install -r requirements.txt`
