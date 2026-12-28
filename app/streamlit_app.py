"""TestPilot demo.   Start with:  streamlit run app/streamlit_app.py

Watch the agent write, run and fix unit tests, next to the single-attempt baseline.
Every finished live run is recorded and can be replayed without the network, Docker or an API key.
"""
import queue
import sys
import threading
import time
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine  # noqa: E402
import view  # noqa: E402
from testpilot.tools import list_tasks, read_source  # noqa: E402

st.set_page_config(page_title="TestPilot", page_icon="🧪", layout="wide", initial_sidebar_state="collapsed")
st.html(view.CSS)
VIEWS = {"B0 vs B1": ["B0", "B1"], "B0 vs B1 vs B2": ["B0", "B1", "B2"], "B1 only": ["B1"], "B2 only": ["B2"]}
OWN, PASTE = "shipping_fee (our own function, not in HumanEval)", "Paste or upload my own code"


# ------------------------------------------------------------------ running and replaying
def run_live(lanes, task, entry_point, model, place):
    q, store = queue.Queue(), {c: [] for c in lanes}
    for cfg in lanes:
        threading.Thread(target=engine.run_lane, args=(cfg, task, entry_point, lambda e, c=cfg: q.put((c, e))),
                         daemon=True).start()
    running, t0 = set(lanes), time.time()
    place.html(view.stage(store, model=model))
    while running:
        try:
            cfg, e = q.get(timeout=1)
            store[cfg].append(e)
            if e["type"] in ("done", "error"):
                running.discard(cfg)
        except queue.Empty:
            pass  # redraw once a second, so the clock keeps moving
        place.html(view.stage(store, {c: time.time() - t0 for c in running}, model))
    return store


def replay(lanes, speed, model, place):
    events = sorted(((e["t"], c, e) for c, es in lanes.items() for e in es), key=lambda x: x[0])
    shown, clock = {c: [] for c in lanes}, 0.0
    place.html(view.stage(shown, model=model))
    for t, c, e in events:
        while clock < t:
            step = min(1.0, t - clock)
            time.sleep(step / speed)
            clock += step
            place.html(view.stage(shown, {k: clock for k in lanes}, model))
        shown[c].append(e)
        place.html(view.stage(shown, {k: clock for k in lanes}, model))


def details(place, lanes, source=None):
    """Everything that is not needed at first sight: files, missed bugs, code under test."""
    place.empty()
    finished = {c: es[-1] for c, es in lanes.items() if es and es[-1]["type"] == "done"}
    if not finished:
        return
    with place.container():
        tabs = st.tabs(["Missed bugs", "Final test files"] + (["Code under test"] if source else []))
        with tabs[0]:
            for col, (c, e) in zip(st.columns(len(finished), gap="medium"), finished.items()):
                with col:
                    st.markdown(f"**{c}**")
                    if not e["eval"]["valid"]:
                        st.write("Not scored, because the test file is invalid.")
                    elif not e["survived"]:
                        st.write("Every injected bug was caught.")
                    for m in e["survived"]:
                        st.code(f"line {m['line']}\n- {m['before']}\n+ {m['after']}", language="diff")
                    if e["survived"] and e.get("custom"):
                        st.caption("For new code, some of these changes may not alter the behaviour at all, so no test could "
                                   "catch them. We removed such cases by hand only for the 30 study functions.")
        with tabs[1]:
            for col, (c, e) in zip(st.columns(len(finished), gap="medium"), finished.items()):
                with col:
                    st.markdown(f"**{c}**")
                    st.code(e["suite"], language="python")
        if source:
            with tabs[2]:
                st.code(source, language="python")


# ------------------------------------------------------------------ page
header = st.empty()
m, bar = st.columns([1.55, 8.2], vertical_alignment="bottom")
mode = m.segmented_control("Mode", ["Live", "Recorded"], default="Live", required=True)

if mode == "Live":
    header.html(view.top())
    models = engine.available_models()
    tasks = {t["entry_point"]: t for t in list_tasks()}
    a, b, c, d = bar.columns([3.6, 2, 1.8, 1.5], vertical_alignment="bottom")
    choice = a.selectbox("Function under test", [OWN, PASTE] + [f"{n} ({t['task_id']})" for n, t in tasks.items()])
    model = b.selectbox("Model", list(models), placeholder="No API key") if models else None
    setups = c.selectbox("Setups", list(VIEWS))
    go = d.button("Generate tests", type="primary", width="stretch")
    lanes = VIEWS[setups]

    entry, source, problem = None, None, None
    if choice == PASTE:
        up = st.file_uploader("Python file (optional)", type="py")
        first = up.getvalue().decode("utf-8", "replace") if up else ""
        source = st.text_area("Python code (standard library only)", value=first, height=260,
                              placeholder="def my_function(x):\n    ...")
        if source.strip():
            try:
                names = engine.functions_in(source)
                if names:
                    entry = names[0] if len(names) == 1 else st.selectbox("Which function should be tested?", names)
                else:
                    problem = "No top-level function found. Paste code that contains at least one `def`."
            except SyntaxError as err:
                problem = f"This is not valid Python (line {err.lineno}: {err.msg})."
    elif choice == OWN:
        source, entry = engine.OWN_EXAMPLE, "shipping_fee"
    else:
        entry = choice.split(" (")[0]
    if problem:
        st.error(problem)
    code = source if source is not None else read_source(tasks[entry]["dir"])

    key = (choice, source, model, setups)
    last_key, last = st.session_state.get("last", (None, None))
    body, extra = st.empty(), st.empty()
    if go:
        body.empty()
        extra.empty()
        if not models:
            st.error("No API key found. Add DEEPSEEK_API_KEY or GOOGLE_API_KEY to the .env file, then restart the app.")
        elif not entry or problem:
            st.error("Enter a Python function first.")
        elif not engine.docker_ready():
            st.error("The Docker sandbox is not available. Start Docker Desktop and try again, or use a recorded run.")
        else:
            st.session_state.pop("last", None)
            engine.select_model(model)
            try:
                if source is not None:
                    with body, st.spinner("Creating injected bugs for this function"):
                        task = engine.register_custom(source)
                else:
                    task = tasks[entry]["dir"]
            except Exception as err:  # noqa: BLE001
                st.error(f"Could not prepare this code. {str(err)[:500]}")
                st.stop()
            store = run_live(lanes, task, entry, model, body)
            if all(es[-1]["type"] == "done" for es in store.values()):
                engine.save_recording({"entry_point": entry, "model": model, "source": code}, store)
            st.session_state["last"] = (key, store)
            details(extra, store, code)
    elif last_key == key:
        body.html(view.stage(last, model=model))
        details(extra, last, code)
    elif choice != PASTE:
        with body.container():
            left, right = st.columns([3, 2], gap="large")
            left.code(code, language="python")
            right.html(view.plan(lanes))
else:
    recs = engine.list_recordings()
    if not recs:
        header.html(view.top("Recorded run"))
        st.info("No recordings yet. Every finished live run is saved here automatically.")
    else:
        a, b, c = bar.columns([5.4, 1.6, 1.5], vertical_alignment="bottom")
        pick = a.selectbox("Recorded run", range(len(recs)), format_func=lambda i: (
            f"{recs[i][1]['entry_point']}, {recs[i][1]['model']}, {' vs '.join(recs[i][1]['lanes'])}, {recs[i][1]['saved']}"))
        speed = b.segmented_control("Speed", [1, 2, 4], default=1, format_func=lambda s: f"{s}×", required=True)
        rec = recs[pick][1]
        header.html(view.top(f"Recorded on {rec['saved']}"))
        play = c.button("Play recording", type="primary", width="stretch")
        body, extra = st.empty(), st.empty()
        if play:
            extra.empty()
            replay(rec["lanes"], speed, rec["model"], body)
            st.session_state["played"] = str(recs[pick][0])
            details(extra, rec["lanes"], rec.get("source"))
        elif st.session_state.get("played") == str(recs[pick][0]):
            body.html(view.stage(rec["lanes"], model=rec["model"]))
            details(extra, rec["lanes"], rec.get("source"))
