import os
import json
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
        self,
        prompt: str,
        *,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        model: Optional[str] = None,
        reasoning: Optional[Dict[str, Any]] = None,
        exclude_reasoning: Optional[bool] = None,
    ) -> Dict[str, str]:
        kwargs: Dict[str, Any] = {
            "model": model or self.model,
            "messages": [{"role": "user", "content": prompt}],
        }
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_tokens is not None:
            kwargs["max_tokens"] = max_tokens

        reasoning_obj: Optional[Dict[str, Any]] = None
        if reasoning is not None:
            reasoning_obj = dict(reasoning)
        if exclude_reasoning is not None:
            reasoning_obj = dict(reasoning_obj or {})
            reasoning_obj["exclude"] = bool(exclude_reasoning)
        if reasoning_obj is not None:
            kwargs["extra_body"] = {"reasoning": reasoning_obj}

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

        reasoning_details = getattr(message, "reasoning_details", None)
        if reasoning_details is None and hasattr(message, "model_dump"):
            dumped = message.model_dump()
            reasoning_details = dumped.get("reasoning_details")

        if not reasoning and reasoning_details:
            if isinstance(reasoning_details, list):
                parts: list[str] = []
                for item in reasoning_details:
                    if isinstance(item, dict):
                        value = item.get("content") or item.get("text")
                        if isinstance(value, str) and value.strip():
                            parts.append(value.strip())
                reasoning = "\n".join(parts).strip() if parts else json.dumps(reasoning_details)
            else:
                reasoning = json.dumps(reasoning_details)

        if not reasoning:
            match = re.search(r"<think>(.*?)</think>", content, flags=re.DOTALL | re.IGNORECASE)
            if match:
                reasoning = (match.group(1) or "").strip()
                content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL | re.IGNORECASE).strip()

        return {"content": content.strip(), "reasoning": str(reasoning).strip()}
