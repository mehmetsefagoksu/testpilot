"""Runs INSIDE the sandbox container. Do not import project code here.

Usage:  python /opt/runner.py <mode>
    mode = tests | coverage | mutation

Expects /work to contain:
    solution.py          code under test
    test_solution.py     generated test suite
    mutants/m*.py        (mutation mode only) fixed mutant set
Prints a single JSON object to stdout.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

WORK = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/work")
PER_TEST_TIMEOUT = 5      # seconds per single test (pytest-timeout)
RUN_TIMEOUT = 60          # seconds for one whole pytest run
MAX_OUTPUT = 4000         # characters of failure output returned to the agent


def fresh_dir(solution_src):
    d = Path(tempfile.mkdtemp())
    (d / "solution.py").write_text(solution_src)
    shutil.copy(WORK / "test_solution.py", d / "test_solution.py")
    return d


def pytest_cmd(extra=()):
    return [sys.executable, "-m", "pytest", "test_solution.py", "-q", "--tb=short",
            "-p", "no:cacheprovider", f"--timeout={PER_TEST_TIMEOUT}", *extra]


def run(cmd, cwd):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=RUN_TIMEOUT)
        return p.returncode, p.stdout + p.stderr, False
    except subprocess.TimeoutExpired as e:
        return -1, (e.stdout or "") if isinstance(e.stdout, str) else "", True


def parse_junit(path):
    if not path.exists():
        return {"collected": 0, "passed": 0, "failed": 0, "errors": 0, "skipped": 0}
    root = ET.parse(path).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    n = int(suite.get("tests", 0))
    f = int(suite.get("failures", 0))
    e = int(suite.get("errors", 0))
    s = int(suite.get("skipped", 0))
    return {"collected": n, "passed": n - f - e - s, "failed": f, "errors": e, "skipped": s}


def mode_tests():
    d = fresh_dir((WORK / "solution.py").read_text())
    code, out, timed_out = run(pytest_cmd(["--junitxml=r.xml"]), d)
    res = parse_junit(d / "r.xml")
    res.update({"exit_code": code, "timed_out": timed_out,
                # pytest also exits with 0 when tests are skipped; a skipped test checks nothing
                "all_passed": code == 0 and res["collected"] > 0 and res["passed"] == res["collected"],
                "output": out[-MAX_OUTPUT:]})
    return res


def mode_coverage():
    d = fresh_dir((WORK / "solution.py").read_text())
    cmd = [sys.executable, "-m", "coverage", "run", "--branch", "--source=solution",
           "-m", "pytest", "test_solution.py", "-q", "-p", "no:cacheprovider",
           f"--timeout={PER_TEST_TIMEOUT}"]
    code, out, timed_out = run(cmd, d)
    run([sys.executable, "-m", "coverage", "json", "-o", "cov.json"], d)
    if not (d / "cov.json").exists():
        return {"ok": False, "exit_code": code, "timed_out": timed_out, "output": out[-MAX_OUTPUT:]}
    cov = json.loads((d / "cov.json").read_text())
    f = next(iter(cov["files"].values()))
    s = f["summary"]
    src_lines = (d / "solution.py").read_text().splitlines()
    missing = f["missing_lines"]
    return {
        "ok": True,
        "tests_exit_code": code,
        "line_coverage": round(100 * s["covered_lines"] / max(s["num_statements"], 1), 2),
        "branch_coverage": round(100 * s.get("covered_branches", 0) / max(s.get("num_branches", 0), 1), 2)
                           if s.get("num_branches") else 100.0,
        "num_statements": s["num_statements"],
        "num_branches": s.get("num_branches", 0),
        "missing_lines": [{"line": n, "code": src_lines[n - 1].strip()} for n in missing],
        "missing_branches": f.get("missing_branches", []),
    }


def mode_mutation():
    mutants = sorted((WORK / "mutants").glob("m*.py"))
    results = []
    for m in mutants:
        d = fresh_dir(m.read_text())
        code, _, timed_out = run(pytest_cmd(["-x"]), d)
        # A mutant is KILLED if the suite fails, errors or times out on it (an endless loop is a bug, too).
        results.append({"id": m.name, "killed": code != 0, "timed_out": timed_out})
        shutil.rmtree(d, ignore_errors=True)
    killed = sum(r["killed"] for r in results)
    return {"total": len(results), "killed": killed,
            "score": round(100 * killed / len(results), 2) if results else None,
            "mutants": results}


if __name__ == "__main__":
    mode = sys.argv[1]
    out = {"tests": mode_tests, "coverage": mode_coverage, "mutation": mode_mutation}[mode]()
    print(json.dumps(out))
