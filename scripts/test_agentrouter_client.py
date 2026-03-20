#!/usr/bin/env python3
"""
Integration test for AgentRouter client + reasoning trace extraction.

Runs a single prompt against AgentRouter DeepSeek R1 and asserts that:
- The request succeeds
- A reasoning trace is present
- The final answer contains the expected result
"""

import asyncio
import sys
import os
from pathlib import Path

from dotenv import load_dotenv


async def main() -> int:
    # Add project root to path
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))

    load_dotenv()

    os.environ.setdefault("AGENTROUTER_HTTP_REFERER", "http://localhost")
    os.environ.setdefault("AGENTROUTER_X_TITLE", "scm-cert-bench")

    from generation.llm_client import AgentRouterClient

    client = AgentRouterClient()

    prompt = (
        "If I have 3 apples and give away 1, but then buy a box containing "
        "twice what I have left, how many do I have? Think step-by-step."
    )

    print("Calling AgentRouter...")
    result = await client.generate_with_reasoning(prompt, temperature=None)
    print("✓ API call succeeded")

    reasoning = (result.get("reasoning") or "").strip()
    content = (result.get("content") or "").strip()

    print("\n[REASONING TRACE]")
    print(reasoning)
    print("\n[FINAL ANSWER]")
    print(content)

    assert reasoning, "Expected non-empty reasoning trace, got empty string."
    assert "6" in content, f"Expected final answer to contain '6', got: {content!r}"

    print("\n✓ Success: reasoning captured and final answer validated.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(asyncio.run(main()))
    except KeyboardInterrupt:
        raise SystemExit(130)
