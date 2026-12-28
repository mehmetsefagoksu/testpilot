"""Measure HumanEval's own (human-written) tests with exactly the same tools and
rules as the generated suites. Saved to results/official_baseline.json and used as
a reference row in the analysis.

    python scripts/official_baseline.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from testpilot.evaluate import evaluate_suite  # noqa: E402
from testpilot.tools import FUNCS, list_tasks  # noqa: E402

out = {}
for t in list_tasks():
    ev = evaluate_suite(t["dir"], (FUNCS / t["dir"] / "official_test.py").read_text())
    out[t["dir"]] = ev
    print(f"{t['dir']:<15} valid={ev['valid']} line={ev['line_cov']} branch={ev['branch_cov']} mut={ev['mutation_score']}")
path = Path(__file__).resolve().parent.parent / "results" / "official_baseline.json"
path.write_text(json.dumps(out, indent=1))
n = len(out)
print(f"\nmean mutation {sum(v['mutation_score'] for v in out.values())/n:.2f}%  -> {path.name}")
