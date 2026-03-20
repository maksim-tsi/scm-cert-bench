import os
import re
from pathlib import Path
from typing import Any, Dict, Optional

from dotenv import load_dotenv
from openai import AsyncOpenAI


class OpenRouterClient:
    """
    Async client for OpenRouter using the official OpenAI SDK.

    Extracts both final answer content and a reasoning trace when available.
    """

    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        repo_root = Path(__file__).resolve().parents[1]
        load_dotenv(dotenv_path=repo_root / ".env")

        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError("OpenRouter API key not found. Set OPENROUTER_API_KEY in .env.")

        self.model = model or os.getenv("OPENROUTER_MODEL") or "deepseek/deepseek-r1"

        site_url = os.getenv("OPENROUTER_HTTP_REFERER", "https://github.com/your-org/scm-cert-bench")
        app_name = os.getenv("OPENROUTER_X_TITLE", "SCM-Cert-Bench")

        self.client = AsyncOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key,
            default_headers={
                "HTTP-Referer": site_url,
                "X-Title": app_name,
            },
        )

    async def generate_with_reasoning(
        self, prompt: str, *, temperature: Optional[float] = None, max_tokens: Optional[int] = None
    ) -> Dict[str, str]:
        kwargs: Dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
        }
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_tokens is not None:
            kwargs["max_tokens"] = max_tokens

        response = await self.client.chat.completions.create(**kwargs)
        if not response.choices:
            return {"content": "", "reasoning": ""}

        message = response.choices[0].message

        content = getattr(message, "content", "") or ""
        if not isinstance(content, str):
            content = str(content)

        reasoning = getattr(message, "reasoning_content", "") or getattr(message, "reasoning", "") or ""
        if not reasoning and hasattr(message, "model_dump"):
            dumped = message.model_dump()
            reasoning = dumped.get("reasoning_content") or dumped.get("reasoning") or ""

        if not reasoning:
            match = re.search(r"<think>(.*?)</think>", content, flags=re.DOTALL | re.IGNORECASE)
            if match:
                reasoning = (match.group(1) or "").strip()
                content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL | re.IGNORECASE).strip()

        return {"content": content.strip(), "reasoning": str(reasoning).strip()}
