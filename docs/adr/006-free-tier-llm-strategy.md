# **ADR-006: Free-Tier LLM Provider Strategy for SCM-Cert-Bench**

*   **Status:** Proposed
*   **Date:** 2025-11-02
*   **Decision Makers:** Maksim (Lead Developer)
*   **Consulted:** N/A
*   **Informed:** Development Team

---

## **Context and Problem Statement**

Following the deprecation of AgentRouter (ADR-005), we need a cost-effective LLM integration strategy for SCM-Cert-Bench that leverages free-tier offerings from multiple providers. Our benchmark generation pipeline requires:

1. **Knowledge Extraction** (Stage 1): Processing textbook content to extract concepts
2. **MCQ Generation** (Stages 1-2): Generating basic multiple-choice questions
3. **Complex Question Generation** (Stage 3): Creating distractor and contradiction variants
4. **LLM-as-Judge** (Evaluation): Assessing question quality and validity

**Constraints:**
- Academic research project with limited budget
- Need for reproducibility and reliability
- Multiple LLM calls per benchmark item (potentially 1000+ questions)
- Varying token requirements per task (100-2000 tokens per request)

---

## **Decision Drivers**

*   **Cost Efficiency**: Maximize free-tier usage to minimize expenses
*   **Rate Limit Management**: Stay within provider rate limits without blocking
*   **Reliability**: Implement automatic fallbacks for resilience
*   **Flexibility**: Easy to add/remove providers as availability changes
*   **Reproducibility**: Maintain deterministic behavior (temperature=0)

---

## **Considered Options**

### **Option 1: Single Provider (Google Gemini 2.5 Flash)**
Use only Google Gemini's generous free tier.

### **Option 2: Multi-Provider with Priority-Based Selection**
Implement a smart router that selects providers based on rate limits and task requirements.

### **Option 3: Multi-Provider with Round-Robin Distribution**
Distribute requests evenly across all providers.

---

## **Decision Outcome**

**Chosen option: Option 2 - Multi-Provider with Priority-Based Selection**

We will implement a **multi-provider architecture** with intelligent rate limit management and automatic fallbacks. This approach:
- Maximizes free-tier capacity across providers
- Provides resilience against single-provider failures
- Allows task-specific provider optimization
- Enables graceful degradation under rate limits

---

## **Free-Tier Provider Analysis**

### **Provider 1: Google Gemini 2.5 Flash**

**Rate Limits (Free Tier):**
- **RPM (Requests Per Minute):** 1,000
- **RPD (Requests Per Day):** 10,000
- **TPM (Tokens Per Minute):** 1,000,000
- **Context Window:** 1,000,000 tokens

**Cost:** FREE via Google AI Studio API

**Authentication:**
```bash
export GOOGLE_API_KEY='your-api-key'
# Get key from: https://ai.google.dev/
```

**SDK Installation:**
```bash
pip install google-genai
```

**Strengths:**
- Highest rate limits among all free tiers
- Massive context window (1M tokens)
- Excellent for knowledge extraction from long documents
- Fast inference (Flash model optimized for speed)
- Reliable and well-documented

**Weaknesses:**
- Single-provider dependency risk
- May have regional availability limits

**Best For:**
- Knowledge extraction (Stage 1) - can process entire textbooks in single requests
- Complex generation (Stage 3) - high TPM allows parallel processing
- Primary provider for all tasks due to generous limits

---

### **Provider 2: Mistral AI (Free Tier)**

**Rate Limits (Free Tier):**
- **RPS (Requests Per Second):** 1
- **TPM (Tokens Per Minute):** 500,000
- **RPD:** ~86,400 requests/day (1 RPS × 86400 seconds)
- **Context Window:** Varies by model (32k-128k)

**Cost:** FREE for prototyping and evaluation

**Authentication:**
```bash
export MISTRAL_API_KEY='your-api-key'
# Get key from: https://console.mistral.ai/
```

**SDK Installation:**
```bash
pip install mistralai
```

**Strengths:**
- High TPM allows for moderate-sized requests
- Good for structured output generation
- Strong reasoning capabilities
- Reliable API with OpenAI-compatible interface

**Weaknesses:**
- Low RPS (1 req/sec) limits throughput
- Requires careful request pacing
- Free tier is for evaluation/prototyping only

**Best For:**
- MCQ generation (Stage 1-2) - sequential processing acceptable
- Secondary fallback for knowledge extraction
- Tasks where 1 req/sec is sufficient

---

### **Provider 3: Groq (with Moonshot Kimi K2)**

**Rate Limits (Free Tier):**
- **RPM:** 60
- **RPD:** 1,000
- **TPM:** 10,000
- **TPD (Tokens Per Day):** 300,000
- **Context Window:** 128,000 tokens (Kimi K2)

**Cost:** FREE

**Authentication:**
```bash
export GROQ_API_KEY='your-api-key'
# Get key from: https://console.groq.com/
```

**SDK Installation:**
```bash
pip install groq
```

**Strengths:**
- **ULTRA-FAST inference** (~250 tokens/sec with custom LPU hardware)
- Good for real-time/interactive scenarios
- Decent RPM (60) for moderate workloads
- OpenAI-compatible API

**Weaknesses:**
- **Very limited daily token budget** (300k TPD)
- Low RPD (1,000) can exhaust quickly
- Smallest TPM among all providers (10k)
- Better for small, fast requests

**Best For:**
- LLM-as-Judge (Evaluation) - fast, short responses
- Development/testing with instant feedback
- Fallback for small, urgent requests
- **NOT suitable for bulk generation due to low TPD**

---

## **Optimal Provider Strategy**

### **Task-to-Provider Mapping**

| **Task** | **Primary Provider** | **Fallback 1** | **Fallback 2** | **Rationale** |
|----------|---------------------|----------------|----------------|---------------|
| **Knowledge Extraction (Stage 1)** | Gemini 2.5 Flash | Mistral | N/A | Gemini's 1M context window allows processing entire textbooks; Mistral backup for 500k TPM |
| **MCQ Generation (Stage 1-2)** | Gemini 2.5 Flash | Mistral | Groq | Gemini handles high volume; Mistral for sequential processing; Groq for urgent small batches |
| **Complex Generation (Stage 3)** | Gemini 2.5 Flash | Mistral | N/A | Gemini's high TPM allows parallel generation; Mistral as backup |
| **LLM-as-Judge (Evaluation)** | Groq (Kimi K2) | Gemini 2.5 Flash | Mistral | Groq's ultra-fast inference ideal for evaluation; Gemini/Mistral for overflow |
| **Development/Testing** | Groq | Gemini 2.5 Flash | Mistral | Groq's speed provides instant feedback; Gemini for larger tests |

---

## **Rate Limit Management Strategy**

### **1. Token Budget Tracking**

Track per-provider token usage and remaining daily budgets:

```python
DAILY_LIMITS = {
    'gemini': {
        'rpm': 1000,
        'rpd': 10000,
        'tpm': 1000000,
        'tpd': None,  # No daily token limit
    },
    'mistral': {
        'rps': 1,
        'rpm': 60,  # Calculated
        'tpm': 500000,
        'tpd': None,  # No explicit daily limit
    },
    'groq': {
        'rpm': 60,
        'rpd': 1000,
        'tpm': 10000,
        'tpd': 300000,  # CRITICAL LIMIT
    }
}
```

### **2. Request Pacing**

Implement per-provider request queues with automatic throttling:

- **Gemini**: Batch up to 1000 requests/min (no throttling needed for typical workloads)
- **Mistral**: Enforce 1 second delay between requests (1 RPS limit)
- **Groq**: Limit to 60 requests/min AND track daily token budget (300k TPD)

### **3. Exponential Backoff for Rate Limits**

When rate limit (429) errors occur:
1. **Initial backoff:** 2 seconds
2. **Max backoff:** 60 seconds
3. **Jitter:** ±20% randomization to avoid thundering herd
4. **Fallback trigger:** After 3 retries, switch to next provider in priority list

### **4. Daily Budget Monitoring**

For Groq (300k TPD limit):
- Track cumulative token usage throughout the day
- **Reserve 50k tokens** for LLM-as-Judge tasks (critical evaluation path)
- **Throttle generation tasks** when approaching 250k tokens
- **Reset at midnight UTC** (Groq's daily limit reset time)

---

## **Implementation Architecture**

### **Multi-Provider LLM Client**

```python
# generation/llm_client.py

from enum import Enum
from typing import Optional, List
import time

class LLMProvider(Enum):
    GEMINI = "gemini"
    MISTRAL = "mistral"
    GROQ = "groq"

class LLMTask(Enum):
    KNOWLEDGE_EXTRACTION = "knowledge_extraction"
    MCQ_GENERATION = "mcq_generation"
    COMPLEX_GENERATION = "complex_generation"
    JUDGE = "judge"
    DEVELOPMENT = "development"

TASK_PROVIDER_PRIORITY = {
    LLMTask.KNOWLEDGE_EXTRACTION: [LLMProvider.GEMINI, LLMProvider.MISTRAL],
    LLMTask.MCQ_GENERATION: [LLMProvider.GEMINI, LLMProvider.MISTRAL, LLMProvider.GROQ],
    LLMTask.COMPLEX_GENERATION: [LLMProvider.GEMINI, LLMProvider.MISTRAL],
    LLMTask.JUDGE: [LLMProvider.GROQ, LLMProvider.GEMINI, LLMProvider.MISTRAL],
    LLMTask.DEVELOPMENT: [LLMProvider.GROQ, LLMProvider.GEMINI, LLMProvider.MISTRAL],
}

class MultiProviderLLMClient:
    def __init__(self):
        self.providers = self._initialize_providers()
        self.rate_limiters = self._initialize_rate_limiters()
        self.token_trackers = self._initialize_token_trackers()

    def generate(
        self,
        prompt: str,
        task: LLMTask,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> str:
        """Generate text using the optimal provider for the task."""
        provider_priority = TASK_PROVIDER_PRIORITY[task]

        for provider in provider_priority:
            try:
                # Check rate limits and token budgets
                if not self._can_make_request(provider, max_tokens):
                    continue

                # Apply provider-specific throttling
                self._wait_for_rate_limit(provider)

                # Make request
                response = self._call_provider(
                    provider, prompt, temperature, max_tokens
                )

                # Track token usage
                self._track_tokens(provider, response.usage)

                return response.text

            except RateLimitError:
                # Exponential backoff and try next provider
                self._handle_rate_limit(provider)
                continue

            except Exception as e:
                # Log error and try next provider
                self._log_error(provider, e)
                continue

        raise Exception("All providers exhausted or rate limited")
```

### **Provider-Specific Wrappers**

```python
# generation/providers/gemini_provider.py
from google import genai

class GeminiProvider:
    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def generate(self, prompt: str, temperature: float, max_tokens: int):
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=genai.types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
            )
        )
        return response

# generation/providers/mistral_provider.py
from mistralai import Mistral

class MistralProvider:
    def __init__(self, api_key: str):
        self.client = Mistral(api_key=api_key)
        self.model = "mistral-small-latest"

    def generate(self, prompt: str, temperature: float, max_tokens: int):
        response = self.client.chat.complete(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content

# generation/providers/groq_provider.py
from groq import Groq

class GroqProvider:
    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)
        self.model = "moonshotai/Kimi-K2-Instruct-0905"

    def generate(self, prompt: str, temperature: float, max_tokens: int):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content
```

---

## **Daily Capacity Estimation**

### **Scenario: Generate 1000 MCQ Questions**

Assuming each question requires:
- Prompt: ~500 tokens
- Response: ~300 tokens
- Total per question: ~800 tokens

**Provider Capacity:**

| **Provider** | **Daily Token Limit** | **Max Questions/Day** | **Time to Complete 1000 Questions** |
|--------------|-----------------------|-----------------------|-------------------------------------|
| **Gemini** | Unlimited (10k RPD limit) | **10,000** (RPD constraint) | ~1.7 hours (1000 RPM) |
| **Mistral** | Unlimited (TPM constraint) | **5,625** (TPM/800 × 60 min/hr × 24 hr) | ~27.8 hours (1 RPS) |
| **Groq** | 300,000 TPD | **375** | ~16.7 minutes (60 RPM) **BUT LIMITED TO 375/day** |

**Optimal Strategy:**
- **Use Gemini as primary**: Can handle entire 1000-question batch in ~1.7 hours
- **Use Mistral as backup**: Covers overflow if Gemini is rate-limited
- **Reserve Groq for evaluation**: Don't waste 300k TPD limit on generation

---

## **Cost Projections**

### **Worst-Case Scenario: Exceed Free Tiers**

If free tiers are exhausted and we need to pay:

| **Provider** | **Paid Tier Pricing** | **Cost for 1000 Questions (800k tokens)** |
|--------------|-----------------------|-------------------------------------------|
| **Google Gemini** | Free (or Vertex AI: $0.00 - $0.10/1M tokens) | **$0.00 - $0.08** |
| **Mistral** | Tier 1: $0.14 - $0.70/1M tokens | **$0.11 - $0.56** |
| **Groq** | $0.10 - $0.25/1M tokens | **$0.08 - $0.20** |

**Conclusion:** Even if we exceed free tiers, costs remain negligible (<$1 for 1000 questions).

---

## **Migration Path**

### **Phase 1: Implement Multi-Provider Client (Week 1)**
- [ ] Create `generation/llm_client.py` with provider abstraction
- [ ] Implement Gemini, Mistral, and Groq provider wrappers
- [ ] Add rate limit tracking and exponential backoff
- [ ] Create provider selection logic based on task type

### **Phase 2: Integration and Testing (Week 1-2)**
- [ ] Update `generation/pipeline.py` to use new multi-provider client
- [ ] Update `evaluation/llm_as_judge/judge.py` to use Groq as primary
- [ ] Add unit tests for rate limit handling
- [ ] Test with small batch (50 questions) to validate fallback logic

### **Phase 3: Full Deployment (Week 2)**
- [ ] Run full benchmark generation (1000+ questions)
- [ ] Monitor rate limits and token usage
- [ ] Document actual daily capacity in production
- [ ] Optimize provider priority based on real-world performance

---

## **Consequences**

### **Positive:**
- ✅ **Zero cost** for typical benchmark generation workloads
- ✅ **High reliability** with automatic fallbacks
- ✅ **Optimal performance** by matching tasks to provider strengths
- ✅ **Scalable** to larger benchmarks without significant cost increase
- ✅ **Flexible** - easy to add/remove providers as availability changes

### **Negative:**
- ⚠️ **Increased complexity** in client implementation and rate limit management
- ⚠️ **Multiple API keys** to manage and secure
- ⚠️ **Variable response quality** across providers (requires testing)
- ⚠️ **Groq's low daily limit** (300k TPD) requires careful budget tracking

### **Risks:**
- **Provider availability changes**: Free tiers may be reduced or removed (mitigation: multi-provider fallback)
- **Rate limit unpredictability**: Actual limits may vary (mitigation: exponential backoff + fallback)
- **Regional restrictions**: Some providers may not be available in all regions (mitigation: document and test from target region)

---

## **Related Decisions**

- **ADR-005**: AgentRouter deprecation (predecessor)
- **ADR-001**: Persistent Knowledge Layer (defines Stage 1 knowledge extraction requirements)
- **ADR-003**: Textbook MCQ Generation (defines MCQ generation requirements)

---

## **References**

- **Google Gemini Docs**: https://ai.google.dev/gemini-api/docs
- **Google Gemini Pricing**: https://ai.google.dev/gemini-api/docs/pricing
- **Mistral AI Docs**: https://docs.mistral.ai/
- **Mistral Rate Limits**: https://help.mistral.ai/en/articles/424390-how-do-api-rate-limits-work-and-how-do-i-increase-them
- **Groq Console**: https://console.groq.com/docs/rate-limits
- **Groq Kimi K2 Model**: https://groq.com/blog/introducing-kimi-k2-0905-on-groqcloud

---

## **Decision Log**

| **Date** | **Decision** | **Rationale** |
|----------|-------------|---------------|
| 2025-11-02 | Adopt multi-provider strategy (Gemini, Mistral, Groq) | Maximize free-tier capacity, ensure reliability, optimize task-provider matching |
| 2025-11-02 | Use Gemini as primary for generation tasks | Highest rate limits (1000 RPM, 1M TPM), unlimited daily tokens |
| 2025-11-02 | Use Groq primarily for LLM-as-Judge | Ultra-fast inference (250 tok/sec), suitable for short evaluations |
| 2025-11-02 | Reserve Groq's 300k TPD for critical evaluation | Avoid wasting limited daily budget on generation |

---

**Status:** ✅ Proposed  
**Next Review Date:** After Phase 2 integration testing  
**Approval Required From:** Lead Developer (Maksim)
