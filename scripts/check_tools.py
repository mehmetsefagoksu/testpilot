"""Sanity check for the tools (no LLM involved).

Uses HumanEval's own official tests as the "test suite" for every task and
reports test results, coverage and mutation score. Expected: all official
suites pass on the reference code.

    python scripts/check_tools.py            # all 30 tasks
    python scripts/check_tools.py 3          # first 3 tasks only
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from testpilot.tools import FUNCS, get_coverage, list_tasks, run_mutation, run_tests  # noqa: E402

limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
tasks = list_tasks()[:limit]
print(f"{'task':<15}{'tests':>8}{'line%':>8}{'branch%':>9}{'mutation':>14}{'time':>7}")
rows = []
for t in tasks:
    name = t["dir"]
    test_src = (FUNCS / name / "official_test.py").read_text()
    t0 = time.time()
    r = run_tests(name, test_src)
    c = get_coverage(name, test_src)
    m = run_mutation(name, test_src)
    dt = time.time() - t0
    rows.append((r["all_passed"], c["line_coverage"], c["branch_coverage"], m["score"]))
    print(f"{name:<15}{'PASS' if r['all_passed'] else 'FAIL':>8}{c['line_coverage']:>8}"
          f"{c['branch_coverage']:>9}{m['killed']:>6}/{m['total']:<3} {m['score']:>5}%{dt:>6.1f}s")
n = len(rows)
print(f"\nvalid: {sum(r[0] for r in rows)}/{n}   "
      f"mean line: {sum(r[1] for r in rows)/n:.1f}%   "
      f"mean branch: {sum(r[2] for r in rows)/n:.1f}%   "
      f"mean mutation: {sum(r[3] for r in rows)/n:.1f}%")
