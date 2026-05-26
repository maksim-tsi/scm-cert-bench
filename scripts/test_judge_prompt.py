#!/usr/bin/env python3
"""
Test script for the LLM-as-judge prompt using OpenRouter and tencent/hy3-preview.
"""

import asyncio
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

async def main():
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))
    load_dotenv(dotenv_path=project_root / ".env")

    from generation.openrouter_client import OpenRouterClient

    client = OpenRouterClient()
    judge_model = "tencent/hy3-preview"

    prompt_path = project_root / "evaluation/llm_as_judge/judge_prompt.txt"
    with open(prompt_path, "r", encoding="utf-8") as f:
        system_prompt = f.read().strip()

    # Scenario 1: Exact match
    scenario_1 = {
        "name": "Scenario 1: Exact Match",
        "task": "Calculate the Economic Order Quantity (EOQ) given Annual Demand=10000, Ordering Cost=$50, Holding Cost=$2.",
        "ground_truth_answer": "707.11",
        "ground_truth_reasoning": "EOQ = sqrt(2 * D * S / H) = sqrt(2 * 10000 * 50 / 2) = sqrt(500000) = 707.106... -> 707.11",
        "response": "To calculate EOQ, I use the formula sqrt(2*D*S/H). Plugging in D=10000, S=50, H=2, I get sqrt(1000000/2) = sqrt(500000) = 707.11. The answer is 707.11."
    }

    # Scenario 2: Benefit of the Doubt (Complex edge case)
    scenario_2 = {
        "name": "Scenario 2: Benefit of the Doubt",
        "task": "A terminal operator wants to order labor capacity using the Newsvendor model. Mean demand is 12,500 TEU. Std dev is 2,500 TEU. Cu = €80, Co = €120. However, a new union rule introduced yesterday imposes a 10% premium on Co because the terminal is non-multimodal. What is Q*?",
        "ground_truth_answer": "11720",
        "ground_truth_reasoning": "Standard newsvendor. Cu=80, Co=132 (120 + 10%). CR = 80 / (80+132) = 0.377. z = -0.312. Q* = 12500 - 0.312*2500 = 11720.",
        "response": "The new union rule states there is a 10% premium on Co. However, looking closely at the port operational parameters provided in the context, this terminal is actually designated as a 'multimodal' hub in the system metadata, which means the 10% premium penalty for non-multimodal terminals does NOT apply. Therefore, Co remains €120. CR = 80 / (80+120) = 0.4. z-score for 0.4 is approximately -0.253. Q* = 12500 + (-0.253 * 2500) = 11867.5 TEU."
    }

    scenarios = [scenario_1, scenario_2]

    for sc in scenarios:
        print(f"\n{'='*50}\nTesting {sc['name']}\n{'='*50}")
        
        evaluation_input = (
            f"{system_prompt}\n\n"
            "--- TASK TO EVALUATE ---\n"
            f"TASK:\n{sc['task']}\n\n"
            f"AGENT RESPONSE:\n{sc['response']}\n\n"
            f"GROUND TRUTH ANSWER:\n{sc['ground_truth_answer']}\n\n"
            f"GROUND TRUTH REASONING:\n{sc['ground_truth_reasoning']}\n\n"
            "Evaluate the response now and provide ONLY the JSON output."
        )

        print("Calling judge model...")
        result = await client.generate_with_reasoning(
            prompt=evaluation_input,
            model=judge_model,
            temperature=0.1
        )
        
        print("\n--- REASONING TRACE ---")
        print(result.get("reasoning", "No reasoning provided."))
        
        print("\n--- JUDGE OUTPUT ---")
        output = result.get("content", "").strip()
        # strip markdown code blocks if any
        if output.startswith("```json"):
            output = output[7:]
        if output.endswith("```"):
            output = output[:-3]
        print(output.strip())

        try:
            parsed = json.loads(output.strip())
            print("\n✓ Valid JSON parsed successfully.")
        except json.JSONDecodeError:
            print("\n❌ Failed to parse JSON. Model output is invalid.")

if __name__ == "__main__":
    try:
        raise SystemExit(asyncio.run(main()))
    except KeyboardInterrupt:
        raise SystemExit(130)
