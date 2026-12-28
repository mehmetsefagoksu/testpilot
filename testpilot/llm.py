"""LLM access + token/cost/latency accounting.

Configuration comes from the .env file in the project root (never committed):

    TESTPILOT_MODEL=google_genai:<model-name>  # or openai:<model>, anthropic:<model>, or fake
    GOOGLE_API_KEY=...                         # or OPENAI_API_KEY / ANTHROPIC_API_KEY
    PRICE_IN_PER_M=...                         # USD per 1M input tokens  (from the provider's pricing page)
    PRICE_OUT_PER_M=...                        # USD per 1M output tokens
    TESTPILOT_TEMPERATURE=                     # optional; empty = provider default

The same model is used for all configurations (B0, B1, B2).
"""
import os
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import AIMessage

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


# USD per 1M tokens (input, output), paid tier. Models not listed use PRICE_*_PER_M from .env.
# Source: ai.google.dev/gemini-api/docs/pricing. The 3.8 Flash price is valid until 2026-12-31.
PRICES = {"google_genai:gemini-3.5-flash-lite": (0.30, 2.50),
          "google_genai:gemini-3.1-flash-lite": (0.25, 1.50),
          "google_genai:gemini-3.8-flash": (0.75, 3.75),
          "zai:glm-4.7-flash": (0.0, 0.0),  # free of charge on Z.ai (docs.z.ai pricing page)
          # Peak, cache-miss price (off-peak is half), so the reported cost is an upper estimate.
          "deepseek:deepseek-flash": (0.30, 1.20)}
# OpenAI-compatible providers: prefix -> (base URL, API key variable)
COMPATIBLE = {"zai": ("https://api.z.ai/api/paas/v4/", "ZAI_API_KEY"),
              "deepseek": ("https://api.deepseek.com", "DEEPSEEK_API_KEY"),
              "nvidia": ("https://integrate.api.nvidia.com/v1", "NVIDIA_API_KEY")}


class DailyQuotaExceeded(RuntimeError):
    """The provider's per-day request quota is used up; retrying today is pointless."""


def model_name():
    return os.environ.get("TESTPILOT_MODEL", "fake")


@dataclass
class Usage:
    llm_calls: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    llm_seconds: float = 0.0
    rate_limit_waits: int = 0
    wait_seconds: float = 0.0

    @property
    def cost_usd(self):
        p_in, p_out = PRICES.get(model_name()) or (
            float(os.environ.get("PRICE_IN_PER_M", 0) or 0), float(os.environ.get("PRICE_OUT_PER_M", 0) or 0))
        return (self.input_tokens * p_in + self.output_tokens * p_out) / 1_000_000

    def as_dict(self):
        return {**asdict(self), "cost_usd": round(self.cost_usd, 6)}


class FakeModel:
    """Offline stand-in for an LLM, used to test the pipeline without an API key.
    Always answers with a tiny, valid test file."""

    def bind_tools(self, tools):
        return self

    def invoke(self, messages):
        text = ("```python\nfrom solution import *\n\n\n"
                "def test_module_imports():\n    assert True\n```")
        return AIMessage(content=text, usage_metadata={"input_tokens": 100, "output_tokens": 20,
                                                       "total_tokens": 120})


def get_model():
    name = model_name()
    if name == "fake":
        return FakeModel()
    from langchain.chat_models import init_chat_model
    kwargs = {}
    temp = os.environ.get("TESTPILOT_TEMPERATURE", "").strip()
    if temp:
        kwargs["temperature"] = float(temp)
    level = os.environ.get("TESTPILOT_THINKING", "").strip()
    provider = name.split(":", 1)[0]
    if provider in COMPATIBLE:
        from langchain_openai import ChatOpenAI
        base_url, key_name = COMPATIBLE[provider]
        key = os.environ.get(key_name, "").strip()
        if not key:
            raise SystemExit(f"{key_name} is missing in .env")
        if level:  # these providers only have on/off
            on = level not in ("off", "minimal")
            kwargs["extra_body"] = ({"chat_template_kwargs": {"thinking": on, "enable_thinking": on}}
                                    if provider == "nvidia" else {"thinking": {"type": "enabled" if on else "disabled"}})
        return ChatOpenAI(model=name.split(":", 1)[1], api_key=key, timeout=300, max_retries=0,
                          base_url=os.environ.get("TESTPILOT_BASE_URL", base_url), **kwargs)
    if level:  # Google models only, e.g. "minimal" (for Gemma 4: thinking off)
        kwargs["thinking_level"] = level
    return init_chat_model(name, **kwargs)


RATE_LIMIT_HINTS = ("429", "rate limit", "rate_limit", "resource_exhausted", "quota", "overloaded", "529", "503")
MAX_ATTEMPTS = 8


def invoke(model, messages, usage: Usage, on_wait=None):
    """Call the model once and record tokens and time in `usage`.

    Rate-limit / overload errors are retried with exponential backoff. Waiting
    time is NOT counted as latency: only the successful call is timed.
    """
    # Z.ai's free model is often briefly overloaded: retry more often, with shorter waits.
    attempts, max_wait = (40, 45) if model_name().startswith("zai:") else (MAX_ATTEMPTS, 300)
    for attempt in range(attempts):
        t0 = time.time()
        try:
            resp = model.invoke(messages)
            break
        except Exception as e:
            msg = str(e).lower()
            if "perday" in msg or "per day" in msg:
                raise DailyQuotaExceeded(str(e)[:400]) from e
            if "insufficient balance" in msg or "invalid api key" in msg:
                raise
            if attempt == attempts - 1 or not any(h in msg for h in RATE_LIMIT_HINTS):
                raise
            wait = min(15 * 2 ** attempt, max_wait)
            usage.rate_limit_waits += 1
            usage.wait_seconds = round(usage.wait_seconds + time.time() - t0 + wait, 3)
            print(f"    rate limited, waiting {wait}s ({type(e).__name__}: {str(e)[:160]})", flush=True)
            if on_wait:
                on_wait(wait)
            time.sleep(wait)
    usage.llm_seconds = round(usage.llm_seconds + time.time() - t0, 3)
    usage.llm_calls += 1
    meta = getattr(resp, "usage_metadata", None) or {}
    usage.input_tokens += meta.get("input_tokens", 0)
    usage.output_tokens += meta.get("output_tokens", 0)
    return resp
