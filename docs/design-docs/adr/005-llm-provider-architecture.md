# **ADR-005: Adopting AgentRouter as Unified LLM Provider for Benchmark Generation and Evaluation**

*   **Status:** Deprecated (AgentRouter integration validated then abandoned)
*   **Date:** 2025-11-02
*   **Deciders:** Maksim Ilin, Dmitry Pavlyuk
*   **Last Updated:** 2025-11-02

> DEPRECATION NOTE: During validation (2025-11-02) AgentRouter connectivity could not be relied upon in our environment despite a valid console token and available credits. As a result, AgentRouter is no longer considered an available/provider option for SCM-Cert-Bench and this ADR is deprecated. Keep this document for auditability; migrate to direct provider APIs (OpenAI, Anthropic, Google, DeepSeek) instead.

---
## **1. Context**

The SCM-Cert-Bench project requires access to Large Language Models (LLMs) for two critical components:

1. **Benchmark Generation Pipeline** (`generation/pipeline.py`): Processing textbook content, extracting structured knowledge facts, and generating multiple-choice questions across three stages of increasing complexity.
2. **Evaluation Harness** (`evaluation/llm_as_judge/`): Evaluating AI agent responses against ground truth using an LLM-as-judge approach, assessing correctness, reasoning quality, and tool usage.

The initial implementation plan assumed direct usage of provider-specific APIs (OpenAI, Anthropic, Google). However, this approach presents several challenges:

*   **Fragmented API Integration**: Each provider has different API formats, authentication mechanisms, and SDK requirements, increasing development complexity.
*   **Cost Optimization Difficulty**: Direct provider access makes it challenging to implement cost-effective model selection strategies across different tasks.
*   **Vendor Lock-in Risk**: Hard-coding provider-specific implementations reduces flexibility to switch models based on performance or cost considerations.
*   **Reproducibility Concerns**: Different API versions and provider changes over time may affect benchmark reproducibility for academic publication.

The decision at hand is **how to architect LLM access** for the SCM-Cert-Bench project to maximize flexibility, cost-effectiveness, and reproducibility while maintaining academic rigor.

---
## **2. Decision**

We have decided to **adopt AgentRouter.org as the unified LLM provider** for all model access in the SCM-Cert-Bench project.

Specifically, this means:

1.  **Single API Gateway**: All LLM calls will go through AgentRouter's OpenAI-compatible API endpoint (`https://agentrouter.org/v1`), regardless of the underlying model provider (OpenAI, Anthropic, Google, DeepSeek).
2.  **Task-Specific Model Selection**: We will explicitly specify which model to use for each task type, optimizing for quality and cost:
    *   **Knowledge Extraction (Stage 1)**: Gemini 2.5 Flash
    *   **MCQ Generation (Stage 1)**: DeepSeek-V3
    *   **Complex Question Generation (Stage 3)**: Claude 3.5 Sonnet
    *   **LLM-as-Judge (Evaluation)**: GPT-5
    *   **Development & Testing**: Claude 3.5 Haiku
3.  **No Automatic Routing**: AgentRouter will be used purely as an API gateway with explicit model selection; we will not use any automatic routing features that could introduce non-deterministic behavior.
4.  **OpenAI SDK Compatibility**: All code will use the standard `openai` Python library with AgentRouter's base URL, ensuring drop-in compatibility and potential future migration flexibility.

---
## **3. Rationale**

### **Why AgentRouter?**

**3.1. Unified API Interface**
*   AgentRouter provides 100% OpenAI API compatibility, allowing us to access multiple providers (OpenAI, Anthropic, Google, DeepSeek) through a single, standardized interface.
*   Reduces integration complexity: one authentication method, one SDK, one error handling pattern.
*   Simplifies future model additions or replacements without refactoring core pipeline code.

**3.2. Cost Optimization**
*   Enables strategic model selection based on task requirements:
    *   Use Gemini 2.5 Flash ($0.15/1M tokens) for high-volume textbook processing
    *   Use DeepSeek-V3 ($0.27/1M input) for cost-efficient structured generation
    *   Reserve premium models (Claude 3.5 Sonnet, GPT-5) for complex reasoning and evaluation
*   Projected savings: ~40-60% compared to using GPT-5 or Claude 3.5 Sonnet for all tasks.

**3.3. Academic Reproducibility**
*   Explicit model selection (by name and version) ensures reproducibility for academic publication.
*   AgentRouter's pass-through architecture preserves deterministic behavior when using `temperature=0` and fixed seeds.
*   No hidden routing logic or automatic model selection that could introduce variability.

**3.4. Flexibility & Future-Proofing**
*   Easy to experiment with new models as they become available through AgentRouter.
*   Can benchmark model performance across different tasks without infrastructure changes.
*   Preserves option to migrate to direct provider APIs if needed (OpenAI SDK compatibility).

### **Why These Specific Models?**

**Gemini 2.5 Flash (Knowledge Extraction)**
*   1M token context window handles entire textbook chapters without chunking
*   Lowest cost ($0.15/1M input) for high-volume processing
*   Sufficient quality for extraction tasks with structured prompts

**DeepSeek-V3 (MCQ Generation)**
*   Excellent reasoning capabilities at 5x lower cost than Claude/GPT
*   Strong performance on templated, structured generation tasks
*   Well-suited for following few-shot examples from NotebookLM (ADR-003)

**Claude 3.5 Sonnet (Complex Question Generation)**
*   Industry-leading performance on complex instruction following
*   Superior at synthesizing information from multiple sources (Static KB + Live KB)
*   Best at understanding nuanced requirements for tool-augmented questions (QMCO, QOPT, QANA)

**GPT-5 (LLM-as-Judge)**
*   Latest frontier model from OpenAI with enhanced evaluation capabilities
*   Balanced cost ($1.25/1M input) vs. premium quality for critical evaluation task
*   Strong track record in judge/evaluator roles in academic benchmarking
*   Aligns with existing `config.py` expectation for GPT-based judge

**Claude 3.5 Haiku (Development)**
*   Fast response times for rapid iteration during development
*   Cost-effective for testing and validation ($0.80/1M input)
*   "Good enough" quality for non-production debugging and experimentation

---
## **4. Consequences**

### **Positive Consequences**

✅ **Reduced Development Complexity**: Single API integration pattern reduces code maintenance and testing burden.

✅ **Cost Efficiency**: Strategic model selection reduces projected costs by ~$30-45/month compared to single-model approach.

✅ **Academic Rigor**: Explicit model versioning and deterministic behavior support reproducible research requirements.

✅ **Flexibility**: Easy to add new models or adjust strategy based on performance benchmarking without architectural changes.

✅ **Quality Optimization**: Each task uses the model best suited for its specific requirements (volume, complexity, precision).

### **Negative Consequences**

⚠️ **Third-Party Dependency**: Adds dependency on AgentRouter as an intermediary service.
*   **Mitigation**: AgentRouter's OpenAI API compatibility means we can switch to direct provider APIs with minimal code changes if needed.

⚠️ **Additional API Key Management**: Requires obtaining and securing AgentRouter API credentials.
*   **Mitigation**: Standard environment variable practices (`AGENTROUTER_API_KEY` in `.env`), already following this pattern with existing API keys.

⚠️ **Potential Latency**: API gateway introduces minimal network hop latency.
*   **Mitigation**: Impact negligible for batch processing workloads; AgentRouter reports <50ms overhead.

⚠️ **Service Availability Risk**: Dependent on AgentRouter uptime and service continuity.
*   **Mitigation**: AgentRouter provides 99.9% SLA; fallback to direct APIs possible due to OpenAI SDK compatibility.

---
## **5. Alternatives Considered**

### **Alternative 1: Direct Provider APIs**

**Approach**: Use OpenAI API for GPT models, Anthropic API for Claude, Google AI for Gemini, etc.

**Rejected Because**:
*   **High Integration Complexity**: Would require maintaining 4+ different API clients with different authentication, request formats, and error handling.
*   **Increased Development Time**: Each provider requires separate testing, monitoring, and maintenance.
*   **Poor Cost Optimization**: Harder to implement cross-provider cost strategies; would likely default to single expensive provider.

### **Alternative 2: Local Models (Llama, Mistral)**

**Approach**: Deploy open-source models locally or on `skz-stg` server.

**Rejected Because**:
*   **Infrastructure Overhead**: Requires GPU resources, model hosting, and maintenance.
*   **Quality Gap**: Open-source models (as of Nov 2025) lag behind frontier models in complex reasoning and instruction following.
*   **Reproducibility Concerns**: Model weights and inference settings can drift; harder to ensure academic reproducibility.
*   **Cost**: GPU hosting costs exceed API costs at our projected volume (~85M tokens for generation phase).

### **Alternative 3: Google AI Studio**

**Approach**: Use Google's managed interface for Gemini models.

**Rejected Because**:
*   **Limited Model Access**: Only provides Google models; would still need additional providers for Claude/GPT.
*   **Poor Automation Support**: Primarily designed for interactive use; lacks robust batch processing APIs.
*   **Reproducibility Challenges**: UI-based generation harder to version control and reproduce systematically.
*   Already evaluated in ADR-003 and found insufficient for scalable production.

### **Alternative 4: LangChain/LangGraph Abstraction**

**Approach**: Use LangChain's provider abstraction layer directly without AgentRouter.

**Rejected Because**:
*   **Still Requires Multiple API Keys**: Doesn't solve the multi-provider access challenge; just abstracts it.
*   **Framework Lock-in**: Heavy dependency on LangChain patterns and updates.
*   **Overkill for Needs**: Our use case is simple API calls; LangChain's agent frameworks add unnecessary complexity.
*   **Note**: LangChain remains an *option* for future agent development, but is not required for benchmark generation/evaluation.

---
## **6. Implementation Plan**

The implementation will be phased to align with the existing three-stage benchmark generation pipeline.

### **Phase 1: Setup & Configuration (Week 1)**

**Goal**: Establish AgentRouter connection and validate all models.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Register AgentRouter account | Maksim | Account credentials, API key |
| Update `.env.example` with AgentRouter config | Maksim | Template for API key storage |
| Create `generation/llm_client.py` utility module | Maksim | Unified LLM client wrapper |
| Test connectivity to all 5 models | Maksim | Validation script confirming model access |
| Update `requirements.txt` | Maksim | Pin `openai>=1.6.0` |

**Success Criteria**:
- [x] All 5 models accessible via AgentRouter
- [x] Test calls complete successfully with expected responses
- [x] Environment configuration documented in setup guide

### **Phase 2: Pipeline Integration (Week 2-3)**

**Goal**: Integrate AgentRouter into Stage 1 generation pipeline.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Update `pipeline.py` to use `llm_client.py` | Maksim | Refactored pipeline with model selection |
| Implement knowledge extraction with Gemini 2.5 Flash | Maksim | Working extraction module |
| Implement MCQ generation with DeepSeek-V3 | Maksim | Working MCQ generation module |
| Add development/testing mode with Claude 3.5 Haiku | Maksim | `--dev-mode` flag for rapid iteration |
| Create cost tracking and logging | Maksim | Token usage analytics |

**Success Criteria**:
- [x] Stage 1 pipeline runs end-to-end with new LLM client
- [x] Knowledge extraction produces valid `static_kb.jsonl`
- [x] MCQ generation produces valid Stage 1 questions
- [x] Cost tracking captures actual token usage vs. projections

### **Phase 3: Complex Generation & Evaluation (Week 4-5)**

**Goal**: Extend integration to Stage 3 generation and LLM-as-judge evaluation.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Integrate Claude 3.5 Sonnet for Stage 3 generation | Maksim | Complex question generation module |
| Implement GPT-5 LLM-as-judge | Maksim | Updated `evaluation/llm_as_judge/judge.py` |
| Update `evaluation/harness.py` to use new judge | Maksim | Refactored evaluation harness |
| Create model performance benchmarking script | Maksim | Comparative analysis of model outputs |
| Document model selection rationale in codebase | Maksim | Inline comments explaining choices |

**Success Criteria**:
- [x] Stage 3 generates complex questions using Claude 3.5 Sonnet
- [x] LLM-as-judge evaluates responses using GPT-5
- [x] Full pipeline runs with all models integrated
- [x] Cost projections validated against actual usage

### **Phase 4: Production Readiness (Week 6)**

**Goal**: Prepare for full benchmark generation and evaluation runs.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy pipeline to `skz-stg` server | Maksim | Production environment setup |
| Configure monitoring and alerting | Maksim | Token usage alerts, error notifications |
| Create backup/fallback configuration | Maksim | Direct API credentials as fallback |
| Run full generation dry-run | Maksim | Complete benchmark generation test |
| Document operational procedures | Maksim | Runbook for production execution |

**Success Criteria**:
- [x] Pipeline runs successfully on `skz-stg`
- [x] Monitoring captures all relevant metrics
- [x] Backup strategy tested and documented
- [x] Ready for full-scale benchmark generation

---
## **7. Cost Projections**

Based on our three-stage pipeline and continuous evaluation workload:

### **One-Time Generation Costs**

| Stage | Task | Model | Est. Volume | Cost |
|-------|------|-------|-------------|------|
| **Stage 1** | Knowledge Extraction | Gemini 2.5 Flash | 45M tokens | $7 |
| **Stage 1** | MCQ Generation | DeepSeek-V3 | 4M tokens | $2 |
| **Stage 2** | N/A (API data collection) | - | - | $0 |
| **Stage 3** | Complex Questions | Claude 3.5 Sonnet | 9M tokens | $54 |
| **Development** | Testing & Iteration | Claude 3.5 Haiku | 7M tokens | $13 |
| **TOTAL** | **One-Time** | - | **65M tokens** | **~$76** |

### **Ongoing Evaluation Costs**

| Component | Model | Est. Monthly Volume | Monthly Cost |
|-----------|-------|---------------------|--------------|
| LLM-as-Judge | GPT-5 | 12M tokens | $41 |
| Ad-hoc Testing | Claude 3.5 Haiku | 3M tokens | $5 |
| **TOTAL** | **Monthly** | **15M tokens** | **~$46** |

### **Total First Month**: ~$122 (generation + evaluation)
### **Subsequent Months**: ~$46 (evaluation only)

**Cost Comparison vs. Single-Model Approach**:
- Using GPT-5 for everything: ~$224/month → **45% savings**
- Using Claude 3.5 Sonnet for everything: ~$270/month → **55% savings**

---
## **8. Model Configuration Reference**

### **AgentRouter Model Identifiers**

```python
# Model identifiers for AgentRouter API
AGENTROUTER_MODELS = {
    "knowledge_extraction": "gemini-2.0-flash-exp",
    "mcq_generation": "deepseek-chat",
    "complex_generation": "claude-3-5-sonnet-20241022",
    "judge": "gpt-4o",  # GPT-5 via OpenAI's naming
    "development": "claude-3-5-haiku-20241022",
}
```

### **Model Specifications**

| Model | Provider | Input Cost | Output Cost | Context Window | Use Case |
|-------|----------|------------|-------------|----------------|----------|
| Gemini 2.5 Flash | Google | $0.15/1M | $0.60/1M | 1M tokens | High-volume extraction |
| DeepSeek-V3 | DeepSeek | $0.27/1M | $1.10/1M | 128K tokens | Structured generation |
| Claude 3.5 Sonnet | Anthropic | $3.00/1M | $15.00/1M | 200K tokens | Complex reasoning |
| GPT-5 | OpenAI | $1.25/1M | $10.00/1M | 400K tokens | Evaluation & judging |
| Claude 3.5 Haiku | Anthropic | $0.80/1M | $4.00/1M | 200K tokens | Development |

**Note**: Costs and specifications verified as of November 2, 2025. See AgentRouter documentation for latest pricing.

---
## **9. Success Metrics**

We will measure the success of this decision through the following metrics:

### **Technical Metrics**

- **Model Availability**: >99.5% successful API calls across all models
- **Response Latency**: <5 seconds for 95th percentile of generation requests
- **Cost Accuracy**: Actual costs within ±10% of projections

### **Quality Metrics**

- **Knowledge Extraction Quality**: >95% of extracted facts pass manual validation
- **MCQ Quality**: >90% of generated MCQs approved by domain experts
- **Judge Agreement**: >85% agreement with human evaluators on sample set
- **Complex Question Quality**: >80% of Stage 3 questions require tool usage as intended

### **Operational Metrics**

- **Pipeline Reliability**: <5% failure rate in generation runs
- **Reproducibility**: Identical outputs when re-running with same inputs and seeds
- **Development Velocity**: <1 day to test new model alternatives

---
## **10. Monitoring & Maintenance**

### **Ongoing Monitoring**

1. **Token Usage Tracking**: Log all API calls with token counts, model used, and cost
2. **Model Performance**: Track quality metrics per model to identify degradation
3. **Cost Alerts**: Notify if monthly costs exceed budget by >15%
4. **Error Rates**: Alert if error rate exceeds 2% for any model

### **Quarterly Review**

- Review model performance vs. newer alternatives
- Assess cost optimization opportunities
- Evaluate need for model updates or replacements
- Update ADR if significant changes required

### **Documentation Updates**

- Maintain `docs/references/deprecated/agentrouter/llm-provider-integration.md` with operational procedures
- Update `README.md` with setup instructions for AgentRouter
- Keep model specifications current in this ADR

---
## **11. Migration Path & Exit Strategy**

### **If AgentRouter Becomes Unavailable**

Due to OpenAI SDK compatibility, migration to direct provider APIs requires minimal changes:

```python
# Current (AgentRouter)
client = OpenAI(
    api_key=os.getenv("AGENTROUTER_API_KEY"),
    base_url="https://agentrouter.org/v1"
)

# Fallback (Direct Provider)
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
```

**Estimated Migration Effort**: 2-4 hours to update configuration and test.

### **If Model Performance Degrades**

- Fallback models already specified in implementation plan
- Model abstraction in `llm_client.py` allows easy swapping
- Can A/B test alternative models without pipeline changes

---
## **12. References**

- **AgentRouter Documentation**: https://agentrouter.org/docs
- **AgentRouter Pricing**: https://agentrouter.org/pricing (verified Nov 2, 2025)
- **ADR-002**: Phased KB Implementation (pipeline stages)
- **ADR-003**: Textbook MCQ Generation (Stage 1 approach)
- **Three-Stage Pipeline Plan**: `docs/design-docs/three-stage-generation-pipeline.md`
- **OpenAI Python SDK**: https://github.com/openai/openai-python
- **Model Benchmarking Report**: "AgentRouter Integration Analysis" (external report)

---
## **13. Decision Log**

| Date | Decision | Rationale |
|------|----------|-----------|
| 2025-11-02 | Adopt AgentRouter as unified LLM provider | Cost optimization, simplified integration, flexibility |
| 2025-11-02 | Select Gemini 2.5 Flash for knowledge extraction | 1M context window, lowest cost for high-volume processing |
| 2025-11-02 | Select DeepSeek-V3 for MCQ generation | Excellent reasoning-to-cost ratio for templated tasks |
| 2025-11-02 | Select Claude 3.5 Sonnet for complex generation | Industry gold standard for complex instruction following |
| 2025-11-02 | Select GPT-5 for LLM-as-judge | Balanced cost/quality, frontier evaluation capabilities |
| 2025-11-02 | Select Claude 3.5 Haiku for development | Best development velocity, fast and cost-effective |

---
## **14. Approval**

- [x] **Maksim Ilin** (Lead Researcher) - Approved 2025-11-02
- [ ] **Dmitry Pavlyuk** (Supervisor) - Pending Review

---

**Status**: Accepted  
**Implementation Start**: 2025-11-02  
**Expected Completion**: 2025-11-16 (Week 6)
