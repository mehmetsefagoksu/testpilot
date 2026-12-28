"""TestPilot MCP server: the project's tools for any MCP client (Claude Desktop, an IDE, ...).

    python app/mcp_server.py          # speaks MCP over stdio; normally started by the client

It only wraps the existing tools (testpilot/tools.py). The client's own model writes the tests; this
server runs them in the same Docker sandbox as the experiment. The experiments did NOT use this
server: the agent calls the tools directly.
"""
import functools
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
# Desktop apps start servers with a short PATH that often misses the docker command.
os.environ["PATH"] = os.pathsep.join([os.environ.get("PATH", ""), "/usr/local/bin", "/opt/homebrew/bin",
                                      str(Path.home() / ".docker" / "bin")])

import anyio  # noqa: E402
from mcp.server.fastmcp import FastMCP  # noqa: E402

from app import engine  # noqa: E402
from testpilot import prompts, tools  # noqa: E402
from testpilot.agent import extract_code  # noqa: E402

mcp = FastMCP("testpilot")
DATASET = {t["entry_point"]: t["dir"] for t in tools.list_tasks()}


class UserError(Exception):
    """A problem the client can fix; its text is returned as the tool result."""


def tool(fn):
    """Register `fn` as an MCP tool that runs in a thread and returns problems as readable text."""
    def safe(kwargs):
        try:
            return fn(**kwargs)
        except UserError as e:
            return f"Error: {e}"
        except Exception as e:  # noqa: BLE001 - the client should see what went wrong
            return f"Error: {type(e).__name__}: {str(e)[:600]}"

    @functools.wraps(fn)
    async def wrapper(**kwargs):
        return await anyio.to_thread.run_sync(safe, kwargs)
    mcp.tool()(wrapper)
    return fn


def check_ready(source_code):
    try:
        names = engine.functions_in(source_code)
    except SyntaxError as e:
        raise UserError(f"source_code is not valid Python (line {e.lineno}: {e.msg}).") from e
    if not names:
        raise UserError("source_code must contain at least one top-level function.")
    if not engine.docker_ready():
        raise UserError("the sandbox is not available. Start Docker Desktop; if the image is missing, run: "
                        "docker build -t testpilot-sandbox sandbox/")


def dataset_task(source_code):
    """The experiment task with exactly this source, if any (it has a fixed, checked mutant set)."""
    return next((d for d in DATASET.values() if tools.read_source(d).strip() == source_code.strip()), None)


def in_sandbox(mode, source_code, test_code):
    check_ready(source_code)
    return tools.run_in_sandbox(mode, source_code, extract_code(test_code))


@tool
def read_source(function_name: str = "") -> str:
    """Return the source code of one of the 30 benchmark functions of the TestPilot experiment.
    Call it without a name to list the available functions. Not needed for the user's own code."""
    if not function_name:
        return "Available functions: " + ", ".join(sorted(DATASET))
    if function_name not in DATASET:
        raise UserError(f"unknown function {function_name!r}. Available: " + ", ".join(sorted(DATASET)))
    return tools.read_source(DATASET[function_name])


@tool
def run_tests(source_code: str, test_code: str) -> str:
    """Run a pytest file against Python code in an isolated Docker sandbox and report passes and failures.

    source_code: complete Python module with the function under test (standard library only).
    test_code: complete pytest file. The code under test is the module `solution`, so start with
    `from solution import *`.
    """
    return prompts.format_tests(in_sandbox("tests", source_code, test_code))


@tool
def get_coverage(source_code: str, test_code: str) -> str:
    """Measure line and branch coverage of a pytest file and list the uncovered lines and branches.
    Same arguments as run_tests. Full coverage does not prove that the tests catch bugs: see run_mutation."""
    c = in_sandbox("coverage", source_code, test_code)
    note = "" if c.get("tests_exit_code") == 0 else "\nWarning: some tests fail; use run_tests to see them."
    return prompts.format_coverage(c) + note


@tool
def run_mutation(source_code: str, test_code: str) -> str:
    """Measure how many small injected bugs (mutants) a pytest file catches, and list the missed ones.
    Same arguments as run_tests. All tests must pass on the original code. Can take a minute or more."""
    r = in_sandbox("tests", source_code, test_code)
    if not r["all_passed"]:
        raise UserError("the tests must pass on the original code first.\n" + prompts.format_tests(r))
    task = dataset_task(source_code)
    custom = task is None
    task = task or engine.register_custom(source_code)
    m = tools.run_mutation(task, extract_code(test_code))
    if not m["total"]:
        return "No mutants could be created for this code, so there is no mutation score."
    index = engine.mutant_index(task)
    missed = [index[x["id"]] for x in m["mutants"] if not x["killed"]]
    out = [f"Mutation score: {m['score']}% ({m['killed']} of {m['total']} injected bugs caught)"]
    if missed:
        out.append("Missed bugs:")
        out += [f"  line {b['line']}: `{b['before']}` -> `{b['after']}`" for b in missed]
        if custom:
            out.append("Note: a missed change may be equivalent (it never changes the result), so 100% is not always possible.")
    return "\n".join(out)


if __name__ == "__main__":
    mcp.run(transport="stdio")
