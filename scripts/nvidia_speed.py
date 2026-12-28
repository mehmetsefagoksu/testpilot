"""Which NVIDIA-hosted models can we use, and how fast are they? (one short tool call per model)

    python scripts/nvidia_speed.py

Reads NVIDIA_API_KEY from .env; the key is never printed.
"""
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv  # noqa: E402
from openai import OpenAI  # noqa: E402

load_dotenv(ROOT / ".env")
key = os.environ.get("NVIDIA_API_KEY", "").strip()
if not key:
    raise SystemExit("NVIDIA_API_KEY is missing in .env")
client = OpenAI(api_key=key, base_url=os.environ.get("TESTPILOT_BASE_URL", "https://integrate.api.nvidia.com/v1"),
                timeout=60, max_retries=0)
ids = sorted(m.id for m in client.models.list().data)
deepseek = [i for i in ids if "deepseek" in i.lower()]
print(f"{len(ids)} models. DeepSeek: {', '.join(deepseek) or 'none'}\n")
skip = re.compile(r"embed|rerank|guard|vision|-vl|ocr|audio|speech|reward|safety|pii|retriev|parse|clip", re.I)
WANTED = ("deepseek", "glm", "qwen", "kimi", "mistral", "gpt-oss", "llama-3.3", "minimax")
cand = [i for i in ids if any(w in i.lower() for w in WANTED) and not skip.search(i)][:20]
TOOL = [{"type": "function", "function": {"name": "submit_tests", "description": "Submit the complete test file.",
         "parameters": {"type": "object", "properties": {"test_code": {"type": "string"}}, "required": ["test_code"]}}}]
ASK = ("Write 5 short pytest tests for `def add(a, b): return a + b` (module `solution`) and submit the "
       "complete file with the submit_tests tool.")


def probe(m):
    t0 = time.time()
    try:
        r = client.chat.completions.create(
            model=m, messages=[{"role": "user", "content": ASK}], tools=TOOL, max_tokens=1500,
            extra_body={"chat_template_kwargs": {"thinking": False, "enable_thinking": False}})
        tool = "yes" if r.choices[0].message.tool_calls else "no"
        return time.time() - t0, m, tool, f"{r.usage.completion_tokens if r.usage else '?'} tokens"
    except Exception as e:
        return 999.0, m, "-", f"{type(e).__name__}: {str(e)[:90]}"


with ThreadPoolExecutor(4) as pool:
    rows = sorted(pool.map(probe, cand))
print(f"{'model':<48}{'time':>7}  tool call  note")
for t, m, tool, note in rows:
    print(f"{m:<48}{'fail' if t == 999.0 else f'{t:.1f}s':>7}  {tool:<9}  {note}")
