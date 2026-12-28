"""Evaluate a final test suite. Identical for every configuration.

A suite is VALID if it runs and every test passes on the correct reference code.
Invalid suites get zero coverage and zero mutation credit in the comparison
(the raw values are kept too, for analysis).
"""
import time

from .tools import get_coverage, run_mutation, run_tests


def evaluate_suite(task, test_src, details=None):
    """`details`: optional dict that receives the raw tool results (used by the demo app)."""
    t0 = time.time()
    r = run_tests(task, test_src)
    valid = bool(r["all_passed"])
    c = get_coverage(task, test_src)
    m = run_mutation(task, test_src) if valid else None

    if details is not None:
        details.update(tests=r, coverage=c, mutation=m)

    line_raw = c.get("line_coverage") if c.get("ok") else 0.0
    branch_raw = c.get("branch_coverage") if c.get("ok") else 0.0
    return {
        "valid": valid,
        "tests_collected": r["collected"],
        "tests_passed": r["passed"],
        "tests_failed": r["failed"] + r["errors"],
        "tests_skipped": r.get("skipped", 0),
        "line_cov_raw": line_raw,
        "branch_cov_raw": branch_raw,
        "line_cov": line_raw if valid else 0.0,
        "branch_cov": branch_raw if valid else 0.0,
        "mutants_total": m["total"] if m else None,
        "mutants_killed": m["killed"] if m else None,
        "mutation_score": m["score"] if m else 0.0,
        "eval_seconds": round(time.time() - t0, 3),
    }
