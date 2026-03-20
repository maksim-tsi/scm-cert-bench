import json
import os
import re
from pathlib import Path
from typing import Any, Dict, Optional

import httpx
from dotenv import load_dotenv


class AgentRouterClient:
    """
    Async client for AgentRouter's OpenAI-compatible API using raw httpx.

    This avoids the OpenAI Python SDK, which may add additional default headers.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://agentrouter.org/v1",
        model: Optional[str] = None,
    ):
        repo_root = Path(__file__).resolve().parents[1]
        load_dotenv(dotenv_path=repo_root / ".env")

        self.api_key = api_key or os.getenv("AGENTROUTER_API_KEY")
        if not self.api_key:
            raise ValueError(
                "AgentRouter API key not found. Set AGENTROUTER_API_KEY in .env "
                "or pass api_key parameter."
            )

        self.base_url = base_url.rstrip("/")
        self.model = model or os.getenv("AGENTROUTER_MODEL") or "deepseek-r1-0528"

        self.use_http2 = os.getenv("AGENTROUTER_HTTP2", "1") == "1"

        self.headers: Dict[str, str] = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 VSCode/RooCode",
            "X-Client-Name": "RooCode",
            "X-Extension-Name": "RooCode",
            "HTTP-Referer": "vscode://roocode",
            "X-Title": "RooCode",
        }

        custom_headers_json = os.getenv("AGENTROUTER_DEFAULT_HEADERS_JSON")
        if custom_headers_json:
            try:
                custom_headers = json.loads(custom_headers_json)
            except json.JSONDecodeError as e:
                raise ValueError("AGENTROUTER_DEFAULT_HEADERS_JSON contains invalid JSON.") from e

            if not isinstance(custom_headers, dict):
                raise ValueError("AGENTROUTER_DEFAULT_HEADERS_JSON must be a JSON object.")

            for key, value in custom_headers.items():
                self.headers[str(key)] = str(value)

    async def generate_with_reasoning(
        self, prompt: str, *, temperature: float | None = None, max_tokens: int | None = None
    ) -> Dict[str, str]:
        endpoint = f"{self.base_url}/chat/completions"

        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
        }

        if temperature is not None:
            payload["temperature"] = temperature
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens

        async with httpx.AsyncClient(http2=self.use_http2) as client:
            response = await client.post(
                endpoint,
                headers=self.headers,
                json=payload,
                timeout=120.0,
            )

        if response.status_code != 200:
            raise Exception(f"AgentRouter API error {response.status_code}: {response.text}")

        data = response.json()

        if not data.get("choices"):
            return {"content": "", "reasoning": ""}

        message = (data["choices"][0] or {}).get("message", {}) or {}
        content = str(message.get("content", "") or "")
        reasoning = str(message.get("reasoning_content", "") or "")

        if not reasoning:
            match = re.search(r"<think>(.*?)</think>", content, flags=re.DOTALL | re.IGNORECASE)
            if match:
                reasoning = (match.group(1) or "").strip()
                content = re.sub(
                    r"<think>.*?</think>", "", content, flags=re.DOTALL | re.IGNORECASE
                ).strip()

        return {"content": content.strip(), "reasoning": reasoning.strip()}
