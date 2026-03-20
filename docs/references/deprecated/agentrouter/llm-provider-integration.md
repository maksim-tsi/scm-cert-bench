---
title: "AgentRouter LLM Provider Integration Guide"
author: "Maksim Ilin"
date: "2025-11-02"
version: "1.0.0"
status: "Implementation Guide"
related_adr: "ADR-005"
last_updated: "2025-11-02"
---

# AgentRouter LLM Provider Integration Guide

> DEPRECATION NOTICE: AgentRouter integration has been attempted and subsequently deprecated for SCM-Cert-Bench due to inaccessible/inconsistent connectivity in our environment. This document is retained for reference only. For current implementation, prefer direct provider integrations (OpenAI, Anthropic, Google, DeepSeek). See `docs/design-docs/adr/005-llm-provider-architecture.md` for details.

## Purpose

This document provides technical implementation details for integrating AgentRouter as the unified LLM provider for SCM-Cert-Bench, as specified in **ADR-005**.

---

## Quick Start

### 1. Environment Setup

```bash
# Install dependencies
pip install openai>=1.6.0 python-dotenv>=1.0.0

# Create .env file
cp .env.example .env

# Add your AgentRouter API key
echo "AGENTROUTER_API_KEY=your-key-here" >> .env
```

### 2. Register for AgentRouter

1. Visit https://agentrouter.org
2. Sign up for an account
3. Navigate to API Keys section
4. Generate a new API key
5. Copy key to `.env` file

**Trial Credits**: New accounts typically receive $100-200 in trial credits for testing.

### 3. Verify Installation

```python
# test_agentrouter.py
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AGENTROUTER_API_KEY"),
    base_url="https://agentrouter.org/v1"
)

# Test all models
models = {
    "gemini": "gemini-2.0-flash-exp",
    "deepseek": "deepseek-chat",
    "claude_sonnet": "claude-3-5-sonnet-20241022",
    "gpt5": "gpt-4o",
    "claude_haiku": "claude-3-5-haiku-20241022",
}

for name, model_id in models.items():
    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=[{"role": "user", "content": "Say 'OK' if you can hear me."}],
            temperature=0
        )
        print(f"✅ {name}: {response.choices[0].message.content}")
    except Exception as e:
        print(f"❌ {name}: {e}")
```

---

## Architecture

### Directory Structure

```
generation/
├── llm_client.py         # NEW: Unified LLM client wrapper
├── pipeline.py           # UPDATED: Use llm_client
├── utils.py
└── templates/

evaluation/
├── llm_as_judge/
│   ├── judge.py          # UPDATED: Use llm_client for GPT-5
│   └── judge_prompt.txt
└── harness.py            # UPDATED: Use new judge

config.py                 # UPDATED: Add AgentRouter settings
requirements.txt          # UPDATED: Ensure openai>=1.6.0
.env.example              # UPDATED: Add AGENTROUTER_API_KEY
```

---

## Implementation

### Core Module: `generation/llm_client.py`

```python
"""
Unified LLM Client for SCM-Cert-Bench

Provides a consistent interface to all LLM models via AgentRouter.
Implements task-specific model selection as per ADR-005.
"""

import os
from typing import List, Dict, Optional, Literal
from openai import OpenAI
from dotenv import load_dotenv
import logging

load_dotenv()
logger = logging.getLogger(__name__)

# Model configuration from ADR-005
MODEL_CONFIG = {
    "knowledge_extraction": {
        "model_id": "gemini-2.0-flash-exp",
        "provider": "Google",
        "cost_per_1m_input": 0.15,
        "cost_per_1m_output": 0.60,
        "context_window": 1_000_000,
    },
    "mcq_generation": {
        "model_id": "deepseek-chat",
        "provider": "DeepSeek",
        "cost_per_1m_input": 0.27,
        "cost_per_1m_output": 1.10,
        "context_window": 128_000,
    },
    "complex_generation": {
        "model_id": "claude-3-5-sonnet-20241022",
        "provider": "Anthropic",
        "cost_per_1m_input": 3.00,
        "cost_per_1m_output": 15.00,
        "context_window": 200_000,
    },
    "judge": {
        "model_id": "gpt-4o",  # GPT-5
        "provider": "OpenAI",
        "cost_per_1m_input": 1.25,
        "cost_per_1m_output": 10.00,
        "context_window": 400_000,
    },
    "development": {
        "model_id": "claude-3-5-haiku-20241022",
        "provider": "Anthropic",
        "cost_per_1m_input": 0.80,
        "cost_per_1m_output": 4.00,
        "context_window": 200_000,
    },
}

TaskType = Literal[
    "knowledge_extraction",
    "mcq_generation", 
    "complex_generation",
    "judge",
    "development"
]


class LLMClient:
    """Unified client for all LLM interactions via AgentRouter."""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://agentrouter.org/v1",
        track_costs: bool = True
    ):
        """
        Initialize the LLM client.
        
        Args:
            api_key: AgentRouter API key (defaults to AGENTROUTER_API_KEY env var)
            base_url: AgentRouter base URL
            track_costs: Whether to track and log token usage costs
        """
        self.api_key = api_key or os.getenv("AGENTROUTER_API_KEY")
        if not self.api_key:
            raise ValueError(
                "AgentRouter API key not found. Set AGENTROUTER_API_KEY "
                "environment variable or pass api_key parameter."
            )
        
        self.client = OpenAI(api_key=self.api_key, base_url=base_url)
        self.track_costs = track_costs
        self.usage_stats = {task: {"calls": 0, "cost": 0.0} for task in MODEL_CONFIG}
    
    def get_model_for_task(self, task: TaskType) -> str:
        """Get the model ID for a specific task."""
        return MODEL_CONFIG[task]["model_id"]
    
    def complete(
        self,
        task: TaskType,
        messages: List[Dict[str, str]],
        temperature: float = 0.0,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        """
        Generate a completion for the given task.
        
        Args:
            task: Task type (determines which model to use)
            messages: List of message dicts with 'role' and 'content'
            temperature: Sampling temperature (0.0 for deterministic)
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters for the API
        
        Returns:
            Generated text content
        """
        model_id = self.get_model_for_task(task)
        
        logger.info(f"Calling {model_id} for task: {task}")
        
        try:
            response = self.client.chat.completions.create(
                model=model_id,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs
            )
            
            # Track costs if enabled
            if self.track_costs and response.usage:
                self._track_usage(task, response.usage)
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Error calling {model_id}: {e}")
            raise
    
    def _track_usage(self, task: TaskType, usage):
        """Track token usage and costs."""
        config = MODEL_CONFIG[task]
        
        input_cost = (usage.prompt_tokens / 1_000_000) * config["cost_per_1m_input"]
        output_cost = (usage.completion_tokens / 1_000_000) * config["cost_per_1m_output"]
        total_cost = input_cost + output_cost
        
        self.usage_stats[task]["calls"] += 1
        self.usage_stats[task]["cost"] += total_cost
        
        logger.info(
            f"Usage - Task: {task}, Model: {config['model_id']}, "
            f"Tokens: {usage.prompt_tokens}in/{usage.completion_tokens}out, "
            f"Cost: ${total_cost:.4f}"
        )
    
    def get_usage_summary(self) -> Dict:
        """Get summary of token usage and costs."""
        total_cost = sum(stats["cost"] for stats in self.usage_stats.values())
        return {
            "by_task": self.usage_stats,
            "total_cost": total_cost,
        }
    
    def reset_usage_stats(self):
        """Reset usage tracking statistics."""
        self.usage_stats = {task: {"calls": 0, "cost": 0.0} for task in MODEL_CONFIG}


# Convenience functions
def create_client(**kwargs) -> LLMClient:
    """Create a new LLM client instance."""
    return LLMClient(**kwargs)


def extract_knowledge(client: LLMClient, text: str, **kwargs) -> str:
    """Extract knowledge facts from textbook content."""
    messages = [
        {"role": "system", "content": "You are a knowledge extraction assistant."},
        {"role": "user", "content": text}
    ]
    return client.complete("knowledge_extraction", messages, **kwargs)


def generate_mcq(client: LLMClient, fact: str, examples: List[str], **kwargs) -> str:
    """Generate an MCQ from a knowledge fact."""
    messages = [
        {"role": "system", "content": "You are an MCQ generation assistant."},
        {"role": "user", "content": f"Fact: {fact}\n\nExamples: {examples}"}
    ]
    return client.complete("mcq_generation", messages, **kwargs)


def generate_complex_question(
    client: LLMClient,
    template: str,
    static_kb: List[str],
    live_kb: List[str],
    **kwargs
) -> str:
    """Generate a complex cognitive task question."""
    messages = [
        {"role": "system", "content": "You are a complex question generation assistant."},
        {"role": "user", "content": f"Template: {template}\nStatic KB: {static_kb}\nLive KB: {live_kb}"}
    ]
    return client.complete("complex_generation", messages, **kwargs)


def judge_response(
    client: LLMClient,
    question: str,
    agent_answer: str,
    ground_truth: str,
    **kwargs
) -> str:
    """Evaluate an agent response using LLM-as-judge."""
    messages = [
        {"role": "system", "content": "You are an expert evaluator for SCM AI systems."},
        {"role": "user", "content": f"Question: {question}\nAgent Answer: {agent_answer}\nGround Truth: {ground_truth}"}
    ]
    return client.complete("judge", messages, **kwargs)
```

### Updated `config.py`

```python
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

# LLM Provider Settings (ADR-005)
# See docs/design-docs/adr/005-llm-provider-architecture.md for details
LLM_PROVIDER = "agentrouter"
LLM_BASE_URL = "https://agentrouter.org/v1"

# Model selection by task (ADR-005)
LLM_MODELS = {
    "knowledge_extraction": "gemini-2.0-flash-exp",
    "mcq_generation": "deepseek-chat",
    "complex_generation": "claude-3-5-sonnet-20241022",
    "judge": "gpt-4o",  # GPT-5
    "development": "claude-3-5-haiku-20241022",
}

# Evaluation settings
LLM_JUDGE_MODEL = LLM_MODELS["judge"]  # GPT-5
JUDGE_TEMPERATURE = 0.0
EVALUATION_METRICS = ["correctness", "reasoning_quality", "tool_usage"]

# API settings (load from environment variables)
import os
AGENTROUTER_API_KEY = os.getenv("AGENTROUTER_API_KEY", "")
MAPS_API_KEY = os.getenv("MAPS_API_KEY", "")

# Legacy - kept for backward compatibility
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Cost tracking
TRACK_COSTS = True  # Enable token usage and cost tracking
```

### Updated `.env.example`

```bash
# SCM-Cert-Bench Environment Configuration

# ============================================================================
# LLM Provider (AgentRouter) - Required
# ============================================================================
# Register at: https://agentrouter.org
# See ADR-005 for details on model selection
AGENTROUTER_API_KEY=your_agentrouter_api_key_here

# ============================================================================
# External APIs - Required for Benchmark Generation
# ============================================================================
# Google Maps API (for Stage 3 route calculations)
MAPS_API_KEY=your_google_maps_api_key_here

# ============================================================================
# Legacy / Optional
# ============================================================================
# OpenAI API (kept for backward compatibility, not actively used)
OPENAI_API_KEY=your_openai_api_key_here

# ============================================================================
# Development Settings
# ============================================================================
# Set to 'development' for testing with Claude 3.5 Haiku
ENVIRONMENT=production

# Enable detailed logging
LOG_LEVEL=INFO

# ============================================================================
# Cost Tracking
# ============================================================================
# Enable token usage and cost tracking
TRACK_COSTS=true

# Monthly cost alert threshold (USD)
COST_ALERT_THRESHOLD=150
```

---

## Usage Examples

### Example 1: Knowledge Extraction (Stage 1)

```python
from generation.llm_client import create_client
import json

# Initialize client
client = create_client()

# Load textbook chapter
with open("data/knowledge_base/textbooks/source/chapter1.md", "r") as f:
    chapter_text = f.read()

# Extract knowledge facts
prompt = f"""
Extract structured knowledge facts from the following SCM textbook chapter.
For each fact, provide:
1. A clear, concise statement of the fact
2. The specific citation (page number or section)
3. The type of knowledge (definition, formula, process, principle)

Format as JSON array.

Chapter:
{chapter_text}
"""

messages = [
    {"role": "system", "content": "You are an expert at extracting structured knowledge from SCM textbooks."},
    {"role": "user", "content": prompt}
]

response = client.complete(
    task="knowledge_extraction",
    messages=messages,
    temperature=0.0
)

# Parse and save facts
facts = json.loads(response)
print(f"Extracted {len(facts)} knowledge facts")
print(f"Cost so far: ${client.get_usage_summary()['total_cost']:.2f}")
```

### Example 2: MCQ Generation (Stage 1)

```python
from generation.llm_client import create_client

client = create_client()

# Load few-shot examples from NotebookLM (ADR-003 Phase A)
with open("generation/templates/few_shot_examples.json", "r") as f:
    examples = json.load(f)

# Generate MCQ from a knowledge fact
fact = {
    "text": "The Economic Order Quantity (EOQ) minimizes total inventory costs by balancing ordering costs and holding costs.",
    "citation": "KB-BOOK-001, Chapter 3, p. 87",
    "type": "principle"
}

prompt = f"""
Generate a high-quality multiple-choice question based on this knowledge fact:

Fact: {fact['text']}
Source: {fact['citation']}

Requirements:
- Test understanding of the principle
- 4 answer options (A, B, C, D)
- Include plausible distractors
- Provide explanation for correct answer

Use these examples as a reference for format and quality:
{json.dumps(examples[:3], indent=2)}
"""

messages = [
    {"role": "system", "content": "You are an expert at creating SCM certification-level MCQs."},
    {"role": "user", "content": prompt}
]

mcq = client.complete(
    task="mcq_generation",
    messages=messages,
    temperature=0.3  # Slight creativity for variety
)

print(mcq)
```

### Example 3: Complex Question Generation (Stage 3)

```python
from generation.llm_client import create_client

client = create_client()

# Load hybrid knowledge base
with open("data/knowledge_base/static_kb.jsonl", "r") as f:
    static_facts = [json.loads(line) for line in f]

with open("data/knowledge_base/live_kb.jsonl", "r") as f:
    live_data = [json.loads(line) for line in f]

# Generate QMCO (Multi-Criteria Optimization) question
template = """
Generate a multi-criteria optimization question that requires:
1. Retrieving current logistics data (ports, routes, costs)
2. Applying supply chain principles from textbooks
3. Using external tools (Python for calculations, Maps API for routes)
4. Synthesizing a recommendation with justification

Scenario: Compare transportation modes between two European ports
Constraints: Cost, time, carbon footprint
Required tools: Maps API, Python interpreter
"""

messages = [
    {
        "role": "system",
        "content": "You are an expert at creating complex SCM cognitive task questions."
    },
    {
        "role": "user",
        "content": f"{template}\n\nAvailable Static Facts: {static_facts[:5]}\nAvailable Live Data: {live_data[:5]}"
    }
]

question = client.complete(
    task="complex_generation",
    messages=messages,
    temperature=0.5,
    max_tokens=2000
)

print(question)
```

### Example 4: LLM-as-Judge Evaluation

```python
from generation.llm_client import create_client
import json

client = create_client()

# Load judge prompt
with open("evaluation/llm_as_judge/judge_prompt.txt", "r") as f:
    judge_system_prompt = f.read()

# Evaluation data
question = "A shipment must move from Gdansk to Barcelona. Calculate the most cost-effective route."
agent_answer = "The most cost-effective option is rail transport at €3,582.50..."
ground_truth = "The most cost-effective option is rail transport with total cost of €3,582.50..."
tool_trace = ["maps_api.get_route()", "python.calculate_cost()"]

evaluation_prompt = f"""
Question: {question}

Agent's Answer: {agent_answer}

Ground Truth: {ground_truth}

Tool Usage Trace: {tool_trace}

Evaluate the agent's response according to the criteria in your system prompt.
"""

messages = [
    {"role": "system", "content": judge_system_prompt},
    {"role": "user", "content": evaluation_prompt}
]

evaluation = client.complete(
    task="judge",
    messages=messages,
    temperature=0.0  # Deterministic evaluation
)

scores = json.loads(evaluation)
print(f"Correctness: {scores['correctness_score']}/10")
print(f"Reasoning: {scores['reasoning_score']}/10")
print(f"Tool Usage: {scores['tool_usage_score']}/10")
print(f"Overall: {scores['overall_score']}/10")
```

---

## Cost Tracking & Monitoring

### View Usage Summary

```python
from generation.llm_client import create_client

client = create_client(track_costs=True)

# ... perform operations ...

# Get usage summary
summary = client.get_usage_summary()

print("\n=== LLM Usage Summary ===")
for task, stats in summary["by_task"].items():
    print(f"{task}:")
    print(f"  Calls: {stats['calls']}")
    print(f"  Cost: ${stats['cost']:.2f}")

print(f"\nTotal Cost: ${summary['total_cost']:.2f}")
```

### Export Usage Logs

```python
import json
from datetime import datetime

# Save usage report
report = {
    "date": datetime.now().isoformat(),
    "usage": client.get_usage_summary(),
    "models": config.LLM_MODELS,
}

with open(f"logs/usage_{datetime.now().date()}.json", "w") as f:
    json.dump(report, f, indent=2)
```

---

## Testing Checklist

### Phase 1: Connection Validation

- [ ] AgentRouter account created
- [ ] API key added to `.env`
- [ ] Test script confirms all 5 models accessible
- [ ] Token usage tracking working

### Phase 2: Pipeline Integration

- [ ] `llm_client.py` module created
- [ ] Knowledge extraction working with Gemini 2.5 Flash
- [ ] MCQ generation working with DeepSeek-V3
- [ ] Development mode using Claude 3.5 Haiku
- [ ] Cost tracking logs match expectations

### Phase 3: Complex Generation & Evaluation

- [ ] Stage 3 questions generated with Claude 3.5 Sonnet
- [ ] LLM-as-judge working with GPT-5
- [ ] Evaluation harness integrated
- [ ] Full pipeline runs end-to-end

### Phase 4: Production Readiness

- [ ] Pipeline deployed to `skz-stg`
- [ ] Monitoring configured
- [ ] Backup/fallback tested
- [ ] Documentation complete

---

## Troubleshooting

### Issue: API Key Not Found

**Error**: `ValueError: AgentRouter API key not found`

**Solution**:
```bash
# Verify .env file exists
ls -la .env

# Check if key is set
cat .env | grep AGENTROUTER_API_KEY

# Reload environment
source .env  # bash/zsh
```

### Issue: Model Not Available

**Error**: `Model 'xyz' not found`

**Solution**:
- Verify model ID spelling matches AgentRouter documentation
- Check AgentRouter dashboard for model availability
- Review ADR-005 Section 8 for correct model identifiers

### Issue: Rate Limiting

**Error**: `429 Too Many Requests`

**Solution**:
- Implement exponential backoff in `llm_client.py`
- Reduce batch size for generation tasks
- Contact AgentRouter support to increase rate limits

### Issue: High Costs

**Observation**: Costs exceeding projections

**Actions**:
1. Review usage logs: `client.get_usage_summary()`
2. Check for unexpected model usage (e.g., using Claude Sonnet where Haiku would suffice)
3. Verify temperature=0 for deterministic tasks
4. Consider implementing prompt caching for repeated contexts

---

## Next Steps

1. **Complete Phase 1**: Set up AgentRouter account and validate connectivity
2. **Implement `llm_client.py`**: Create the unified client module
3. **Update `pipeline.py`**: Integrate LLM client into Stage 1 generation
4. **Implement Judge**: Update `evaluation/llm_as_judge/judge.py`
5. **Test End-to-End**: Run full pipeline with all models
6. **Deploy to Production**: Set up on `skz-stg` server

---

## References

- **ADR-005**: LLM Provider Architecture Decision
- **AgentRouter Docs**: https://agentrouter.org/docs
- **OpenAI Python SDK**: https://github.com/openai/openai-python
- **Three-Stage Pipeline**: `docs/design-docs/three-stage-generation-pipeline.md`

---

**Document Status**: Ready for Implementation  
**Last Updated**: 2025-11-02  
**Maintainer**: Maksim Ilin
