# Evaluation Suite

This directory contains the evaluation harness and LLM-as-judge implementation for testing agents against SCM-Cert-Bench.

## Contents

- `harness.py` - Main evaluation harness
- `llm_as_judge/` - LLM-as-judge evaluation module

## Agent Interface

To evaluate your agent, implement the following interface:

```python
class YourAgent:
    def answer_question(self, question: dict) -> str:
        """
        Answer a benchmark question.
        
        Args:
            question: Dict with 'question_text', 'grounding_facts', etc.
            
        Returns:
            str: The agent's answer
        """
        pass
    
    def get_trace(self) -> list:
        """
        Return the agent's tool usage trace.
        
        Returns:
            list: List of tool calls made during question answering
        """
        pass
```

## Usage

```bash
# Activate virtual environment
source ../venv/bin/activate

# Run evaluation
python harness.py \
    --agent your_agent_name \
    --benchmark ../data/benchmark/SCM-Cert-Bench_v1.0-Hybrid.jsonl \
    --output ../results/
```

## Evaluation Metrics

- **Correctness**: Accuracy of the final answer
- **Reasoning Quality**: Soundness of reasoning process
- **Tool Usage**: Appropriate use of external tools
- **Robustness**: Performance on adversarial variants

## LLM-as-Judge

The LLM-as-judge module provides automated evaluation using a prompted LLM to assess agent responses. The judge is calibrated using human-labeled examples in `llm_as_judge/calibration_data.jsonl`.
