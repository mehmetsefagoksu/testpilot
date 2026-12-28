"""Demo back end: runs the SAME agent, tools and evaluation as the experiment and reports events.

No Streamlit code here. A "lane" is one configuration (B0, B1 or B2) working on one function.
"""
import ast
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from testpilot import tools  # noqa: E402
from testpilot.agent import CONFIGS  # noqa: E402
from testpilot.evaluate import evaluate_suite  # noqa: E402
from testpilot.llm import get_model  # noqa: E402
from testpilot.sandbox import DOCKER_LIMITS, IMAGE  # noqa: E402

RECORDINGS = Path(__file__).resolve().parent / "recordings"
MAX_MUTANTS = 40  # keeps custom code fast enough for a live demo

MODELS = {  # label -> (model name, thinking setting, API key variable)
    "DeepSeek Flash": ("deepseek:deepseek-flash", "off", "DEEPSEEK_API_KEY"),
    "Gemini 3.5 Flash-Lite": ("google_genai:gemini-3.5-flash-lite", "", "GOOGLE_API_KEY"),
}

OWN_EXAMPLE = '''def shipping_fee(weight_kg, distance_km, express=False):
    """Return the shipping fee in TL.

    Base fee is 30 TL. Every started kg above 5 kg adds 4 TL.
    Distances over 500 km add 20 TL. Express doubles the total.
    Non-positive weights raise ValueError.
    """
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    fee = 30
    if weight_kg > 5:
        extra = weight_kg - 5
        fee += 4 * (int(extra) if extra == int(extra) else int(extra) + 1)
    if distance_km > 500:
        fee += 20
    if express:
        fee *= 2
    return fee
'''


def available_models():
    return {k: v for k, v in MODELS.items() if os.environ.get(v[2], "").strip()}


def select_model(label):
    name, thinking, _ = MODELS[label]
    os.environ["TESTPILOT_MODEL"] = name
    os.environ["TESTPILOT_THINKING"] = thinking


def docker_ready():
    if os.environ.get("TESTPILOT_BACKEND") == "local":
        return True
    try:
        return subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True, timeout=15).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def functions_in(source):
    """Top-level function names; raises SyntaxError for invalid code."""
    return [n.name for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)]


def _mutants_json(source):
    work = Path(tempfile.mkdtemp(prefix="tp_mut_"))
    try:
        (work / "solution.py").write_text(source)
        gen, maker = ROOT / "data" / "generate_mutants.py", ROOT / "app" / "make_mutants.py"
        if os.environ.get("TESTPILOT_BACKEND") == "local":
            cmd = [sys.executable, str(maker), str(work / "solution.py")]
            env = {**os.environ, "PYTHONPATH": str(gen.parent)}
        else:
            cmd = ["docker", "run", "--rm", *DOCKER_LIMITS, "-v", f"{work}:/work:ro",
                   "-v", f"{gen}:/opt/generate_mutants.py:ro", "-v", f"{maker}:/opt/make_mutants.py:ro",
                   IMAGE, "python", "/opt/make_mutants.py", "/work/solution.py"]
            env = None
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120, env=env)
        lines = [l for l in p.stdout.splitlines() if l.startswith("[")]
        if not lines:
            raise RuntimeError(f"mutant generation failed:\n{p.stderr[-800:]}")
        return json.loads(lines[-1])
    finally:
        shutil.rmtree(work, ignore_errors=True)


def register_custom(source):
    """Make user code available to the tools under a task name; returns the name."""
    name = "custom_" + hashlib.sha1(source.encode()).hexdigest()[:10]
    if name not in tools.CUSTOM:
        muts = _mutants_json(source)
        if len(muts) > MAX_MUTANTS:  # evenly spread sample, deterministic
            step = len(muts) / MAX_MUTANTS
            muts = [muts[int(i * step)] for i in range(MAX_MUTANTS)]
        folder = Path(tempfile.mkdtemp(prefix="tp_custom_"))
        files, index = [], {}
        for i, m in enumerate(muts):
            f = folder / f"m{i:03d}.py"
            f.write_text(m["source"])
            files.append(f)
            index[f.name] = {k: m[k] for k in ("line", "before", "after")}
        tools.CUSTOM[name] = {"source": source, "mutants": files, "index": index}
    return name


def mutant_index(task):
    if task in tools.CUSTOM:
        return tools.CUSTOM[task]["index"]
    return {m["id"]: m for m in json.loads((tools.FUNCS / task / "mutants" / "index.json").read_text())}


def run_lane(cfg, task, entry_point, push):
    """Run one configuration. `push(event)` gets every step; the last event is `done` or `error`."""
    t0 = time.time()

    def emit(e):
        push({"t": round(time.time() - t0, 2), **e})

    try:
        suite, info = CONFIGS[cfg](task, entry_point, model=get_model(), on_event=emit)
        emit({"type": "evaluating"})
        details = {}
        ev = evaluate_suite(task, suite, details)
        idx, mut = mutant_index(task), details.get("mutation")
        survived = [{"id": m["id"], **{k: idx[m["id"]][k] for k in ("line", "before", "after")}}
                    for m in (mut or {}).get("mutants", []) if not m["killed"]]
        emit({"type": "done", "suite": suite, "info": info, "eval": ev, "survived": survived,
              "output": details["tests"]["output"], "custom": task in tools.CUSTOM})
    except BaseException as e:  # noqa: BLE001 - shown to the user instead of a frozen screen
        emit({"type": "error", "message": f"{type(e).__name__}: {str(e)[:400]}"})


def save_recording(meta, lanes):
    RECORDINGS.mkdir(exist_ok=True)
    path = RECORDINGS / f"{datetime.now():%Y-%m-%d_%H-%M-%S}_{meta['entry_point']}.json"
    path.write_text(json.dumps({**meta, "saved": f"{datetime.now():%d %b %Y %H:%M}", "lanes": lanes}))
    return path


def list_recordings():
    out = []
    for f in sorted(RECORDINGS.glob("*.json"), reverse=True):
        try:
            out.append((f, json.loads(f.read_text())))
        except (OSError, ValueError):
            continue
    return out
