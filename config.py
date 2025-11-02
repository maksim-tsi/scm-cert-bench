"""
Configuration settings for SCM-Cert-Bench

Central configuration for the benchmark generation and evaluation.
"""

import os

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

# LLM Provider Settings (ADR-006: Free-Tier Multi-Provider Strategy)
# Multi-provider architecture with automatic fallbacks and rate limit management
# Primary providers: Google Gemini, Mistral, Groq

# Provider priority by task (ADR-006)
LLM_TASK_PROVIDERS = {
    "knowledge_extraction": ["gemini", "mistral"],
    "mcq_generation": ["gemini", "mistral", "groq"],
    "complex_generation": ["gemini", "mistral"],
    "judge": ["groq", "gemini", "mistral"],
    "development": ["groq", "gemini", "mistral"],
}

# Model identifiers per provider
LLM_MODELS = {
    "gemini": {
        "knowledge_extraction": "gemini-2.5-flash",
        "mcq_generation": "gemini-2.5-flash",
        "complex_generation": "gemini-2.5-flash",
        "judge": "gemini-2.5-flash",
        "development": "gemini-2.5-flash",
    },
    "mistral": {
        "knowledge_extraction": "mistral-small-latest",
        "mcq_generation": "mistral-small-latest",
        "complex_generation": "mistral-small-latest",
        "judge": "mistral-small-latest",
        "development": "mistral-small-latest",
    },
    "groq": {
        "mcq_generation": "llama-3.1-8b-instant",
        "judge": "llama-3.1-8b-instant",  # Fast inference for evaluation
        "development": "llama-3.1-8b-instant",
    },
}

# Rate limit configuration (ADR-006)
RATE_LIMITS = {
    "gemini": {
        "rpm": 1000,
        "rpd": 10000,
        "tpm": 1000000,
        "tpd": None,  # No daily limit
    },
    "mistral": {
        "rps": 1,
        "rpm": 60,
        "tpm": 500000,
        "tpd": None,
    },
    "groq": {
        "rpm": 60,
        "rpd": 1000,
        "tpm": 10000,
        "tpd": 300000,  # Critical daily limit
    },
}

# Evaluation settings
JUDGE_TEMPERATURE = 0.0
EVALUATION_METRICS = ["correctness", "reasoning_quality", "tool_usage"]

# API Keys (load from environment variables)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
MAPS_API_KEY = os.getenv("MAPS_API_KEY", "")

# Cost tracking
TRACK_COSTS = True  # Enable token usage and cost tracking

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
