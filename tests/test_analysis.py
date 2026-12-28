"""Cost, statistics and the recorded results."""
import json
from collections import Counter

import numpy as np
import pytest
from conftest import ROOT

from eval import run
from eval.stats import holm, paired_test
from testpilot.llm import Usage


def load(name):
    rows = [json.loads(l) for l in (ROOT / "results" / name).read_text().splitlines() if l.strip()]
    return [r for r in rows if r["status"] == "ok"]


def per_function(rows, column, **where):
    d = {}
    for r in rows:
        if all(r.get(k, "default") == v for k, v in where.items()):
            d.setdefault(r["task"], []).append(float(r[column]))
    return [np.mean(d[t]) for t in sorted(d)]


def test_cost(monkeypatch):
    monkeypatch.setenv("TESTPILOT_MODEL", "google_genai:gemini-3.5-flash-lite")
    assert Usage(input_tokens=1_000_000, output_tokens=100_000).cost_usd == pytest.approx(0.30 + 0.25)


def test_tied_differences_share_a_rank():
    """1 - 2/3 and 2/3 - 1/3 are equal, but not as floating-point numbers. Averages over three repetitions
    must therefore give the same p-value as the whole-number counts behind them."""
    rows = load("runs.jsonl") + load("runs_prompts.jsonl")
    minimal, bug = (np.array(per_function(rows, "valid", config="B0", prompt=p)) for p in ("minimal", "bug_focused"))
    p = paired_test(minimal, bug)[3]
    assert p == pytest.approx(paired_test(np.rint(minimal * 3), np.rint(bug * 3))[3])
    assert p == pytest.approx(0.0123, abs=5e-4)


def test_no_difference_gives_p_1():
    assert paired_test([1, 2, 3], [1, 2, 3])[1::2] == (0, 1.0)


def test_holm():
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert holm([0.5, 0.9]) == pytest.approx([1.0, 1.0])


@pytest.mark.parametrize("name, runs", [("runs.jsonl", 270), ("runs_prompts.jsonl", 360), ("runs_models.jsonl", 270)])
def test_recorded_experiments_are_complete(name, runs):
    rows = load(name)
    keys = Counter((r["model"], r.get("prompt", "default"), r["config"], r["task"], r["rep"]) for r in rows)
    assert len(rows) == len(keys) == runs
    assert all(r["mutation_score"] == r["line_cov"] == r["branch_cov"] == 0 for r in rows if not r["valid"])
    assert all(r["tests_passed"] == r["tests_collected"] for r in rows if r["valid"])  # nothing was skipped


def test_reported_main_result():
    rows = load("runs.jsonl")
    b0, b1, b2 = (per_function(rows, "mutation_score", config=c) for c in ("B0", "B1", "B2"))
    assert [round(float(np.mean(x)), 1) for x in (b0, b1, b2)] == [76.1, 98.1, 97.5]
    p = holm([paired_test(b0, b1)[3], paired_test(b0, b2)[3], paired_test(b1, b2)[3]])
    assert p[0] < 0.01 and p[1] < 0.01 and p[2] > 0.05


def test_finished_runs_are_skipped_only_with_the_same_settings(tmp_path):
    base = {"status": "ok", "model": "m", "config": "B1", "task": "t", "rep": 1}
    f = tmp_path / "r.jsonl"
    f.write_text("\n".join(json.dumps(r) for r in (base, {**base, "thinking": "off"}, {**base, "status": "error", "rep": 2})))
    assert run.done_keys(f) == {("m", None, None, "default", "B1", "t", 1), ("m", "off", None, "default", "B1", "t", 1)}
