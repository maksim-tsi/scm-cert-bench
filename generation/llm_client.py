"""
Multi-Provider LLM Client for SCM-Cert-Bench

This module implements a unified interface for accessing multiple LLM providers
(Google Gemini, Mistral AI, Groq) with automatic rate limiting, token tracking,
and intelligent fallback mechanisms.

Architecture Decision: ADR-006 - Free-Tier Multi-Provider Strategy
"""

import os
import time
import logging
from enum import Enum
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from collections import defaultdict

from google import genai
from google.genai import types as gemini_types
try:
    from mistralai import Mistral
except ImportError:  # pragma: no cover
    from mistralai.client import Mistral
from groq import Groq

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LLMProvider(Enum):
    """Available LLM providers."""
    GEMINI = "gemini"
    MISTRAL = "mistral"
    GROQ = "groq"


class LLMTask(Enum):
    """Task types for optimal provider selection."""
    KNOWLEDGE_EXTRACTION = "knowledge_extraction"
    MCQ_GENERATION = "mcq_generation"
    COMPLEX_GENERATION = "complex_generation"
    JUDGE = "judge"
    DEVELOPMENT = "development"


@dataclass
class RateLimitConfig:
    """Rate limit configuration for a provider."""
    rpm: Optional[int] = None  # Requests per minute
    rpd: Optional[int] = None  # Requests per day
    rps: Optional[int] = None  # Requests per second
    tpm: Optional[int] = None  # Tokens per minute
    tpd: Optional[int] = None  # Tokens per day


@dataclass
class UsageStats:
    """Track usage statistics for a provider."""
    requests_this_minute: int = 0
    requests_today: int = 0
    tokens_this_minute: int = 0
    tokens_today: int = 0
    last_request_time: Optional[datetime] = None
    last_reset_time: datetime = field(default_factory=datetime.now)
    total_requests: int = 0
    total_tokens: int = 0


@dataclass
class LLMResponse:
    """Standardized response from any provider."""
    text: str
    provider: LLMProvider
    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    elapsed_time: float
    finish_reason: Optional[str] = None
    raw_response: Any = None


class RateLimiter:
    """
    Rate limiter with per-provider tracking.
    
    Enforces rate limits and handles automatic resets.
    """
    
    def __init__(self, config: RateLimitConfig):
        self.config = config
        self.stats = UsageStats()
        self._lock_until: Optional[datetime] = None
    
    def can_make_request(self, estimated_tokens: int = 0) -> bool:
        """Check if a request can be made without exceeding limits."""
        now = datetime.now()
        
        # Check if locked due to rate limit
        if self._lock_until and now < self._lock_until:
            return False
        
        # Reset counters if needed
        self._reset_counters_if_needed(now)
        
        # Check RPM (requests per minute)
        if self.config.rpm and self.stats.requests_this_minute >= self.config.rpm:
            return False
        
        # Check RPD (requests per day)
        if self.config.rpd and self.stats.requests_today >= self.config.rpd:
            return False
        
        # Check TPM (tokens per minute)
        if self.config.tpm and (self.stats.tokens_this_minute + estimated_tokens) > self.config.tpm:
            return False
        
        # Check TPD (tokens per day) - critical for Groq
        if self.config.tpd and (self.stats.tokens_today + estimated_tokens) > self.config.tpd:
            return False
        
        return True
    
    def wait_if_needed(self, estimated_tokens: int = 0) -> float:
        """
        Wait if necessary to respect rate limits.
        Returns the wait time in seconds.
        """
        now = datetime.now()
        
        # Check if locked
        if self._lock_until and now < self._lock_until:
            wait_time = (self._lock_until - now).total_seconds()
            logger.info(f"Rate limited, waiting {wait_time:.2f} seconds")
            time.sleep(wait_time)
            return wait_time
        
        # Reset counters if needed
        self._reset_counters_if_needed(now)
        
        # Check RPS (requests per second) - for Mistral
        if self.config.rps:
            if self.stats.last_request_time:
                time_since_last = (now - self.stats.last_request_time).total_seconds()
                min_interval = 1.0 / self.config.rps
                if time_since_last < min_interval:
                    wait_time = min_interval - time_since_last
                    logger.debug(f"RPS throttle: waiting {wait_time:.2f} seconds")
                    time.sleep(wait_time)
                    return wait_time
        
        return 0.0
    
    def record_request(self, tokens_used: int):
        """Record a completed request with token usage."""
        now = datetime.now()
        self._reset_counters_if_needed(now)
        
        self.stats.requests_this_minute += 1
        self.stats.requests_today += 1
        self.stats.tokens_this_minute += tokens_used
        self.stats.tokens_today += tokens_used
        self.stats.total_requests += 1
        self.stats.total_tokens += tokens_used
        self.stats.last_request_time = now
    
    def lock(self, duration_seconds: float):
        """Lock the rate limiter for a specific duration (after 429 error)."""
        self._lock_until = datetime.now() + timedelta(seconds=duration_seconds)
        logger.warning(f"Rate limiter locked for {duration_seconds} seconds")
    
    def _reset_counters_if_needed(self, now: datetime):
        """Reset minute/day counters if time windows have passed."""
        # Reset minute counters
        if (now - self.stats.last_reset_time).total_seconds() >= 60:
            self.stats.requests_this_minute = 0
            self.stats.tokens_this_minute = 0
        
        # Reset day counters (at midnight UTC)
        if now.date() > self.stats.last_reset_time.date():
            self.stats.requests_today = 0
            self.stats.tokens_today = 0
            logger.info(f"Daily counters reset")
        
        self.stats.last_reset_time = now
    
    def get_stats(self) -> Dict[str, Any]:
        """Get current usage statistics."""
        return {
            "requests_this_minute": self.stats.requests_this_minute,
            "requests_today": self.stats.requests_today,
            "tokens_this_minute": self.stats.tokens_this_minute,
            "tokens_today": self.stats.tokens_today,
            "total_requests": self.stats.total_requests,
            "total_tokens": self.stats.total_tokens,
        }


class BaseProviderClient:
    """Base class for provider-specific clients."""
    
    def __init__(self, api_key: str, rate_limit_config: RateLimitConfig):
        self.api_key = api_key
        self.rate_limiter = RateLimiter(rate_limit_config)
    
    def generate(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:
        """Generate text using the provider. Must be implemented by subclasses."""
        raise NotImplementedError


class GeminiClient(BaseProviderClient):
    """Google Gemini provider client."""
    
    def __init__(self, api_key: str):
        rate_limit_config = RateLimitConfig(
            rpm=1000,
            rpd=10000,
            tpm=1000000,
            tpd=None  # Unlimited
        )
        super().__init__(api_key, rate_limit_config)
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"
    
    def generate(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:
        """Generate text using Google Gemini."""
        # Estimate tokens (rough estimate: 1 token ≈ 4 chars)
        estimated_tokens = len(prompt) // 4 + max_tokens
        
        # Wait if needed for rate limits
        self.rate_limiter.wait_if_needed(estimated_tokens)
        
        start_time = time.time()
        
        # Build config
        config = gemini_types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
        )
        
        if system_instruction:
            config.system_instruction = system_instruction
        
        # Make request
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=config,
        )
        
        elapsed = time.time() - start_time
        
        # Extract token usage
        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0
        
        if hasattr(response, 'usage_metadata') and response.usage_metadata:
            usage = response.usage_metadata
            prompt_tokens = usage.prompt_token_count or 0
            completion_tokens = usage.candidates_token_count or 0
            total_tokens = usage.total_token_count or 0
        
        # Record usage
        self.rate_limiter.record_request(total_tokens or 0)
        
        # Get response text
        response_text = response.text if response.text else ""
        
        return LLMResponse(
            text=response_text,
            provider=LLMProvider.GEMINI,
            model=self.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            elapsed_time=elapsed,
            finish_reason=None,
            raw_response=response,
        )


class MistralClient(BaseProviderClient):
    """Mistral AI provider client."""
    
    def __init__(self, api_key: str):
        rate_limit_config = RateLimitConfig(
            rps=1,  # Critical: 1 request per second
            rpm=60,
            tpm=500000,
            tpd=None  # No explicit limit
        )
        super().__init__(api_key, rate_limit_config)
        self.client = Mistral(api_key=api_key)
        self.model = "mistral-small-latest"
    
    def generate(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:
        """Generate text using Mistral AI."""
        # Estimate tokens
        estimated_tokens = len(prompt) // 4 + max_tokens
        
        # Wait if needed (enforces 1 RPS)
        self.rate_limiter.wait_if_needed(estimated_tokens)
        
        start_time = time.time()
        
        # Build messages
        messages = []
        if system_instruction:
            messages.append({
                "role": "system",
                "content": system_instruction
            })
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        # Make request
        response = self.client.chat.complete(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        
        elapsed = time.time() - start_time
        
        # Extract token usage
        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0
        
        if hasattr(response, 'usage') and response.usage:
            usage = response.usage
            prompt_tokens = usage.prompt_tokens or 0
            completion_tokens = usage.completion_tokens or 0
            total_tokens = usage.total_tokens or 0
        
        # Record usage
        self.rate_limiter.record_request(total_tokens or 0)
        
        # Get response text
        response_text = str(response.choices[0].message.content or "")
        finish_reason = response.choices[0].finish_reason if hasattr(response.choices[0], 'finish_reason') else None
        
        return LLMResponse(
            text=response_text,
            provider=LLMProvider.MISTRAL,
            model=self.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            elapsed_time=elapsed,
            finish_reason=finish_reason,
            raw_response=response,
        )


class GroqClient(BaseProviderClient):
    """Groq provider client (ultra-fast inference)."""
    
    def __init__(self, api_key: str):
        rate_limit_config = RateLimitConfig(
            rpm=60,
            rpd=1000,
            tpm=10000,
            tpd=300000  # Critical daily limit
        )
        super().__init__(api_key, rate_limit_config)
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"
    
    def generate(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:
        """Generate text using Groq (ultra-fast)."""
        # Estimate tokens
        estimated_tokens = len(prompt) // 4 + max_tokens
        
        # Wait if needed
        self.rate_limiter.wait_if_needed(estimated_tokens)
        
        start_time = time.time()
        
        # Build messages
        messages = []
        if system_instruction:
            messages.append({
                "role": "system",
                "content": system_instruction
            })
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        # Make request
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        
        elapsed = time.time() - start_time
        
        # Extract token usage
        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0
        
        if hasattr(response, 'usage') and response.usage:
            usage = response.usage
            prompt_tokens = usage.prompt_tokens or 0
            completion_tokens = usage.completion_tokens or 0
            total_tokens = usage.total_tokens or 0
        
        # Record usage
        self.rate_limiter.record_request(total_tokens or 0)
        
        # Get response text
        response_text = str(response.choices[0].message.content or "")
        finish_reason = response.choices[0].finish_reason
        
        return LLMResponse(
            text=response_text,
            provider=LLMProvider.GROQ,
            model=self.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            elapsed_time=elapsed,
            finish_reason=finish_reason,
            raw_response=response,
        )


class MultiProviderLLMClient:
    """
    Unified LLM client with multi-provider support.
    
    Features:
    - Automatic provider selection based on task type
    - Intelligent fallback on rate limits or errors
    - Token usage tracking across all providers
    - Exponential backoff on errors
    - Comprehensive logging
    
    Usage:
        client = MultiProviderLLMClient()
        response = client.generate(
            prompt="Explain supply chain management",
            task=LLMTask.KNOWLEDGE_EXTRACTION,
            temperature=0.0
        )
        print(response.text)
    """
    
    # Task-to-provider priority mapping (ADR-006)
    TASK_PROVIDER_PRIORITY = {
        LLMTask.KNOWLEDGE_EXTRACTION: [LLMProvider.GEMINI, LLMProvider.MISTRAL],
        LLMTask.MCQ_GENERATION: [LLMProvider.GEMINI, LLMProvider.MISTRAL, LLMProvider.GROQ],
        LLMTask.COMPLEX_GENERATION: [LLMProvider.GEMINI, LLMProvider.MISTRAL],
        LLMTask.JUDGE: [LLMProvider.GROQ, LLMProvider.GEMINI, LLMProvider.MISTRAL],
        LLMTask.DEVELOPMENT: [LLMProvider.GROQ, LLMProvider.GEMINI, LLMProvider.MISTRAL],
    }
    
    def __init__(
        self,
        gemini_api_key: Optional[str] = None,
        mistral_api_key: Optional[str] = None,
        groq_api_key: Optional[str] = None,
    ):
        """
        Initialize multi-provider client.
        
        Args:
            gemini_api_key: Google Gemini API key (defaults to GOOGLE_API_KEY env var)
            mistral_api_key: Mistral API key (defaults to MISTRAL_API_KEY env var)
            groq_api_key: Groq API key (defaults to GROQ_API_KEY env var)
        """
        self.providers: Dict[LLMProvider, BaseProviderClient] = {}
        
        # Initialize providers based on available API keys
        gemini_key = gemini_api_key or os.getenv("GOOGLE_API_KEY")
        if gemini_key:
            try:
                self.providers[LLMProvider.GEMINI] = GeminiClient(gemini_key)
                logger.info("✓ Gemini provider initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize Gemini: {e}")
        
        mistral_key = mistral_api_key or os.getenv("MISTRAL_API_KEY")
        if mistral_key:
            try:
                self.providers[LLMProvider.MISTRAL] = MistralClient(mistral_key)
                logger.info("✓ Mistral provider initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize Mistral: {e}")
        
        groq_key = groq_api_key or os.getenv("GROQ_API_KEY")
        if groq_key:
            try:
                self.providers[LLMProvider.GROQ] = GroqClient(groq_key)
                logger.info("✓ Groq provider initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize Groq: {e}")
        
        if not self.providers:
            raise ValueError(
                "No LLM providers available. Set at least one API key: "
                "GOOGLE_API_KEY, MISTRAL_API_KEY, or GROQ_API_KEY"
            )
        
        logger.info(f"Multi-provider client ready with {len(self.providers)} provider(s)")
    
    def generate(
        self,
        prompt: str,
        task: LLMTask = LLMTask.DEVELOPMENT,
        system_instruction: Optional[str] = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
        max_retries: int = 3,
    ) -> LLMResponse:
        """
        Generate text using the optimal provider for the task.
        
        Args:
            prompt: The input prompt
            task: Task type (determines provider priority)
            system_instruction: Optional system instruction/context
            temperature: Sampling temperature (0.0 = deterministic)
            max_tokens: Maximum tokens to generate
            max_retries: Maximum retry attempts per provider
        
        Returns:
            LLMResponse with generated text and metadata
        
        Raises:
            Exception: If all providers fail or are unavailable
        """
        # Get provider priority for this task
        provider_priority = self.TASK_PROVIDER_PRIORITY.get(
            task,
            [LLMProvider.GEMINI, LLMProvider.MISTRAL, LLMProvider.GROQ]
        )
        
        # Filter to available providers
        available_providers = [p for p in provider_priority if p in self.providers]
        
        if not available_providers:
            raise ValueError(f"No providers available for task {task}")
        
        logger.info(f"Task: {task.value}, Providers: {[p.value for p in available_providers]}")
        
        # Try each provider in priority order
        last_error = None
        for provider_enum in available_providers:
            provider = self.providers[provider_enum]
            
            # Check if provider can handle the request
            estimated_tokens = len(prompt) // 4 + max_tokens
            if not provider.rate_limiter.can_make_request(estimated_tokens):
                logger.warning(
                    f"{provider_enum.value}: Rate limit would be exceeded, "
                    f"trying next provider"
                )
                continue
            
            # Retry with exponential backoff
            for attempt in range(max_retries):
                try:
                    logger.info(
                        f"Attempting {provider_enum.value} "
                        f"(attempt {attempt + 1}/{max_retries})"
                    )
                    
                    response = provider.generate(
                        prompt=prompt,
                        system_instruction=system_instruction,
                        temperature=temperature,
                        max_tokens=max_tokens,
                    )
                    
                    logger.info(
                        f"✓ Success with {provider_enum.value}: "
                        f"{response.total_tokens} tokens in {response.elapsed_time:.2f}s"
                    )
                    
                    return response
                
                except Exception as e:
                    error_str = str(e)
                    last_error = e
                    
                    # Check if it's a rate limit error (429)
                    if "429" in error_str or "rate" in error_str.lower():
                        backoff_time = 2 ** attempt  # Exponential: 1s, 2s, 4s
                        logger.warning(
                            f"{provider_enum.value}: Rate limit error, "
                            f"backing off {backoff_time}s"
                        )
                        provider.rate_limiter.lock(backoff_time)
                        time.sleep(backoff_time)
                        
                        if attempt == max_retries - 1:
                            logger.warning(
                                f"{provider_enum.value}: Max retries reached, "
                                f"trying next provider"
                            )
                            break
                    else:
                        # Non-rate-limit error, try next provider
                        logger.error(
                            f"{provider_enum.value}: Error: {type(e).__name__}: {error_str}"
                        )
                        break
        
        # All providers failed
        raise Exception(
            f"All providers failed for task {task}. "
            f"Last error: {type(last_error).__name__}: {str(last_error)}"
        )
    
    def get_usage_stats(self) -> Dict[str, Dict[str, Any]]:
        """Get usage statistics for all providers."""
        stats = {}
        for provider_enum, provider in self.providers.items():
            stats[provider_enum.value] = provider.rate_limiter.get_stats()
        return stats
    
    def get_available_providers(self) -> List[LLMProvider]:
        """Get list of available (initialized) providers."""
        return list(self.providers.keys())


class AgentRouterClient:
    """Async client for AgentRouter's OpenAI-compatible API."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://agentrouter.org/v1",
        model: Optional[str] = None,
    ):
        from dotenv import load_dotenv

        load_dotenv()

        self.api_key = api_key or os.getenv("AGENTROUTER_API_KEY")
        if not self.api_key:
            raise ValueError(
                "AgentRouter API key not found. Set AGENTROUTER_API_KEY in .env "
                "or pass api_key parameter."
            )

        self.base_url = base_url
        self.model = model or os.getenv("AGENTROUTER_MODEL") or "deepseek-r1-0528"

        from openai import AsyncOpenAI

        default_headers: Dict[str, str] = {}
        http_referer = os.getenv("AGENTROUTER_HTTP_REFERER") or os.getenv("HTTP_REFERER")
        x_title = os.getenv("AGENTROUTER_X_TITLE") or os.getenv("X_TITLE")
        if http_referer:
            default_headers["HTTP-Referer"] = http_referer
        if x_title:
            default_headers["X-Title"] = x_title

        self.client = AsyncOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            default_headers=default_headers or None,
        )

    async def generate_with_reasoning(
        self, prompt: str, *, temperature: float | None = None, max_tokens: int | None = None
    ) -> Dict[str, str]:
        """
        Generate a completion and extract both final content and reasoning trace.

        Note: If temperature is None, the parameter is omitted (server default).
        """
        messages = [{"role": "user", "content": prompt}]

        kwargs: Dict[str, Any] = {"model": self.model, "messages": messages}
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_tokens is not None:
            kwargs["max_tokens"] = max_tokens

        response = await self.client.chat.completions.create(**kwargs)

        if not getattr(response, "choices", None):
            return {"content": "", "reasoning": ""}

        message = response.choices[0].message

        content = getattr(message, "content", "") or ""
        if not isinstance(content, str):
            content = str(content)

        reasoning = getattr(message, "reasoning_content", None)
        if not reasoning and hasattr(message, "model_dump"):
            dumped = message.model_dump()
            reasoning = dumped.get("reasoning_content")

        if not reasoning:
            import re

            match = re.search(r"<think>(.*?)</think>", content, flags=re.DOTALL | re.IGNORECASE)
            if match:
                reasoning = (match.group(1) or "").strip()
                content = (re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL | re.IGNORECASE)).strip()

        reasoning = reasoning or ""
        if not isinstance(reasoning, str):
            reasoning = str(reasoning)

        return {"content": content.strip(), "reasoning": reasoning.strip()}
