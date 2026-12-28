"""List the Gemini models your GOOGLE_API_KEY (from .env) can use for text generation.

    python scripts/list_models.py

Your key is read from .env and only sent to Google; it is never printed.
"""
import json
import os
import ssl
import urllib.request
from pathlib import Path

from dotenv import load_dotenv

try:  # python.org builds on macOS do not use the system certificates by default
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
key = os.environ.get("GOOGLE_API_KEY", "").strip()
if not key:
    raise SystemExit("GOOGLE_API_KEY is empty in .env")

models, token = [], ""
while True:
    url = "https://generativelanguage.googleapis.com/v1beta/models?pageSize=100" + (f"&pageToken={token}" if token else "")
    req = urllib.request.Request(url, headers={"x-goog-api-key": key})
    data = json.load(urllib.request.urlopen(req, timeout=30, context=SSL_CTX))
    models += data.get("models", [])
    token = data.get("nextPageToken")
    if not token:
        break

text_models = [m for m in models if "generateContent" in m.get("supportedGenerationMethods", [])]
print(f"{'model id (use after google_genai:)':<45} display name")
for m in sorted(text_models, key=lambda m: m["name"]):
    print(f"{m['name'].removeprefix('models/'):<45} {m.get('displayName', '')}")
print(f"\n{len(text_models)} models. Example .env line:  TESTPILOT_MODEL=google_genai:<model id>")
