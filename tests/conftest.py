"""Shared fixtures. No API key, no network and no Docker are needed: the model is scripted, and the
sandbox runner is executed locally on the harmless test files written in these tests."""
import os
import sys
from pathlib import Path

os.environ["TESTPILOT_BACKEND"] = "local"
os.environ["TESTPILOT_MODEL"] = "fake"
os.environ["TESTPILOT_TEMPERATURE"] = os.environ["TESTPILOT_THINKING"] = ""
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402
from langchain_core.messages import AIMessage  # noqa: E402

from testpilot import agent  # noqa: E402


class ScriptedModel:
    """Plays a fixed list of replies: ("tool name", code) or plain text. Repeats the last one."""

    def __init__(self, *replies):
        self.replies, self.calls, self.seen, self.tools = replies, 0, [], []

    def bind_tools(self, tools):
        self.tools = [t.name for t in tools]
        return self

    def invoke(self, messages):
        self.seen = list(messages)
        reply = self.replies[min(self.calls, len(self.replies) - 1)]
        self.calls += 1
        usage = {"input_tokens": 100, "output_tokens": 10, "total_tokens": 110}
        if isinstance(reply, str):
            return AIMessage(content=reply, usage_metadata=usage)
        name, code = reply
        call = {"name": name, "args": {"test_code": code} if code else {}, "id": f"call_{self.calls}"}
        return AIMessage(content="", tool_calls=[call], usage_metadata=usage)


@pytest.fixture
def fake_tools(monkeypatch):
    """Replace the sandbox tools. A suite containing BAD fails; `cov=NN` in it sets its coverage."""
    log = []

    def run_tests(task, code):
        log.append("run_tests")
        ok = "BAD" not in code
        return {"collected": 2, "passed": 2 if ok else 1, "failed": 0 if ok else 1, "errors": 0, "skipped": 0,
                "exit_code": 0 if ok else 1, "timed_out": False, "all_passed": ok, "output": "" if ok else "E  assert 1 == 2"}

    def get_coverage(task, code):
        log.append("get_coverage")
        c = float(code.split("cov=")[1].split()[0]) if "cov=" in code else 100.0
        return {"ok": True, "line_coverage": c, "branch_coverage": c, "missing_lines": [], "missing_branches": []}

    monkeypatch.setattr(agent, "run_tests", run_tests)
    monkeypatch.setattr(agent, "get_coverage", get_coverage)
    return log
