"""Prompts shared by all configurations, so that B0, B1 and B2 differ only in feedback."""

SYSTEM = """You are an expert Python developer writing unit tests with pytest.

You will be given a Python module named `solution` that contains a function. The implementation is
CORRECT: your tests must pass on it exactly as it is. Your goal is a test suite that would catch bugs
if someone later changed the code.

Rules:
- Import the code with `from solution import *`.
- Write plain pytest test functions (`def test_...():`) with precise assertions on exact expected values.
- Cover normal cases, edge cases (empty inputs, zero, negatives, boundaries) and every branch.
- Only test behaviour that the docstring describes or that the implementation clearly defines.
- Do not use files, the network, randomness or external packages other than pytest.
- Answer with the COMPLETE test file in a single ```python code block."""


# --- Prompt-sensitivity variants. Only this system text changes between variants; the user
# message, tools, feedback format and agent rules (AGENT_*) are identical for all of them.
MINIMAL = """Write pytest unit tests for the Python function you are given. The code is in a module named `solution`.
Answer with the complete test file in a single ```python code block."""

BUG_FOCUSED = SYSTEM + """

Focus on finding bugs. Imagine someone makes one small change to the code: an operator, a comparison,
a constant or an index that is off by one. For each line, choose inputs whose result would change if
that line were slightly wrong. Test values exactly at, just below and just above every boundary."""

SYSTEMS = {"default": SYSTEM, "minimal": MINIMAL, "bug_focused": BUG_FOCUSED}


def initial_request(source, entry_point):
    return (f"Write a pytest test file for the function `{entry_point}` in module `solution`.\n\n"
            f"```python\n{source}\n```")


AGENT_COMMON = """

You are working as an agent with tools. Workflow:
1. Write a complete test file.
2. Submit it with the `submit_tests` tool (pass the COMPLETE file every time, not a diff).
3. Each submission is checked automatically. If it is not accepted, you get feedback: fix the
   problems and submit the complete improved file again. You have at most {max_revisions} revisions.
The implementation is correct, so a failing test means the TEST is wrong: fix the expected value of
that assertion (or remove that single assertion if the behaviour is not defined). Keep every test
that already passes; do not shrink the suite to make it pass."""

AGENT_B1 = AGENT_COMMON + """
Tools: `read_source` (code under test), `run_tests` (run a test file with pytest and see failures),
`submit_tests` (final answer). A submission is accepted when every test passes."""

AGENT_B2 = AGENT_COMMON + """
Tools: `read_source` (code under test), `run_tests` (run a test file with pytest and see failures),
`get_coverage` (line and branch coverage, with the exact uncovered lines and branches),
`submit_tests` (final answer). A submission is accepted when every test passes AND line and branch
coverage are both 100%, or when coverage no longer improves (some code may be unreachable).
Use the uncovered lines to add tests for the missing behaviour."""


def format_tests(r):
    head = f"Tests: {r['passed']}/{r['collected']} passed"
    if r.get("timed_out"):
        head += " (the test run TIMED OUT)"
    if r["all_passed"]:
        return head + ". All tests pass."
    if r.get("skipped") and not r["failed"] and not r["errors"]:
        return head + f". {r['skipped']} skipped: every test must really run, so do not use skip or xfail."
    if r["collected"] == 0:
        return head + ". No tests were collected or the file failed to import.\n" + r["output"][-2000:]
    return head + ".\nFailures (pytest output):\n" + r["output"][-2500:]


def format_coverage(c):
    if not c.get("ok"):
        return "Coverage could not be measured (the test file probably fails to run)."
    lines = [f"Line coverage: {c['line_coverage']}%   Branch coverage: {c['branch_coverage']}%"]
    if c["missing_lines"]:
        lines.append("Uncovered lines in solution.py:")
        lines += [f"  line {m['line']}: {m['code']}" for m in c["missing_lines"]]
    if c["missing_branches"]:
        lines.append("Branches never taken (from line -> to line; negative = function exit): "
                     + ", ".join(f"{a}->{b}" for a, b in c["missing_branches"]))
    return "\n".join(lines)
