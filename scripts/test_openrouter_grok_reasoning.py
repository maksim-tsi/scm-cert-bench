#!/usr/bin/env python3
"""
Integration test: OpenRouter Grok reasoning toggle.
"""

import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv


async def main() -> int:
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))

    load_dotenv(dotenv_path=project_root / ".env")

    from generation.openrouter_client import OpenRouterClient

    client = OpenRouterClient(model="x-ai/grok-4.1-fast")

    prompt = (
        "If I have 3 apples and give away 1, but then buy a box containing "
        "twice what I have left, how many do I have? Think step-by-step."
    )

    print("=" * 70)
    print("RUN 1: reasoning.enabled = true")
    print("=" * 70)
    enabled = await client.generate_with_reasoning(
        prompt,
        reasoning={"enabled": True},
    )
    enabled_reasoning = (enabled.get("reasoning") or "").strip()
    enabled_content = (enabled.get("content") or "").strip()
    print("\n[REASONING TRACE]")
    print(enabled_reasoning)
    print("\n[FINAL ANSWER]")
    print(enabled_content)
    assert enabled_reasoning, "Expected non-empty reasoning when enabled."
    assert "6" in enabled_content, f"Expected answer to contain '6', got: {enabled_content!r}"

    print("\n" + "=" * 70)
    print("RUN 2: reasoning.enabled = false")
    print("=" * 70)
    disabled = await client.generate_with_reasoning(
        prompt,
        reasoning={"enabled": False},
    )
    disabled_reasoning = (disabled.get("reasoning") or "").strip()
    disabled_content = (disabled.get("content") or "").strip()
    print("\n[REASONING TRACE]")
    print(disabled_reasoning)
    print("\n[FINAL ANSWER]")
    print(disabled_content)
    assert "6" in disabled_content, f"Expected answer to contain '6', got: {disabled_content!r}"

    if "<think>" in disabled_content.lower():
        assert False, "Disabled reasoning returned <think> tags in content; expected none."
    assert disabled_reasoning == "", f"Expected empty reasoning when disabled, got: {disabled_reasoning!r}"

    print("\n✓ Success: reasoning toggle behavior validated.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(asyncio.run(main()))
    except KeyboardInterrupt:
        raise SystemExit(130)
