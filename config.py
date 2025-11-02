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

# LLM Provider Settings
# ADR-005 (AgentRouter) was deprecated; prefer direct provider APIs.
# Set LLM_PROVIDER to one of: 'openai', 'anthropic', 'google', 'deepseek', or 'custom'.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "")  # Optional: provider custom base URL

# Model selection by task (ADR-005)
LLM_MODELS = {
    "knowledge_extraction": "gemini-2.0-flash-exp",        # Gemini 2.5 Flash
    "mcq_generation": "deepseek-chat",                      # DeepSeek-V3
    "complex_generation": "claude-3-5-sonnet-20241022",     # Claude 3.5 Sonnet
    "judge": "gpt-4o",                                      # GPT-5
    "development": "claude-3-5-haiku-20241022",             # Claude 3.5 Haiku
}

# Evaluation settings
LLM_JUDGE_MODEL = LLM_MODELS["judge"]  # GPT-5
JUDGE_TEMPERATURE = 0.0
EVALUATION_METRICS = ["correctness", "reasoning_quality", "tool_usage"]

# API settings (load from environment variables)
import os
# Use direct provider API keys. Example: OPENAI_API_KEY for OpenAI.
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
MAPS_API_KEY = os.getenv("MAPS_API_KEY", "")

# Cost tracking
TRACK_COSTS = True  # Enable token usage and cost tracking

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
