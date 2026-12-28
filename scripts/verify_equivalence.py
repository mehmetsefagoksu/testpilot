"""Random differential testing of mutants that survive HumanEval's official tests.

For each surviving mutant we call the original function and the mutant on
thousands of random VALID inputs and compare the results.
  - mutants listed in data/equivalent_mutants.json must never differ
  - all other surviving mutants should differ on at least one input
"""
import importlib.util
import json
import random
import signal
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FUNCS = ROOT / "data" / "functions"
EQUIV = {k: v for k, v in json.loads((ROOT / "data" / "equivalent_mutants.json").read_text()).items()
         if not k.startswith("_")}
SURVIVORS = {
    "HumanEval_39": ["m005.py", "m006.py", "m007.py", "m013.py"],
    "HumanEval_40": ["m000.py", "m001.py", "m002.py"],
    "HumanEval_43": ["m001.py"],
    "HumanEval_93": ["m000.py"],
    "HumanEval_94": ["m001.py", "m004.py", "m010.py", "m015.py"],
    "HumanEval_99": ["m000.py", "m002.py", "m003.py", "m004.py", "m006.py", "m007.py", "m008.py",
                     "m009.py", "m011.py", "m015.py", "m016.py", "m019.py", "m020.py", "m022.py", "m023.py"],
    "HumanEval_142": ["m011.py"],
    "HumanEval_143": ["m005.py", "m006.py", "m011.py", "m012.py", "m016.py"],
    "HumanEval_147": ["m002.py", "m003.py", "m006.py"],
    "HumanEval_148": ["m015.py"],
    "HumanEval_154": ["m003.py", "m005.py", "m007.py", "m010.py"],
}
R = random.Random(0)
PLANETS = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto", "Sun"]


def ints(lo, hi, n_lo, n_hi):
    return [R.randint(lo, hi) for _ in range(R.randint(n_lo, n_hi))]


def word(lo, hi, alphabet=string.ascii_letters):
    return "".join(R.choice(alphabet) for _ in range(R.randint(lo, hi)))


GEN = {
    "HumanEval_39": lambda: (R.randint(1, 9),),
    "HumanEval_40": lambda: (ints(-6, 6, 0, 7),),
    "HumanEval_43": lambda: (ints(-6, 6, 0, 7),),
    "HumanEval_93": lambda: (word(0, 12),),
    "HumanEval_94": lambda: (ints(0, 60, 1, 9),),
    "HumanEval_99": lambda: (str(R.randint(-25, 25)) + R.choice(["", ".0", ".5", ".50", ".25", ".75", ".500", ".1", ".00"]),),
    "HumanEval_142": lambda: (ints(-6, 6, 0, 14),),
    "HumanEval_143": lambda: (" ".join(word(1, 9, string.ascii_lowercase) for _ in range(R.randint(1, 6))),),
    "HumanEval_147": lambda: (R.randint(1, 16),),
    "HumanEval_148": lambda: (R.choice(PLANETS), R.choice(PLANETS)),
    "HumanEval_154": lambda: (word(0, 7, "abc"), word(0, 4, "abc")),
}


def load(path, entry):
    spec = importlib.util.spec_from_file_location(f"m{abs(hash(str(path)))}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, entry)


class Timeout(Exception):
    pass


def call(f, args):
    def handler(*_):
        raise Timeout
    signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, 0.5)
    try:
        return ("ok", f(*args))
    except Timeout:
        return ("timeout", None)
    except Exception as e:
        return ("error", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def main(trials=3000):
    entries = {json.loads(l)["dir"]: json.loads(l)["entry_point"]
               for l in (ROOT / "data" / "selected.jsonl").read_text().splitlines()}
    problems = 0
    for task, mutants in SURVIVORS.items():
        orig = load(FUNCS / task / "solution.py", entries[task])
        inputs = [GEN[task]() for _ in range(trials)]
        expected = [call(orig, a) for a in inputs]
        for m in mutants:
            mut = load(FUNCS / task / "mutants" / m, entries[task])
            diff = next((a for a, e in zip(inputs, expected) if call(mut, a) != e), None)
            claimed = m in EQUIV.get(task, {})
            ok = (diff is None) == claimed
            problems += not ok
            verdict = "equivalent " if claimed else "killable   "
            evidence = "no difference found" if diff is None else f"differs on {diff!r}"
            print(f"{'OK ' if ok else '!! '}{task:<14}{m}  {verdict} {evidence}")
    n_eq = sum(len(v) for v in EQUIV.values())
    print(f"\nequivalent: {n_eq}   killable survivors: {sum(map(len, SURVIVORS.values())) - n_eq}"
          f"   disagreements: {problems}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
