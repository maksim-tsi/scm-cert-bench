# SCM-Cert-Bench Project Structure

```
scm-cert-bench/
├── AGENTS.md                         # Agent instructions (repo-wide)
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore rules
├── LICENSE                           # MIT License
├── README.md                         # Main project documentation
├── CONTRIBUTING.md                   # Contribution guidelines
├── config.py                         # Central configuration
├── requirements.txt                  # Python dependencies
│
├── venv/                             # Python 3.13 virtual environment (gitignored)
│
├── docs/                             # Canonical documentation (see docs/index.md)
│
├── data/                             # Data directory
│   ├── benchmark/                    # Final benchmark datasets
│   │   ├── SCM-Cert-Bench_v1.0-Hybrid.jsonl          # Main benchmark (150 questions)
│   │   ├── SCM-Cert-Bench_v1.0-Distractor.jsonl     # Distractor variant
│   │   └── SCM-Cert-Bench_v1.0-Contradiction.jsonl  # Contradiction variant
│   │
│   ├── textbooks/                    # Local-only textbook sources (gitignored)
│   └── cpim/                         # Local-only CPIM manuals (gitignored)
│
│   └── knowledge_base/               # Hybrid knowledge base
│       ├── README.md                 # KB documentation
│       ├── static_kb.jsonl           # Static facts from textbooks/CPIM
│       └── live_kb.jsonl             # Dynamic web-scraped logistics data
│
├── generation/                       # Benchmark generation pipeline
│   ├── __init__.py
│   ├── README.md                     # Generation documentation
│   ├── pipeline.py                   # Main generation script
│   ├── utils.py                      # Utility functions
│   │
│   ├── templates/                    # Cognitive Task Templates (CTTs)
│   │   ├── ctt_definitions.py       # Template definitions
│   │   └── example_template.json    # Example template structure
│   │
│   └── shacl/                        # SHACL validation
│       ├── validator.py              # Validation logic
│       └── question_shape.ttl        # SHACL shapes for questions
│
├── evaluation/                       # Evaluation harness
│   ├── __init__.py
│   ├── README.md                     # Evaluation documentation
│   ├── harness.py                    # Main evaluation harness
│   │
│   └── llm_as_judge/                 # LLM-as-judge module
│       ├── judge.py                  # Judge implementation
│       ├── judge_prompt.txt          # System prompt for judge
│       └── calibration_data.jsonl   # Calibration examples
│
├── tests/                            # Unit tests
│   ├── __init__.py
│   ├── conftest.py                   # Pytest fixtures
│   ├── test_generation.py           # Generation tests
│   ├── test_evaluation.py           # Evaluation tests
│   └── test_utils.py                # Utility tests
│
└── scripts/                          # Utility scripts
    ├── setup.sh                      # Project setup script
    ├── quickstart.py                 # Quick start validation
    └── validate_benchmark.py         # Benchmark validation
```

## File Descriptions

### Root Level

- **README.md**: Main project documentation with overview, installation, and usage
- **AGENTS.md**: Agent instructions (engineering harness conventions)
- **config.py**: Central configuration file with paths, settings, and constants
- **requirements.txt**: Python package dependencies
- **.env.example**: Template for environment variables (API keys)
- **CONTRIBUTING.md**: Guidelines for contributing to the project
- **docs/**: Canonical documentation (start at `docs/index.md`)

### Data Directory

- **data/benchmark/**: Contains the three benchmark variants (Hybrid, Distractor, Contradiction)
- **data/knowledge_base/**: Static and live knowledge bases used for question generation
- **data/textbooks/**: Local-only textbook sources (gitignored)
- **data/cpim/**: Local-only CPIM manuals (gitignored)

### Generation Directory

- **pipeline.py**: Orchestrates the entire benchmark generation process
- **utils.py**: Helper functions for generation (distance calc, UN/LOCODE validation, etc.)
- **templates/**: Cognitive Task Template definitions for different question types
- **shacl/**: SHACL validation rules and validator implementation

### Evaluation Directory

- **harness.py**: Main evaluation framework for testing agents
- **llm_as_judge/**: LLM-based automated evaluation system

### Tests Directory

- **conftest.py**: Shared pytest fixtures
- **test_*.py**: Unit tests for different modules

### Scripts Directory

- **setup.sh**: Automated setup script (creates venv, installs deps)
- **quickstart.py**: Validates environment and shows next steps
- **validate_benchmark.py**: Validates benchmark JSONL files

## Key Design Decisions

1. **Modular Structure**: Clear separation between generation, evaluation, and data
2. **Type Safety**: Python type hints throughout for better IDE support
3. **Testing**: Comprehensive test coverage with pytest
4. **Documentation**: README files in each major directory
5. **Configuration**: Centralized config.py for easy maintenance
6. **Environment**: Python 3.13 venv for reproducibility
7. **Standards**: Follows Python best practices (PEP 8, Black formatting)

## Getting Started

```bash
# Run automated setup
./scripts/setup.sh

# Or manual setup
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Validate setup
python scripts/quickstart.py

# Run tests
pytest
```
