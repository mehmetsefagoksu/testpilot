"""Run the in-container runner (sandbox/runner.py) on a task + test suite.

Backends:
  docker (default) - isolated container: no network, limited CPU and memory.
  local            - runs the runner with the current Python. Only for
                     development/debugging; NOT isolated.
Select with the environment variable TESTPILOT_BACKEND=docker|local.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "sandbox" / "runner.py"
IMAGE = "testpilot-sandbox"
DOCKER_LIMITS = ["--network", "none", "--memory", "512m", "--cpus", "1", "--pids-limit", "256"]
OUTER_TIMEOUT = 900  # seconds; a full mutation run is many pytest runs


def run_in_sandbox(mode, solution_src, test_src, mutant_files=None, backend=None):
    backend = backend or os.environ.get("TESTPILOT_BACKEND", "docker")
    work = Path(tempfile.mkdtemp(prefix="tp_"))
    try:
        (work / "solution.py").write_text(solution_src)
        (work / "test_solution.py").write_text(test_src)
        if mutant_files is not None:
            (work / "mutants").mkdir()
            for f in mutant_files:
                shutil.copy(f, work / "mutants" / f.name)

        if backend == "docker":
            cmd = ["docker", "run", "--rm", *DOCKER_LIMITS,
                   "-v", f"{work}:/work:ro",
                   "-v", f"{RUNNER}:/opt/runner.py:ro",
                   IMAGE, "python", "/opt/runner.py", mode, "/work"]
        elif backend == "local":
            cmd = [sys.executable, str(RUNNER), mode, str(work)]
        else:
            raise ValueError(f"unknown backend {backend!r}")

        p = subprocess.run(cmd, capture_output=True, text=True, timeout=OUTER_TIMEOUT)
        lines = [l for l in p.stdout.strip().splitlines() if l.startswith("{")]
        if not lines:
            raise RuntimeError(f"sandbox failed (exit {p.returncode}):\n{p.stderr[-2000:]}")
        return json.loads(lines[-1])
    finally:
        shutil.rmtree(work, ignore_errors=True)
