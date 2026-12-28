"""Scoring of a final test file. Runs the real sandbox runner, but locally instead of in Docker."""
import json

import pytest
from conftest import ROOT

from testpilot import tools
from testpilot.evaluate import evaluate_suite

HEAD = "import pytest\nfrom solution import *\n\n"
GOOD = HEAD + "def test_a():\n    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]\n\ndef test_b():\n    assert intersperse([], 4) == []\n"


def score(code):
    return evaluate_suite("HumanEval_5", code)


def test_good_suite():
    r = score(GOOD)
    assert r["valid"] and r["mutation_score"] == 100 and r["line_cov"] == 100
    assert r["mutants_total"] == 6


@pytest.mark.parametrize("bad", [
    GOOD + "\ndef test_wrong():\n    assert intersperse([1], 4) == [4]\n",   # one wrong test among good ones
    "def test_a(:\n",                                                        # not valid Python
    HEAD,                                                                    # no tests
    GOOD + "\n@pytest.mark.skip\ndef test_c():\n    assert False\n",         # pytest exits with 0 here
])
def test_invalid_suite_scores_zero(bad):
    r = score(bad)
    assert not r["valid"]
    assert r["mutation_score"] == r["line_cov"] == r["branch_cov"] == 0


def test_skipped_tests_are_reported():
    assert score(GOOD + "\n@pytest.mark.skip\ndef test_c():\n    assert False\n")["tests_skipped"] == 1


def test_full_coverage_does_not_mean_a_full_mutation_score():
    r = score(HEAD + "def test_a():\n    intersperse([1, 2, 3], 4)\n    intersperse([], 4)\n")
    assert r["valid"] and r["line_cov"] == 100 and r["mutation_score"] < 100


def test_equivalent_mutants_are_never_scored():
    removed = {k: v for k, v in json.loads((ROOT / "data" / "equivalent_mutants.json").read_text()).items()
               if not k.startswith("_")}
    tasks = [t["dir"] for t in tools.list_tasks()]
    used = {t: {f.name for f in tools.mutant_files(t)} for t in tasks}
    assert len(tasks) == 30
    assert sum(len(v) for v in removed.values()) == 24
    assert sum(len(v) for v in used.values()) == 361
    assert not any(used[t] & set(m) for t, m in removed.items())
