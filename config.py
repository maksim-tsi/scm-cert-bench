"""
Configuration settings for SCM-Cert-Bench

Central configuration for the benchmark generation and evaluation.
"""

# Benchmark metadata
BENCHMARK_VERSION = "1.0"
BENCHMARK_NAME = "SCM-Cert-Bench"

# Paths
DATA_DIR = "data"
BENCHMARK_DIR = f"{DATA_DIR}/benchmark"
KB_DIR = f"{DATA_DIR}/knowledge_base"
GENERATION_DIR = "generation"
EVALUATION_DIR = "evaluation"

# Benchmark parameters
NUM_QUESTIONS = 150
COGNITIVE_TEMPLATES = ["QMCO", "QOPT", "QANA", "QDES", "QEVAL"]

# Template distribution (number of questions per template)
TEMPLATE_DISTRIBUTION = {
    "QMCO": 30,  # Quantitative Multi-Criteria Optimization
    "QOPT": 35,  # Quantitative Optimization
    "QANA": 40,  # Quantitative Analysis
    "QDES": 25,  # Qualitative Design
    "QEVAL": 20, # Qualitative Evaluation
}

# Knowledge base settings
KB_REFRESH_DAYS = 90  # Refresh live KB every 90 days

# Evaluation settings
LLM_JUDGE_MODEL = "gpt-4"
JUDGE_TEMPERATURE = 0.0
EVALUATION_METRICS = ["correctness", "reasoning_quality", "tool_usage"]

# API settings (load from environment variables)
import os
MAPS_API_KEY = os.getenv("MAPS_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
