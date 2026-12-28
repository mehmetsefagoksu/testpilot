"""The four tools TestPilot uses. Each returns plain data (dicts / strings).

  read_source(task)              -> source code of the function under test
  run_tests(task, test_src)      -> pass/fail counts and failure output
  get_coverage(task, test_src)   -> line/branch coverage and uncovered lines
  run_mutation(task, test_src)   -> mutation score on the fixed mutant set
                                    (equivalent mutants excluded)

`task` is a directory name such as "HumanEval_43" (see data/selected.jsonl).
"""
import json
from pathlib import Path

from .sandbox import run_in_sandbox

DATA = Path(__file__).resolve().parent.parent / "data"
FUNCS = DATA / "functions"


# Tasks that are not part of the dataset (the demo app registers user code here).
# name -> {"source": str, "mutants": [Path, ...]}
CUSTOM = {}


def list_tasks():
    return [json.loads(l) for l in (DATA / "selected.jsonl").read_text().splitlines() if l.strip()]


def read_source(task):
    if task in CUSTOM:
        return CUSTOM[task]["source"]
    return (FUNCS / task / "solution.py").read_text()


def run_tests(task, test_src):
    return run_in_sandbox("tests", read_source(task), test_src)


def get_coverage(task, test_src):
    return run_in_sandbox("coverage", read_source(task), test_src)


def equivalent_mutants(task):
    """Mutants proven equivalent (data/equivalent_mutants.json); never counted."""
    data = json.loads((DATA / "equivalent_mutants.json").read_text())
    return set(data.get(task, {}))


def mutant_files(task):
    """The fixed mutant set used for scoring: all valid mutants minus equivalent ones."""
    if task in CUSTOM:
        return CUSTOM[task]["mutants"]
    excluded = equivalent_mutants(task)
    return [f for f in sorted((FUNCS / task / "mutants").glob("m*.py")) if f.name not in excluded]


def run_mutation(task, test_src):
    return run_in_sandbox("mutation", read_source(task), test_src, mutant_files=mutant_files(task))
