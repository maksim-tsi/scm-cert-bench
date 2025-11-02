# AgentRouter Integration - Quick Reference

**Status**: Documented in ADR-005 (2025-11-02)  
**Implementation**: Ready to begin

---

## Summary

SCM-Cert-Bench will use **AgentRouter.org** as the unified LLM provider, accessing multiple models through a single OpenAI-compatible API.

---

## Model Selection (Approved)

| Task | Model | Provider | Cost/1M Input | Rationale |
|------|-------|----------|---------------|-----------|
| **Knowledge Extraction** | Gemini 2.5 Flash | Google | $0.15 | 1M context, massive content processing |
| **MCQ Generation** | DeepSeek-V3 | DeepSeek | $0.27 | Cost-efficient reasoning for templates |
| **Complex Questions** | Claude 3.5 Sonnet | Anthropic | $3.00 | Industry gold standard for complexity |
| **LLM-as-Judge** | GPT-5 | OpenAI | $1.25 | Latest frontier model, balanced cost |
| **Development** | Claude 3.5 Haiku | Anthropic | $0.80 | Fast iteration, cheap testing |

---

## Cost Projections

### One-Time Generation Phase
- **Stage 1 Knowledge Extraction**: ~$7 (Gemini 2.5 Flash)
- **Stage 1 MCQ Generation**: ~$2 (DeepSeek-V3)
- **Stage 3 Complex Questions**: ~$54 (Claude 3.5 Sonnet)
- **Development & Testing**: ~$13 (Claude 3.5 Haiku)
- **Total One-Time**: **~$76**

### Ongoing Evaluation (Monthly)
- **LLM-as-Judge**: ~$41 (GPT-5)
- **Ad-hoc Testing**: ~$5 (Claude 3.5 Haiku)
- **Total Monthly**: **~$46**

**First Month Total**: ~$122  
**Subsequent Months**: ~$46

**Savings**: 45-55% vs. using single premium model for all tasks

---

## Key Documentation

1. **ADR-005**: `docs/adr/005-llm-provider-architecture.md`
   - Complete architectural decision record
   - Rationale, alternatives considered, consequences
   - 14 sections covering all aspects

2. **Integration Guide**: `docs/plan/llm-provider-integration.md`
   - Technical implementation details
   - Code examples for all tasks
   - Testing checklist and troubleshooting

3. **Config Files Updated**:
   - `config.py`: Model configuration and settings
   - `.env.example`: Environment variable template
   - `requirements.txt`: Updated dependencies

---

## Implementation Phases

### Phase 1: Setup (Week 1)
- Register AgentRouter account
- Configure environment
- Test all 5 models
- Create `generation/llm_client.py`

### Phase 2: Pipeline Integration (Week 2-3)
- Integrate knowledge extraction (Gemini)
- Integrate MCQ generation (DeepSeek)
- Add cost tracking

### Phase 3: Complex Generation & Evaluation (Week 4-5)
- Integrate Stage 3 generation (Claude Sonnet)
- Implement LLM-as-judge (GPT-5)
- Update evaluation harness

### Phase 4: Production (Week 6)
- Deploy to `skz-stg`
- Configure monitoring
- Run full benchmark generation

---

## Quick Start

```bash
# 1. Install dependencies
pip install openai>=1.6.0 python-dotenv>=1.0.0

# 2. Set up environment
cp .env.example .env
# Edit .env and add AGENTROUTER_API_KEY

# 3. Test connection
python -c "
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    api_key=os.getenv('AGENTROUTER_API_KEY'),
    base_url='https://agentrouter.org/v1'
)

response = client.chat.completions.create(
    model='gpt-4o',
    messages=[{'role': 'user', 'content': 'Test'}]
)
print('✅ Connected to AgentRouter!')
"
```

---

## Next Actions

1. **Register for AgentRouter**: https://agentrouter.org
2. **Add API key** to `.env` file
3. **Create `generation/llm_client.py`** (see Integration Guide)
4. **Begin Phase 1 implementation**

---

## Questions?

- **Technical Details**: See `docs/plan/llm-provider-integration.md`
- **Architectural Rationale**: See `docs/adr/005-llm-provider-architecture.md`
- **Cost Breakdown**: See ADR-005 Section 7
- **Model Specs**: See ADR-005 Section 8

---

**Document Created**: 2025-11-02  
**Related ADR**: ADR-005  
**Status**: Ready for Implementation
