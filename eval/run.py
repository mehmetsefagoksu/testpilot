"""Run experiments and append one JSON line per run to results/runs.jsonl.

Resumable: a run that is already in the results file with the same model, settings, prompt, config,
task and repetition is skipped. Every run also stores the code and package versions it used.

Examples
    python -m eval.run --configs B0 --tasks 3 --reps 1        # quick try: 3 tasks, 1 repetition
    python -m eval.run --configs B0 B1 B2 --reps 3            # the full experiment (270 runs)
    python -m eval.run --configs B0 --only HumanEval_43       # a single task
    python -m eval.run --configs B0 B1 --prompts minimal bug_focused --out results/runs_prompts.jsonl
    python -m eval.run --configs B0 B1 B2 --model google_genai:gemini-3.8-flash --out results/runs_models.jsonl

If the provider's daily quota runs out, the script stops; run the same command again after the reset.
"""
import argparse
import json
import os
import platform
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from testpilot.agent import CONFIGS, MAX_LLM_CALLS, MAX_REVISIONS  # noqa: E402
from testpilot.evaluate import evaluate_suite  # noqa: E402
from testpilot.llm import PRICES, DailyQuotaExceeded, get_model, model_name  # noqa: E402
from testpilot.prompts import SYSTEMS  # noqa: E402
from testpilot.sandbox import IMAGE  # noqa: E402
from testpilot.tools import list_tasks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"


def settings():
    """Model settings that change the output; None = provider default."""
    temp = os.environ.get("TESTPILOT_TEMPERATURE", "").strip()
    return {"thinking": os.environ.get("TESTPILOT_THINKING", "").strip() or None,
            "temperature": float(temp) if temp else None}


def environment():
    """Versions of everything that produced a run, so that it can be traced and repeated."""
    def out(*cmd):
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=20, cwd=ROOT)
            return p.stdout.strip() if p.returncode == 0 else ""
        except (OSError, subprocess.TimeoutExpired):
            return ""

    packages = {}
    for name in ("langchain", "langchain-google-genai", "langchain-openai"):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            pass
    return {"commit": out("git", "rev-parse", "--short", "HEAD") or None,
            "uncommitted_changes": bool(out("git", "status", "--porcelain", "--", "testpilot", "eval", "sandbox", "data")),
            "sandbox_image": out("docker", "image", "inspect", "--format", "{{.Id}}", IMAGE)[:19] or None,
            "python": platform.python_version(), "packages": packages,
            "max_revisions": MAX_REVISIONS, "max_llm_calls": MAX_LLM_CALLS}


def done_keys(path):
    if not path.exists():
        return set()
    keys = set()
    for line in path.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            if r.get("status") == "ok":
                keys.add((r["model"], r.get("thinking"), r.get("temperature"), r.get("prompt", "default"),
                          r["config"], r["task"], r["rep"]))
    return keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", nargs="+", default=["B0"])
    ap.add_argument("--tasks", type=int, default=None, help="use only the first N tasks")
    ap.add_argument("--only", nargs="+", default=None, help="specific task dirs")
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--out", default=str(RESULTS / "runs.jsonl"))
    ap.add_argument("--model", default=None, help="overrides TESTPILOT_MODEL from .env")
    ap.add_argument("--thinking", default=None, help="Google thinking level (e.g. minimal) or, for zai/deepseek models, off; default = provider default")
    ap.add_argument("--prompts", nargs="+", default=["default"], choices=list(SYSTEMS))
    args = ap.parse_args()
    if args.thinking:
        os.environ["TESTPILOT_THINKING"] = args.thinking
    if args.model:
        os.environ["TESTPILOT_MODEL"] = args.model
        if args.model not in PRICES:  # the .env price belongs to the .env model, not to this one
            os.environ["PRICE_IN_PER_M"] = os.environ["PRICE_OUT_PER_M"] = "0"
            print(f"note: no price known for {args.model}; cost is recorded as 0")

    tasks = list_tasks()
    if args.only:
        tasks = [t for t in tasks if t["dir"] in args.only]
    if args.tasks:
        tasks = tasks[:args.tasks]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = done_keys(out)
    model = get_model()
    mname = model_name()
    sett, env = settings(), environment()
    # Suites of the main experiment live in results/suites/<model>/; any other results file gets
    # its own folder, so a new experiment can never overwrite the main one's suites.
    suites = RESULTS / "suites" if out.resolve() == (RESULTS / "runs.jsonl").resolve() else RESULTS / "suites" / out.stem
    print(f"model: {mname}   prompts: {args.prompts}   configs: {args.configs}   tasks: {len(tasks)}   reps: {args.reps}")

    todo = [(rep, prompt, cfg, t) for rep in range(1, args.reps + 1) for prompt in args.prompts
            for cfg in args.configs for t in tasks
            if (mname, sett["thinking"], sett["temperature"], prompt, cfg, t["dir"], rep) not in done]
    print(f"{len(todo)} runs to do")
    for n, (rep, prompt, cfg, t) in enumerate(todo):
        rec = {"model": mname, "prompt": prompt, **sett, "config": cfg, "task": t["dir"], "rep": rep, "env": env,
               "time": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        t0 = time.time()
        try:
            test_src, info = CONFIGS[cfg](t["dir"], t["entry_point"], model=model, prompt=prompt)
            ev = evaluate_suite(t["dir"], test_src)
            folder = suites / mname.replace(":", "_").replace("/", "_")
            if prompt != "default":
                folder = folder / f"prompt_{prompt}"
            suite_path = folder / cfg / f"{t['dir']}_r{rep}.py"
            suite_path.parent.mkdir(parents=True, exist_ok=True)
            suite_path.write_text(test_src)
            rec.update({"status": "ok", **info, **ev, "suite": str(suite_path.relative_to(ROOT))})
        except DailyQuotaExceeded as e:
            print(f"\nDaily quota used up: {len(todo) - n} runs left. Finished runs are saved.\n"
                  f"Run the same command again after the quota resets.\n{e}")
            return
        except Exception as e:  # keep going; failed runs are retried next time
            rec.update({"status": "error", "error": f"{type(e).__name__}: {e}",
                        "trace": traceback.format_exc()[-1500:]})
        rec["total_seconds"] = round(time.time() - t0, 2)
        with out.open("a") as f:
            f.write(json.dumps(rec) + "\n")
        tag = f"[{cfg} r{rep}]" if prompt == "default" else f"[{prompt} {cfg} r{rep}]"
        if rec["status"] == "ok":
            print(f"{tag} {t['dir']:<14} valid={str(rec['valid']):<5} "
                  f"tests={rec['tests_passed']}/{rec['tests_collected']} "
                  f"line={rec['line_cov']:>5} branch={rec['branch_cov']:>5} "
                  f"mut={rec['mutation_score']:>5}  ${rec['cost_usd']:.4f}  "
                  f"gen={rec['gen_seconds']}s")
        else:
            print(f"{tag} {t['dir']:<14} ERROR {rec['error']}")


if __name__ == "__main__":
    main()
