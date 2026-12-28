"""What the demo shows: turns the recorded events of a lane into one HTML card. No Streamlit code here.

`lane_state(events)` reads events only, so a live run and a replay always look the same.
"""
import ast
import difflib
import html
import re

LANES = {"B0": ("Single attempt", "Writes the tests once and never runs them", "#257de0"),
         "B1": ("Execution feedback", "Runs its tests, sees failures, fixes them", "#f47230"),
         "B2": ("Coverage feedback", "Same as B1, and also sees uncovered lines", "#00b894")}
MAX_ROWS = 6

CSS = """<style>
.block-container {padding: .9rem 2rem 3rem !important; max-width: 1500px !important}
[data-testid="stHeader"] {display: none}
[data-testid="stButtonGroup"] button {min-height: 40px}
.tp {--ink:#1b2430; --mute:#55606e; --line:#dfe4ea; --soft:#f4f6f9; --good:#1b7a48; --goodbg:#e7f5ec; --bad:#b92f2f; --badbg:#fdecec;
     color: var(--ink); font-size: 17px; line-height: 1.4}
.tp * {box-sizing: border-box}
.tp code, .tp .mono {font-family: "Source Code Pro", ui-monospace, Menlo, monospace; font-size: 15px; background: none; color: inherit; padding: 0}
.tp-top {display: flex; align-items: center; gap: 16px; padding: 0 2px 2px; flex-wrap: wrap}
.tp-top b {font-size: 28px; letter-spacing: -.01em} .tp-top span {color: var(--mute); font-size: 18px}
.tp-top i {margin-left: auto; font-style: normal; font-size: 16px; font-weight: 600; background: #1b2430; color: #fff; border-radius: 99px; padding: 4px 14px}
.tp-lanes {display: grid; gap: 20px; align-items: stretch}
.tp-lane {border: 1px solid var(--line); border-radius: 14px; padding: 15px 18px; display: flex; flex-direction: column; gap: 11px; background: #fff; min-width: 0}
.tp-head {display: flex; align-items: center; gap: 14px}
.tp-chip {width: 50px; height: 50px; border-radius: 50%; background: var(--c); color: var(--ink); font-weight: 700; font-size: 20px; display: grid; place-items: center; flex: none}
.tp-head b {font-size: 22px; line-height: 1.2; display: block} .tp-head small {color: var(--mute); font-size: 16px}
.tp-now {margin-left: auto; text-align: right; color: var(--mute); font-size: 16px; white-space: nowrap; font-variant-numeric: tabular-nums}
.tp-dot {display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: var(--c); margin-right: 8px; animation: tp-pulse 1s ease-in-out infinite}
@keyframes tp-pulse {50% {opacity: .25}}
@media (prefers-reduced-motion: reduce) {.tp-dot {animation: none}}
.tp-trail {display: flex; flex-wrap: wrap; gap: 6px 8px; align-items: center; font-size: 16px; min-height: 34px}
.tp-trail span {background: var(--soft); border-radius: 7px; padding: 4px 10px; white-space: nowrap}
.tp-trail span.good {background: var(--goodbg); color: var(--good); font-weight: 600}
.tp-trail span.bad {background: var(--badbg); color: var(--bad); font-weight: 600}
.tp-trail em {color: #8a929c; font-style: normal}
.tp-tests {display: flex; flex-direction: column; border-top: 1px solid var(--line)}
.tp-row {border-bottom: 1px solid var(--line); padding: 7px 4px; display: grid; grid-template-columns: 26px minmax(0,1fr) auto; gap: 0 10px; align-items: baseline}
.tp-row .name {overflow: hidden; text-overflow: ellipsis; white-space: nowrap}
.tp-row .tag {font-size: 15px; font-weight: 600; color: var(--mute)}
.tp-row .mark {font-weight: 700; text-align: center; color: #8a929c}
.tp-row.pass .mark {color: var(--good)}
.tp-row.fail {background: var(--badbg)} .tp-row.fail .mark, .tp-row.fail .tag {color: var(--bad)}
.tp-row.fixed {background: var(--goodbg)} .tp-row.fixed .mark, .tp-row.fixed .tag {color: var(--good)}
.tp-more {grid-column: 2 / 4; padding: 3px 0 4px; overflow-wrap: anywhere; white-space: pre-wrap}
.tp-more .old {color: var(--bad)} .tp-more .new {color: var(--good)}
.tp-more div {font-family: "Source Code Pro", ui-monospace, Menlo, monospace; font-size: 15px}
.tp-rest {padding: 8px 4px; color: var(--mute); font-size: 16px}
.tp-empty {color: var(--mute); padding: 18px 4px}
.tp-result {margin-top: auto; border-radius: 10px; padding: 14px 18px; display: grid; grid-template-columns: auto minmax(0,1fr); gap: 2px 20px; align-items: center}
.tp-result.good {background: var(--goodbg)} .tp-result.bad {background: var(--badbg)}
.tp-result .big {font-size: 52px; font-weight: 700; line-height: 1; font-variant-numeric: tabular-nums}
.tp-result.good .big, .tp-result.good b {color: var(--good)} .tp-result.bad .big, .tp-result.bad b {color: var(--bad)}
.tp-result b {font-size: 20px}
.tp-bugs {display: flex; flex-wrap: wrap; gap: 4px; margin-top: 7px}
.tp-bugs i {width: 13px; height: 13px; border-radius: 3px; background: var(--good)}
.tp-bugs i.miss {background: #fff; border: 2px solid var(--bad)}
.tp-foot {color: var(--mute); font-size: 16px; font-variant-numeric: tabular-nums; display: flex; flex-wrap: wrap; gap: 2px 20px}
.tp-sum {margin-bottom: 14px; border-radius: 12px; background: var(--soft); padding: 11px 20px; font-size: 21px; font-weight: 600; line-height: 1.35}
.tp-sum small {display: block; color: var(--mute); font-size: 16px; font-weight: 400}
.tp-sum.end {background: #1b2430; color: #fff} .tp-sum.end small {color: #c9d2dc}
.tp-err {background: var(--badbg); color: var(--bad); border-radius: 10px; padding: 12px 16px; overflow-wrap: anywhere}
.tp-plan {display: flex; flex-direction: column; gap: 18px; padding-top: 4px}
@media (max-width: 900px) {.tp-lanes {grid-template-columns: minmax(0,1fr) !important}}
</style>"""

esc = html.escape


def plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


# ------------------------------------------------------------------ reading test files and pytest output
def test_functions(code):
    """{test name: its source}, in file order. Empty if the file is not valid Python."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {}
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test"):
            out[node.name] = ast.get_source_segment(code, node)
        elif isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            for f in node.body:
                if isinstance(f, ast.FunctionDef) and f.name.startswith("test"):
                    out[f"{node.name}.{f.name}"] = ast.get_source_segment(code, f)
    return out


def failures(output):
    """{test name: (source line, what pytest saw)} from pytest's short output."""
    found, name, prev, line = {}, None, "", ""
    for l in output.splitlines():
        head = re.match(r"^_{2,} (?:ERROR at \w+ of )?(.+?) _{2,}$", l)
        failed = re.match(r"^(?:FAILED|ERROR) test_solution\.py::(\S+)", l)
        if head:
            name = head[1].split("[")[0]
        elif failed:
            found.setdefault(failed[1].split("[")[0].replace("::", "."), ("", ""))
        elif l.startswith("E ") and name and not prev.startswith("E "):
            line = prev.strip() if prev.startswith("    ") else ""
            if not found.get(name, ("", ""))[1]:
                found[name] = (line, l[1:].strip())
        prev = l
    return found


def changed_lines(old, new):
    diff = [l for l in difflib.unified_diff((old or "").splitlines(), new.splitlines(), lineterm="", n=0)
            if not l.startswith(("---", "+++", "@@")) and l[1:].strip()]
    return [(l[0], l[1:].strip()) for l in diff]


# ------------------------------------------------------------------ events -> state
def lane_state(events):
    s = {"code": None, "tests": {}, "status": {}, "why": {}, "broken": {}, "trail": [], "done": None, "error": None,
         "now": "Starting", "import_error": "", "fixed": 0, "ran": False}

    def results(r_ok, output):
        bad = failures(output)
        s["why"], s["import_error"], s["ran"] = bad, "", True
        broken_file = not r_ok and not any(n in bad for n in s["tests"])  # nothing ran: syntax or import error
        if broken_file:
            why = [w for w in bad.values() if w[1]]
            errors = [l[2:].strip() for l in output.splitlines() if l.startswith("E ")]
            s["import_error"] = errors[-1] if errors else (why[0][1] if why else "No test could be run.")
        for n in s["tests"]:
            if r_ok:
                s["status"][n] = "pass"
            elif broken_file:
                s["status"][n] = "wait"
            else:
                s["status"][n] = "fail" if n in bad else "pass"
            if s["status"][n] == "fail":
                s["broken"].setdefault(n, s["tests"][n])

    for e in events:
        kind, code = e["type"], e.get("code")
        if code is not None and code.strip() != (s["code"] or "").strip():
            new = test_functions(code)
            if s["code"] is None:
                s["trail"].append((f"Wrote {plural(len(new), 'test')}", ""))
            else:
                n = len({k for k in new if new[k] != s["tests"].get(k)} | (set(s["tests"]) - set(new)))
                s["trail"].append((f"Changed {plural(n, 'test')}" if n else "Changed the file", ""))
            s["status"] = {k: s["status"].get(k, "wait") if new[k] == s["tests"].get(k) else "wait" for k in new}
            s["code"], s["tests"], s["why"], s["import_error"] = code, new, {}, ""
        if kind == "model":
            s["now"] = "Writing tests" if s["code"] is None else "Working on it"
        elif kind == "wait":
            s["now"] = f"API limit, retrying in {e['seconds']} s"
        elif kind == "draft":
            s["trail"].append(("Handed in, not run", ""))
        elif kind == "run_tests":
            r = e["tests"]
            results(r["all_passed"], r["output"])
            s["trail"].append((f"Ran: {r['passed']}/{r['collected']} pass", "good" if r["all_passed"] else "bad"))
        elif kind == "get_coverage":
            c = e["coverage"]
            s["trail"].append((f"Coverage: {c['line_coverage']:.0f}% lines" if c.get("ok") else "Coverage: not measurable", ""))
        elif kind == "submit":
            if e.get("tests"):
                results(e["tests"]["all_passed"], e["tests"]["output"])
            if e["accepted"]:
                s["trail"].append(("Submitted" if e.get("reason") != "revision_limit" else "Taken as final", ""))
            else:
                s["trail"].append(("Submission rejected", "bad"))
        elif kind == "evaluating":
            s["now"] = "Scoring with injected bugs"
        elif kind == "error":
            s["error"], s["now"] = e["message"], ""
        elif kind == "done":
            ev = e["eval"]
            if s["code"] is None or s["code"].strip() != e["suite"].strip():
                s["code"], s["tests"] = e["suite"], test_functions(e["suite"])
                s["status"] = {k: "wait" for k in s["tests"]}
            if not s["ran"]:  # B0: the only test run is our own final check
                s["trail"].append((f"Our final check: {ev['tests_passed']}/{ev['tests_collected']} pass", "good" if ev["valid"] else "bad"))
            results(ev["valid"], e["output"])
            s["done"], s["now"] = e, ""
    # A test that failed earlier and passes now was repaired by the model.
    s["repaired"] = {n for n, old in s["broken"].items() if s["status"].get(n) == "pass" and s["tests"].get(n) != old}
    return s


# ------------------------------------------------------------------ state -> HTML
def _row(s, n):
    state, more, tag = s["status"].get(n, "wait"), "", ""
    if n in s["repaired"]:
        state, tag = "fixed", "fixed"
        lines = changed_lines(s["broken"][n], s["tests"][n])
        more = "".join(f'<div class="{"old" if sign == "-" else "new"}">{"−" if sign == "-" else "+"} {esc(t)}</div>'
                       for sign, t in lines[:6])
        if len(lines) > 6:
            more += f"<div>{plural(len(lines) - 6, 'more changed line')}</div>"
    elif state == "fail":
        line, seen = s["why"].get(n, ("", ""))
        tag = "wrong" if seen.startswith(("assert", "AssertionError", "Failed: DID NOT RAISE")) else "fails"
        more = (f"<div>{esc(line)}</div>" if line else "") + (f'<div class="old">pytest: {esc(seen[:220])}</div>' if seen else "")
    elif state == "wait":
        tag = "not run"
    mark = {"pass": "✓", "fixed": "✓", "fail": "✗", "wait": "○"}[state]
    return (f'<div class="tp-row {state}"><span class="mark">{mark}</span><code class="name">{esc(n)}</code>'
            f'<span class="tag">{tag}</span>{f"""<div class="tp-more">{more}</div>""" if more else ""}</div>')


def _tests(s):
    if s["code"] is None:
        return '<div class="tp-tests"><div class="tp-empty">The tests appear here as soon as the model has written them.</div></div>'
    names = list(s["tests"])
    important = [n for n in names if s["status"].get(n) == "fail" or n in s["repaired"]]
    room = max(MAX_ROWS - len(important), 2)
    plain = [n for n in names if n not in important][:room]
    show = [n for n in names if n in important[:MAX_ROWS] or n in plain]
    hidden = [n for n in names if n not in show]
    out = "".join(_row(s, n) for n in show)
    if hidden:
        kinds = [(sum(s["status"].get(n) == k for n in hidden), w) for k, w in (("pass", "pass"), ("fail", "fail"), ("wait", "not run"))]
        out += f'<div class="tp-rest">{plural(len(hidden), "more test")}: {", ".join(f"{c} {w}" for c, w in kinds if c)}</div>'
    if s["import_error"]:
        out += f'<div class="tp-err"><code>{esc(s["import_error"])}</code></div>'
    return f'<div class="tp-tests">{out}</div>'


def _result(s):
    ev = s["done"]["eval"]
    if not ev["valid"]:
        n = 0 if s["import_error"] else ev["tests_failed"]
        why = f"{plural(n, 'test')} {'fails' if n == 1 else 'fail'} on correct code" if n else "The file does not run"
        return (f'<div class="tp-result bad"><div class="big">0%</div><div><b>Invalid test file</b><br>{why}, '
                'so the file is unusable and scores 0.</div></div>')
    if not ev["mutants_total"]:
        return ('<div class="tp-result good"><div class="big">✓</div><div><b>Valid test file</b><br>'
                'No injected bugs could be created for this code.</div></div>')
    k, t = ev["mutants_killed"], ev["mutants_total"]
    cells = "<i></i>" * k + '<i class="miss"></i>' * (t - k)
    return (f'<div class="tp-result good"><div class="big">{ev["mutation_score"]:.0f}%</div><div><b>Valid test file</b><br>'
            f'{k} of {t} injected bugs caught<div class="tp-bugs" role="img" aria-label="{k} of {t} caught">{cells}</div></div></div>')


def _lane(cfg, s, elapsed):
    name, text, color = LANES[cfg]
    now = ""
    if s["now"]:
        now = f'<div class="tp-now"><span class="tp-dot"></span>{esc(s["now"])}<br>{elapsed:.0f} s</div>'
    trail = "<em>→</em>".join(f'<span class="{k}">{esc(t)}</span>' for t, k in s["trail"])
    end = ""
    if s["error"]:
        end = f'<div class="tp-err"><b>This run stopped.</b><br>{esc(s["error"])}</div>'
    elif s["done"]:
        i, ev = s["done"]["info"], s["done"]["eval"]
        cov = f"<span>Line coverage {ev['line_cov']:.0f}%</span>" if ev["valid"] else ""
        end = _result(s) + (f'<div class="tp-foot"><span>{i["gen_seconds"]:.1f} s</span><span>{plural(i["llm_calls"], "model call")}</span>'
                            f'<span>${i["cost_usd"]:.4f}</span>{cov}</div>')
    return (f'<div class="tp-lane" style="--c:{color}"><div class="tp-head"><div class="tp-chip">{cfg}</div>'
            f'<div><b>{name}</b><small>{text}</small></div>{now}</div><div class="tp-trail">{trail}</div>{_tests(s)}{end}</div>')


def _outcome(cfg, s):
    ev = s["done"]["eval"]
    if not ev["valid"]:
        n = 0 if s["import_error"] else ev["tests_failed"]
        return f"{cfg} handed in {plural(n, 'wrong test')}" if n else f"{cfg} handed in a file that does not run"
    fixed = f"fixed {plural(len(s['repaired']), 'wrong test')} and " if s["repaired"] else ""
    if not ev["mutants_total"]:
        return f"{cfg} {fixed}handed in a valid file"
    return f"{cfg} {fixed}caught {ev['mutants_killed']} of {ev['mutants_total']} bugs"


def _summary(states, model):
    if len(states) < 2:
        return ""
    if not all(s["done"] for s in states.values()):
        return ('<div class="tp-sum">Same model, same function, different feedback'
                '<small>A test is wrong if it fails on this code, because the code is correct.</small></div>')
    text = ". ".join(_outcome(c, s) for c, s in states.items()) + "."
    note = "This is one example. The study has 90 runs per setup and model."
    b0 = states.get("B0")
    if b0 and b0["done"]["eval"]["valid"]:
        bad = {"Gemini 3.5 Flash-Lite": 21, "DeepSeek Flash": 31}.get(model)
        if bad:
            note = f"B0's file is valid this time. In the study, {bad} of its 90 files with {model} were invalid."
    return f'<div class="tp-sum end">{esc(text)}<small>{esc(note)}</small></div>'


def top(label=""):
    tag = f"<i>{esc(label)}</i>" if label else ""
    return ('<div class="tp tp-top"><b>TestPilot</b><span>An LLM agent that writes unit tests, runs them and fixes its own mistakes</span>'
            f'{tag}</div>')


def plan(lanes):
    items = "".join(f'<div class="tp-head"><div class="tp-chip" style="background:{LANES[c][2]}">{c}</div>'
                    f'<div><b>{LANES[c][0]}</b><small>{LANES[c][1]}</small></div></div>' for c in lanes)
    return (f'<div class="tp tp-plan">{items}<div>We score each test file by the share of small injected bugs it catches. '
            'A file with a wrong test scores 0.</div></div>')


def stage(lanes, elapsed=None, model=""):
    """`lanes`: {"B0": [events], ...}. `elapsed`: {"B0": seconds} for lanes that are still running."""
    states = {c: lane_state(es) for c, es in lanes.items()}
    cards = "".join(_lane(c, s, (elapsed or {}).get(c, 0)) for c, s in states.items())
    return (f'<div class="tp">{_summary(states, model)}'
            f'<div class="tp-lanes" style="grid-template-columns: repeat({len(lanes)}, minmax(0, 1fr))">{cards}</div></div>')
