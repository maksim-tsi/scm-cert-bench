# SCM-Cert-Bench: Complete Repository Structure

## 📊 Project Overview
- **Total Files**: 36
- **Python Environment**: Python 3.13 (venv)
- **Project Type**: Research Benchmark & Evaluation Suite
- **Status**: Infrastructure Complete ✅

## 📁 Complete File Tree

```
scm-cert-bench/
│
├── 📄 README.md                                      [Updated with venv setup]
├── 📄 LICENSE                                        [MIT License]
├── 📄 .gitignore                                     [Python + venv exclusions]
├── 📄 .env.example                                   [API keys template]
├── 📄 requirements.txt                               [Python 3.13 dependencies]
├── 📄 config.py                                      [Central configuration]
├── 📄 CONTRIBUTING.md                                [Contribution guidelines]
├── 📄 Datasheet_for_SCM-Cert-Bench.md               [Dataset documentation]
├── 📄 PROJECT_STRUCTURE.md                           [Detailed structure docs]
├── 📄 SETUP_SUMMARY.md                               [Setup completion summary]
│
├── 📁 venv/                                          [Python 3.13 virtual environment]
│   └── [Virtual environment files - gitignored]
│
├── 📁 data/
│   ├── 📁 benchmark/
│   │   ├── 📄 SCM-Cert-Bench_v1.0-Hybrid.jsonl       [Main benchmark - 150 questions]
│   │   ├── 📄 SCM-Cert-Bench_v1.0-Distractor.jsonl  [Adversarial variant]
│   │   └── 📄 SCM-Cert-Bench_v1.0-Contradiction.jsonl [Adversarial variant]
│   │
│   └── 📁 knowledge_base/
│       ├── 📄 README.md                              [KB documentation]
│       ├── 📄 static_kb.jsonl                        [Static textbook facts]
│       └── 📄 live_kb.jsonl                          [Web-scraped logistics data]
│
├── 📁 generation/
│   ├── 📄 __init__.py                                [Package init]
│   ├── 📄 README.md                                  [Generation docs]
│   ├── 📄 pipeline.py                                [Main generation script]
│   ├── 📄 utils.py                                   [Utilities (distance, validation)]
│   │
│   ├── 📁 templates/
│   │   ├── 📄 ctt_definitions.py                    [Template definitions]
│   │   └── 📄 example_template.json                 [Template structure example]
│   │
│   └── 📁 shacl/
│       ├── 📄 validator.py                          [SHACL validation logic]
│       └── 📄 question_shape.ttl                    [SHACL shape definitions]
│
├── 📁 evaluation/
│   ├── 📄 __init__.py                                [Package init]
│   ├── 📄 README.md                                  [Evaluation docs]
│   ├── 📄 harness.py                                 [Main evaluation harness]
│   │
│   └── 📁 llm_as_judge/
│       ├── 📄 judge.py                              [LLM judge implementation]
│       ├── 📄 judge_prompt.txt                      [Judge system prompt]
│       └── 📄 calibration_data.jsonl                [Calibration examples]
│
├── 📁 tests/
│   ├── 📄 __init__.py                                [Package init]
│   ├── 📄 conftest.py                                [Pytest fixtures]
│   ├── 📄 test_generation.py                        [Generation tests]
│   ├── 📄 test_evaluation.py                        [Evaluation tests]
│   └── 📄 test_utils.py                             [Utility tests]
│
└── 📁 scripts/
    ├── 📄 setup.sh                                   [Automated setup - executable]
    ├── 📄 quickstart.py                             [Environment validation]
    └── 📄 validate_benchmark.py                     [Benchmark validation]
```

## 🎯 Key Features Implemented

### 1. Virtual Environment (Python 3.13)
- ✅ Created with `python3.13 -m venv venv`
- ✅ Documented in README with activation instructions
- ✅ Included in .gitignore

### 2. Project Organization
- ✅ **Modular structure**: Separate generation, evaluation, and data
- ✅ **Type safety**: Python type hints throughout
- ✅ **Testing**: Pytest infrastructure with fixtures
- ✅ **Documentation**: README in each major directory

### 3. Configuration Management
- ✅ Centralized `config.py`
- ✅ Environment variables via `.env`
- ✅ Template provided (`.env.example`)

### 4. Development Tools
- ✅ Automated setup script (`scripts/setup.sh`)
- ✅ Environment validator (`scripts/quickstart.py`)
- ✅ Benchmark validator (`scripts/validate_benchmark.py`)

### 5. Documentation
- ✅ Main README with setup instructions
- ✅ CONTRIBUTING.md for contributors
- ✅ Datasheet following academic standards
- ✅ PROJECT_STRUCTURE.md with detailed breakdown
- ✅ Module-specific READMEs

## 🚀 Quick Start

```bash
# Clone and setup
git clone https://github.com/maksim-tsi/scm-cert-bench.git
cd scm-cert-bench

# Option 1: Automated setup
./scripts/setup.sh

# Option 2: Manual setup
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env and add your API keys

# Validate setup
python scripts/quickstart.py

# Run tests
pytest
```

## 📦 Dependencies (requirements.txt)

**Core Libraries:**
- pandas, numpy - Data processing
- jsonschema, pydantic - Validation
- pyshacl, rdflib - SHACL validation

**APIs & LLMs:**
- openai, anthropic - LLM integrations
- requests, httpx - HTTP clients

**Development:**
- pytest - Testing
- black, ruff - Code quality
- mypy - Type checking

**Utilities:**
- python-dotenv - Environment variables
- click, tqdm, rich - CLI tools

## 🎨 Design Philosophy

1. **Reproducibility**: Fixed Python 3.13, pinned dependencies
2. **Modularity**: Clear separation of concerns
3. **Extensibility**: Easy to add new templates/evaluations
4. **Standards**: Follows Python best practices and academic standards
5. **Documentation**: Comprehensive docs at every level

## ✅ Completion Checklist

- [x] Python 3.13 virtual environment
- [x] Complete directory structure
- [x] All placeholder files with descriptions
- [x] Comprehensive requirements.txt
- [x] Configuration management (.env)
- [x] Testing infrastructure
- [x] Utility scripts
- [x] Documentation (6 markdown files)
- [x] Type hints throughout
- [x] Example implementations

## 🎓 Academic Standards

This project follows best practices for research benchmarks:
- ✅ **Datasheet for Datasets** (Gebru et al., 2021)
- ✅ Reproducible environment setup
- ✅ Clear versioning scheme
- ✅ Comprehensive documentation
- ✅ Test coverage infrastructure
- ✅ Open source (MIT License)

---

**Status**: Ready for implementation phase 🚀
**Next**: Populate knowledge base and implement generation pipeline
