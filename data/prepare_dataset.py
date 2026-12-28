"""Select the 30 HumanEval functions used in the TestPilot experiments.

Selection rule (reproducible):
  1. Start from all 164 HumanEval tasks.
  2. Keep only tasks whose code uses the standard library only (standalone).
  3. Keep only tasks whose reference solution contains at least one branch or
     loop (if / for / while), so that coverage is meaningful.
  4. Keep only tasks with at least MIN_MUTANTS valid mutants (see
     generate_mutants.py), so that the mutation score is meaningful.
  5. Randomly sample 30 of the remaining tasks with a fixed seed (42).

For each selected task we write:
  data/functions/<task>/solution.py       prompt + canonical solution
  data/functions/<task>/official_test.py  HumanEval's own tests (sanity check only)
and a summary file data/selected.jsonl.
"""
import ast
import gzip
import json
import random
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_mutants import mutants_of  # noqa: E402

SEED = 42
N = 30
MIN_MUTANTS = 3
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw" / "HumanEval.jsonl.gz"
OUT = ROOT / "functions"
STDLIB = set(sys.stdlib_module_names)


def imports_ok(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        else:
            continue
        if any(n.split(".")[0] not in STDLIB for n in names):
            return False
    return True


def has_branch(code):
    tree = ast.parse(code)
    return any(isinstance(n, (ast.If, ast.For, ast.While, ast.IfExp, ast.comprehension))
               for n in ast.walk(tree))


def main():
    tasks = [json.loads(l) for l in gzip.open(RAW, "rt")]
    eligible = []
    for t in tasks:
        src = t["prompt"] + t["canonical_solution"]
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        if (imports_ok(tree) and has_branch(src)
                and sum(1 for _ in mutants_of(src)) >= MIN_MUTANTS):
            eligible.append(t)

    rng = random.Random(SEED)
    chosen = sorted(rng.sample(eligible, N), key=lambda t: int(t["task_id"].split("/")[1]))

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    summary = []
    for t in chosen:
        name = t["task_id"].replace("/", "_")
        d = OUT / name
        d.mkdir()
        (d / "solution.py").write_text(t["prompt"] + t["canonical_solution"])
        (d / "official_test.py").write_text(
            "from solution import *\n\n" + t["test"] +
            f"\n\ndef test_official():\n    check({t['entry_point']})\n")
        summary.append({"task_id": t["task_id"], "dir": name, "entry_point": t["entry_point"],
                        "loc": len((t["prompt"] + t["canonical_solution"]).splitlines())})

    with open(ROOT / "selected.jsonl", "w") as f:
        for s in summary:
            f.write(json.dumps(s) + "\n")
    print(f"total={len(tasks)} eligible={len(eligible)} selected={len(chosen)}")
    for s in summary:
        print(f"  {s['task_id']:<14} {s['entry_point']:<28} {s['loc']} lines")


if __name__ == "__main__":
    main()
