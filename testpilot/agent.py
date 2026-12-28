"""Test generation configurations.

  B0 - single attempt, no feedback
  B1 - agent loop with pytest execution feedback
  B2 - agent loop with execution + coverage feedback

B1 and B2 use real tool calling. The model must deliver its suite through the
`submit_tests` tool. Every submission is checked by the controller:
  B1 accepts when all tests pass;
  B2 accepts when all tests pass AND line + branch coverage are 100%, or when
     coverage did not improve over the previous passing submission
     ("no further improvement", e.g. unreachable code).
A rejected submission returns feedback and costs one revision round. After
MAX_REVISIONS rejections the next submission is accepted as final. Both
configurations have exactly the same budget.

Every configuration returns (test_source, info) where info holds usage and
timing. Evaluation of the final suite happens separately (evaluate.py), the
same way for every configuration.

`on_event(dict)` is an optional observer (the demo app shows these events live).
It only reports what happens; it never changes the agent's behaviour.
"""
import re
import time

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

from . import prompts
from .llm import Usage, get_model, invoke
from .tools import get_coverage, read_source, run_tests

CODE_BLOCK = re.compile(r"```(?:python|py)?\s*\n(.*?)```", re.DOTALL)


def extract_code(text):
    """Take the last python code block from the model's answer (or the raw text)."""
    if isinstance(text, list):  # some providers return content blocks
        text = "".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in text)
    blocks = CODE_BLOCK.findall(text)
    code = (blocks[-1] if blocks else text).strip() + "\n"
    if "from solution import" not in code and "import solution" not in code:
        code = "from solution import *\n\n" + code
    return code


def _emitter(on_event):
    return (lambda **e: on_event(e)) if on_event else (lambda **e: None)


def run_b0(task, entry_point, model=None, prompt="default", on_event=None):
    emit = _emitter(on_event)
    model = model or get_model()
    usage = Usage()
    t0 = time.time()
    source = read_source(task)
    messages = [SystemMessage(prompts.SYSTEMS[prompt]),
                HumanMessage(prompts.initial_request(source, entry_point))]
    emit(type="model", call=1)
    resp = invoke(model, messages, usage, lambda s: emit(type="wait", seconds=s))
    test_src = extract_code(resp.content)
    emit(type="draft", code=test_src)
    info = {"rounds": 0, "tool_calls": 0,
            "gen_seconds": round(time.time() - t0 - usage.wait_seconds, 3), **usage.as_dict()}
    return test_src, info


MAX_REVISIONS = 3     # rejected submissions allowed (from the Phase 1 proposal)
MAX_LLM_CALLS = 12    # hard safety cap on model calls per task (same for B1 and B2)


def _make_tools(task, mode, log, emit):
    @tool
    def read_source_tool() -> str:
        """Return the source code of solution.py, the module under test."""
        return read_source(task)
    read_source_tool.name = "read_source"

    @tool
    def run_tests_tool(test_code: str) -> str:
        """Run a complete pytest test file against solution.py and report passes and failures."""
        log["tool_calls"] += 1
        code = extract_code(test_code)
        r = run_tests(task, code)
        emit(type="run_tests", code=code, tests=r)
        return prompts.format_tests(r)
    run_tests_tool.name = "run_tests"

    @tool
    def get_coverage_tool(test_code: str) -> str:
        """Run a complete pytest test file and report line/branch coverage of solution.py,
        including the exact uncovered lines and branches."""
        log["tool_calls"] += 1
        code = extract_code(test_code)
        c = get_coverage(task, code)
        emit(type="get_coverage", code=code, coverage=c)
        return prompts.format_coverage(c)
    get_coverage_tool.name = "get_coverage"

    @tool
    def submit_tests(test_code: str) -> str:
        """Submit the COMPLETE test file as your answer. It is checked automatically."""
        return "(handled by controller)"

    tools = [read_source_tool, run_tests_tool]
    if mode == "B2":
        tools.append(get_coverage_tool)
    tools.append(submit_tests)
    return tools


def _check_submission(task, mode, test_src, state, seen=None):
    """Controller check of a submission. Returns (accepted, reason, feedback_text).

    `state` remembers the coverage of the previous passing submission (B2 only).
    `seen` optionally receives the raw results (for the observer).
    """
    seen = {} if seen is None else seen
    r = seen["tests"] = run_tests(task, test_src)
    fb = [prompts.format_tests(r)]
    if mode == "B1" or not r["all_passed"]:
        return r["all_passed"], "accepted", "\n".join(fb)
    c = seen["coverage"] = get_coverage(task, test_src)
    fb.append(prompts.format_coverage(c))
    cov = (c["line_coverage"], c["branch_coverage"]) if c.get("ok") else (0, 0)
    if cov == (100, 100):
        return True, "accepted", "\n".join(fb)
    prev = state.get("prev_cov")
    state["prev_cov"] = cov
    if prev is not None and cov[0] <= prev[0] and cov[1] <= prev[1]:
        return True, "no_improvement", "\n".join(fb)
    return False, None, "\n".join(fb)


def run_agent(task, entry_point, mode, model=None, prompt="default", on_event=None):
    emit = _emitter(on_event)
    model = model or get_model()
    usage = Usage()
    log = {"tool_calls": 0}
    t0 = time.time()
    tools = _make_tools(task, mode, log, emit)
    by_name = {t.name: t for t in tools}
    bound = model.bind_tools(tools)
    system = prompts.SYSTEMS[prompt] + (prompts.AGENT_B1 if mode == "B1" else prompts.AGENT_B2).format(
        max_revisions=MAX_REVISIONS)
    messages = [SystemMessage(system),
                HumanMessage(prompts.initial_request(read_source(task), entry_point))]

    rejections, final, last_code, stop = 0, None, None, "max_llm_calls"
    state = {}
    while usage.llm_calls < MAX_LLM_CALLS and final is None:
        emit(type="model", call=usage.llm_calls + 1)
        resp = invoke(bound, messages, usage, lambda s: emit(type="wait", seconds=s))
        messages.append(resp)
        calls = getattr(resp, "tool_calls", None) or []

        if not calls:  # plain-text answer: treat a code block in it as a submission
            if "```" not in str(resp.content):
                messages.append(HumanMessage("Please submit your complete test file with the submit_tests tool."))
                continue
            calls = [{"name": "submit_tests", "args": {"test_code": str(resp.content)}, "id": None}]

        for call in calls:
            name, args = call["name"], call.get("args", {}) or {}
            if name == "submit_tests":
                code = extract_code(args.get("test_code", ""))
                last_code = code
                if final is not None:
                    content = "Already accepted."
                elif rejections >= MAX_REVISIONS:
                    final, stop = code, "revision_limit"
                    content = "Accepted (revision limit reached)."
                    emit(type="submit", code=code, accepted=True, reason=stop, rejections=rejections)
                else:
                    log["tool_calls"] += 1
                    seen = {}
                    ok, reason, fb = _check_submission(task, mode, code, state, seen)
                    if ok:
                        final, stop = code, reason
                        content = "Accepted.\n" + fb
                    else:
                        rejections += 1
                        left = MAX_REVISIONS - rejections
                        content = (f"Not accepted. Revisions left: {left}.\n{fb}\n"
                                   + ("Fix the problems and submit the complete file again."
                                      if left else "Your next submission will be final."))
                    emit(type="submit", code=code, accepted=bool(ok), reason=reason, rejections=rejections, **seen)
            elif name in by_name:
                try:
                    content = by_name[name].invoke(args)
                except Exception as e:
                    content = f"Tool error: {type(e).__name__}: {e}"
            else:
                content = f"Unknown tool {name!r}."
            if call.get("id"):
                messages.append(ToolMessage(content=str(content), tool_call_id=call["id"]))
            elif final is None:
                messages.append(HumanMessage(content=str(content)))

    if final is None:  # call budget exhausted: use the last submitted suite (if any)
        final = last_code or "from solution import *\n"
    info = {"rounds": rejections, "tool_calls": log["tool_calls"], "stop_reason": stop,
            "gen_seconds": round(time.time() - t0 - usage.wait_seconds, 3), **usage.as_dict()}
    return final, info


def run_b1(task, entry_point, model=None, prompt="default", on_event=None):
    return run_agent(task, entry_point, "B1", model, prompt, on_event)


def run_b2(task, entry_point, model=None, prompt="default", on_event=None):
    return run_agent(task, entry_point, "B2", model, prompt, on_event)


CONFIGS = {"B0": run_b0, "B1": run_b1, "B2": run_b2}
