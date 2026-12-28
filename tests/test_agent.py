"""The rules of B0, B1 and B2."""
import pytest
from conftest import ScriptedModel

from testpilot import agent

TASK, ENTRY = "HumanEval_5", "intersperse"


def suite(mark):
    return f"from solution import *\n\ndef test_a():\n    assert True  # {mark}\n"


def test_b0_makes_one_call_and_never_runs_the_tests(fake_tools):
    model = ScriptedModel(f"```python\n{suite('BAD')}```")
    code, info = agent.run_b0(TASK, ENTRY, model)
    assert "BAD" in code
    assert (model.calls, info["tool_calls"], info["rounds"], fake_tools) == (1, 0, 0, [])


def test_b1_accepts_a_passing_suite(fake_tools):
    code, info = agent.run_b1(TASK, ENTRY, ScriptedModel(("submit_tests", suite("good"))))
    assert "good" in code
    assert (info["stop_reason"], info["rounds"], info["llm_calls"]) == ("accepted", 0, 1)


def test_b1_returns_the_failure_to_the_model_and_accepts_the_fix(fake_tools):
    model = ScriptedModel(("submit_tests", suite("BAD")), ("submit_tests", suite("fixed")))
    code, info = agent.run_b1(TASK, ENTRY, model)
    assert "fixed" in code
    assert (info["stop_reason"], info["rounds"]) == ("accepted", 1)
    assert "assert 1 == 2" in model.seen[-1].content


def test_b1_gets_no_coverage_information(fake_tools):
    model = ScriptedModel(("run_tests", suite("BAD")), ("submit_tests", suite("BAD")), ("submit_tests", suite("good")))
    agent.run_b1(TASK, ENTRY, model)
    assert "get_coverage" not in model.tools and "get_coverage" not in fake_tools
    assert not any("coverage" in str(m.content).lower() for m in model.seen)


def test_the_agent_is_never_offered_mutation_testing(fake_tools):
    for run in (agent.run_b1, agent.run_b2):
        model = ScriptedModel(("submit_tests", suite("good")))
        run(TASK, ENTRY, model)
        assert not any("mutation" in name for name in model.tools)


def test_submission_limit(fake_tools):
    model = ScriptedModel(*[("submit_tests", suite(f"BAD {i}")) for i in range(9)])
    code, info = agent.run_b1(TASK, ENTRY, model)
    assert info["rounds"] == agent.MAX_REVISIONS == 3
    assert info["stop_reason"] == "revision_limit"
    assert model.calls == 4 and "BAD 3" in code


def test_model_call_limit(fake_tools):
    model = ScriptedModel(("run_tests", suite("BAD")))
    _, info = agent.run_b1(TASK, ENTRY, model)
    assert info["llm_calls"] == agent.MAX_LLM_CALLS == 12
    assert info["stop_reason"] == "max_llm_calls"


def test_changes_before_submission_are_tool_calls_not_rejections(fake_tools):
    """Documents what the reported numbers mean."""
    model = ScriptedModel(("run_tests", suite("BAD")), ("run_tests", suite("good")), ("submit_tests", suite("good")))
    _, info = agent.run_b1(TASK, ENTRY, model)
    assert (info["rounds"], info["tool_calls"]) == (0, 3)


def test_b2_needs_full_coverage(fake_tools):
    model = ScriptedModel(("submit_tests", suite("cov=80 ")), ("submit_tests", suite("cov=100 ")))
    code, info = agent.run_b2(TASK, ENTRY, model)
    assert "cov=100" in code
    assert (info["stop_reason"], info["rounds"]) == ("accepted", 1)
    assert "80.0%" in model.seen[-1].content


def test_b2_stops_when_coverage_does_not_improve(fake_tools):
    model = ScriptedModel(("submit_tests", suite("cov=80 a")), ("submit_tests", suite("cov=80 b")))
    _, info = agent.run_b2(TASK, ENTRY, model)
    assert (info["stop_reason"], info["rounds"]) == ("no_improvement", 1)


def test_b2_does_not_accept_failing_tests_with_full_coverage(fake_tools):
    model = ScriptedModel(("submit_tests", suite("BAD cov=100 ")), ("submit_tests", suite("cov=100 ")))
    _, info = agent.run_b2(TASK, ENTRY, model)
    assert info["rounds"] == 1


def test_watching_the_agent_does_not_change_it(fake_tools):
    script = [("run_tests", suite("BAD")), ("submit_tests", suite("BAD")), ("submit_tests", suite("good"))]
    events = []
    a, info_a = agent.run_b1(TASK, ENTRY, ScriptedModel(*script))
    b, info_b = agent.run_b1(TASK, ENTRY, ScriptedModel(*script), on_event=events.append)
    same = ("rounds", "tool_calls", "llm_calls", "stop_reason", "input_tokens")
    assert a == b and [info_a[k] for k in same] == [info_b[k] for k in same]
    assert events


@pytest.mark.parametrize("text", ["```python\nX = 1\n```", "Here:\n```py\nX = 1\n```\nDone.", "X = 1"])
def test_code_is_taken_from_the_answer_and_gets_the_import(text):
    assert agent.extract_code(text) == "from solution import *\n\nX = 1\n"
