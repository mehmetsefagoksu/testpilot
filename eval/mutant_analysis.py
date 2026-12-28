"""Per-mutant analysis: which mutants are easy or hard to kill, and why.

The experiment stored only each suite's mutation score. This script re-runs every
VALID final suite (and HumanEval's official tests) against the same fixed mutant
set, mutant by mutant, using the same sandbox runner. No LLM calls.

    python -m eval.mutant_analysis collect      # resumable; writes results/mutant_kills.jsonl
    python -m eval.mutant_analysis report       # tables + figures in results/analysis/mutants/

Difficulty of a mutant = share of valid suites (of one configuration) that kill it.
"""
import argparse
import io
import json
import sys
import time
import tokenize
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from testpilot.tools import FUNCS, mutant_files, run_mutation  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "results" / "runs.jsonl"
KILLS = ROOT / "results" / "mutant_kills.jsonl"
OUT = ROOT / "results" / "analysis" / "mutants"

# ------------------------------------------------------------------ collect
def suites_to_check():
    rows = [json.loads(l) for l in RUNS.read_text().splitlines() if l.strip()]
    seen = {}
    for r in rows:
        if r.get("status") == "ok":
            seen[(r["model"], r["config"], r["task"], r["rep"])] = r
    items = [(k, ROOT / r["suite"]) for k, r in seen.items() if r["valid"]]
    tasks = sorted({k[2] for k, _ in items})
    items += [(("human", "Human", t, 1), FUNCS / t / "official_test.py") for t in tasks]
    return items


def _one(item):
    (model, cfg, task, rep), path = item
    m = run_mutation(task, Path(path).read_text())
    return {"model": model, "config": cfg, "task": task, "rep": rep,
            "mutants": {x["id"]: [x["killed"], x["timed_out"]] for x in m["mutants"]}}


def collect(budget, workers=1):
    done = set()
    if KILLS.exists():
        for l in KILLS.read_text().splitlines():
            r = json.loads(l)
            done.add((r["model"], r["config"], r["task"], r["rep"]))
    todo = [(k, p) for k, p in suites_to_check() if k not in done]
    print(f"{len(done)} done, {len(todo)} to go")
    t0 = time.time()
    from concurrent.futures import ThreadPoolExecutor  # each job runs its own subprocesses
    with KILLS.open("a") as f, ThreadPoolExecutor(max_workers=workers) as pool:
        pending = list(todo)
        running = {}
        while pending or running:
            while pending and len(running) < workers and not (budget and time.time() - t0 > budget):
                item = pending.pop(0)
                running[pool.submit(_one, item)] = item
            if not running:
                break
            for fut in list(running):
                if fut.done():
                    f.write(json.dumps(fut.result()) + "\n")
                    f.flush()
                    del running[fut]
            time.sleep(0.2)
    left = len(pending)
    print("all suites collected" if not left else f"time budget reached; {left} left, run again to continue")


# ------------------------------------------------------------------ classify
KEYWORDS = {"True", "False", "None", "and", "or", "not", "in", "is", "break", "continue"}
ARITH = {"+", "-", "*", "/", "//", "%", "**", "+=", "-=", "*=", "/=", "<<", ">>", "&", "|", "^", "~"}
COMPARE = {"<", "<=", ">", ">=", "==", "!="}


def tokens(line):
    try:
        return [t for t in tokenize.generate_tokens(io.StringIO(line.strip() + "\n").readline)
                if t.type not in (tokenize.NEWLINE, tokenize.NL, tokenize.ENDMARKER, tokenize.INDENT,
                                  tokenize.DEDENT, tokenize.COMMENT)]
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None


def classify(before, after):
    """Operator category of a single-line mutant, from the tokens that changed."""
    a, b = tokens(before), tokens(after)
    if a is None or b is None:
        return "other"
    i = 0
    while i < min(len(a), len(b)) and a[i].string == b[i].string:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j].string == b[-1 - j].string:
        j += 1
    old = [t for t in a[i:len(a) - j]]
    new = [t for t in b[i:len(b) - j]]
    olds, news = {t.string for t in old}, {t.string for t in new}
    if any(t.type == tokenize.STRING for t in old + new) or any("XX" in t.string for t in new):
        return "string"
    if news == {"None"} and olds != {"None"}:
        return "value to None"
    if news == {"="} and olds and all(o.endswith("=") and o not in COMPARE for o in olds):
        return "assignment (+= to =)"
    if (olds | news) & COMPARE and (olds | news) <= COMPARE:
        return "comparison"
    if (olds | news) & ARITH and (olds | news) <= ARITH:
        return "arithmetic"
    if any(t.type == tokenize.NUMBER for t in old + new) and all(t.type == tokenize.NUMBER or t.string in "+-" for t in old + new):
        return "number"
    if (olds | news) & KEYWORDS:
        return "boolean / keyword"
    if a[:1] and a[0].string == "return":
        return "return value"
    return "other"


def mutant_table():
    rows = []
    for d in sorted(FUNCS.iterdir()):
        idx = {m["id"]: m for m in json.loads((d / "mutants" / "index.json").read_text())}
        for f in mutant_files(d.name):  # equivalent mutants already excluded
            m = idx[f.name]
            rows.append({"task": d.name, "mutant": f.name, "line": m["line"], "before": m["before"],
                         "after": m["after"], "category": classify(m["before"], m["after"])})
    return rows


# ------------------------------------------------------------------ report
def report():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    OUT.mkdir(parents=True, exist_ok=True)
    mt = pd.DataFrame(mutant_table())
    recs = []
    for l in KILLS.read_text().splitlines():
        r = json.loads(l)
        for mid, (killed, to) in r["mutants"].items():
            recs.append({"config": r["config"], "task": r["task"], "rep": r["rep"], "mutant": mid,
                         "killed": killed, "timed_out": to})
    k = pd.DataFrame(recs)
    rate = k.groupby(["task", "mutant", "config"])["killed"].mean().unstack("config") * 100
    rate = mt.set_index(["task", "mutant"]).join(rate).reset_index()
    configs = [c for c in ["B0", "B1", "B2", "Human"] if c in rate.columns]
    llm = [c for c in ["B0", "B1", "B2"] if c in rate.columns]
    rate["LLM (all)"] = k[k.config.isin(llm)].groupby(["task", "mutant"])["killed"].mean().reindex(
        pd.MultiIndex.from_frame(rate[["task", "mutant"]])).values * 100

    def level(v):
        if v >= 90: return "easy (killed by ≥90% of suites)"
        if v >= 50: return "medium (50–90%)"
        if v > 0: return "hard (<50%)"
        return "never killed"
    rate["difficulty"] = rate["LLM (all)"].apply(level)
    rate.to_csv(OUT / "mutants_kill_rates.csv", index=False)

    # per category
    cat = rate.groupby("category").agg(mutants=("mutant", "size"), **{c: (c, "mean") for c in configs + ["LLM (all)"]})
    cat = cat.sort_values("LLM (all)")
    cat.to_csv(OUT / "kill_rate_by_category.csv")

    # same table with the main metric's rule: an INVALID suite kills nothing (no survivorship bias)
    runs = [json.loads(l) for l in RUNS.read_text().splitlines() if l.strip()]
    runs = {(r["config"], r["task"], r["rep"]): r for r in runs if r.get("status") == "ok"}
    zc = []
    for (c, t, rep), r in runs.items():
        if not r["valid"]:
            for mid in mt[mt.task == t].mutant:
                zc.append({"config": c, "task": t, "rep": rep, "mutant": mid, "killed": False})
    kz = pd.concat([k[k.config.isin(llm)], pd.DataFrame(zc)], ignore_index=True)
    zrate = kz.groupby(["task", "mutant", "config"])["killed"].mean().unstack("config") * 100
    zrate = mt.set_index(["task", "mutant"]).join(zrate).reset_index()
    zcat = zrate.groupby("category")[llm].mean().reindex(cat.index)
    zcat.to_csv(OUT / "kill_rate_by_category_invalid_zero.csv")
    diff = rate["difficulty"].value_counts().reindex(
        ["easy (killed by ≥90% of suites)", "medium (50–90%)", "hard (<50%)", "never killed"]).fillna(0).astype(int)

    hard = rate[rate["LLM (all)"] < 50].sort_values("LLM (all)")
    human_only = rate[(rate.get("Human", 0) == 100) & (rate["LLM (all)"] < 50)]
    llm_only = rate[(rate.get("Human", 100) == 0) & (rate["LLM (all)"] >= 90)]

    md = ["# Mutant difficulty analysis", "",
          f"- {len(rate)} non-equivalent mutants in {rate.task.nunique()} functions",
          f"- kill rate = share of VALID final suites that kill the mutant (LLM suites: {len(k[k.config.isin(llm)].groupby(['config','task','rep']))}; human: HumanEval official tests)",
          "", "## How hard are the mutants? (all LLM suites together)", "", "| difficulty | mutants | share |", "|---|---|---|"]
    md += [f"| {d} | {n} | {100*n/len(rate):.1f}% |" for d, n in diff.items()]
    md += ["", "## Kill rate by mutation type (%)", "",
           "| type | mutants | " + " | ".join(configs + ["LLM (all)"]) + " |", "|---|---|" + "---|" * (len(configs) + 1)]
    for c, r in cat.iterrows():
        md.append(f"| {c} | {int(r.mutants)} | " + " | ".join(f"{r[x]:.1f}" for x in configs + ["LLM (all)"]) + " |")
    md += ["", "Valid suites only. B0 has no valid suite for some of the hardest functions, so its per-type rates",
           "are not comparable with B1/B2 (survivorship bias). The next table applies the main metric's rule.", "",
           "## Kill rate by mutation type, invalid suite = 0 (%)", "",
           "| type | mutants | " + " | ".join(llm) + " |", "|---|---|" + "---|" * len(llm)]
    for c, r in zcat.iterrows():
        md.append(f"| {c} | {int(cat.loc[c, 'mutants'])} | " + " | ".join(f"{r[x]:.1f}" for x in llm) + " |")
    md += ["", "## Hardest mutants for the LLM suites (killed by < 50%)", "",
           "| function | mutant | type | change | " + " | ".join(configs) + " |", "|---|---|---|---|" + "---|" * len(configs)]
    for _, r in hard.iterrows():
        md.append(f"| {r.task} | {r.mutant} | {r.category} | `{r.before}` → `{r.after}` | " +
                  " | ".join("–" if pd.isna(r[c]) else f"{r[c]:.0f}" for c in configs) + " |")
    md += ["", f"## Killed by the human tests but by < 50% of LLM suites: {len(human_only)}",
           f"## Missed by the human tests but killed by ≥ 90% of LLM suites: {len(llm_only)}", ""]
    for _, r in llm_only.iterrows():
        md.append(f"- {r.task} {r.mutant} ({r.category}): `{r.before}` → `{r.after}`")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")

    # figure: kill rate by category and configuration
    INK, INK2 = "#191919", "#666666"
    COLORS = {"B0": "#257de0", "B1": "#f47230", "B2": "#00b894", "Human": "#8a8a8a"}
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                         "axes.axisbelow": True, "figure.dpi": 200, "savefig.bbox": "tight",
                         "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": INK2})
    cats = list(cat.index)
    y = np.arange(len(cats))
    series = [("LLM (all)", "LLM-written suites (B0+B1+B2)", "#257de0"), ("Human", "HumanEval official tests", "#8a8a8a")]
    fig, ax = plt.subplots(figsize=(7.2, 0.5 * len(cats) + 1.3))
    for yi, cname in zip(y, cats):
        a, b = cat.loc[cname, "LLM (all)"], cat.loc[cname, "Human"]
        ax.plot([min(a, b), max(a, b)], [yi, yi], color="#d0d0d0", linewidth=2, zorder=1)
    ax.scatter(cat["Human"], y, s=130, facecolors="white", edgecolors="#8a8a8a", linewidths=2,
               label="HumanEval official tests", zorder=3)
    ax.scatter(cat["LLM (all)"], y, s=55, color="#257de0", label="LLM-written suites (B0+B1+B2)", zorder=4)
    for yi, cname in zip(y, cats):
        a = cat.loc[cname, "LLM (all)"]
        ax.text(101.2, yi, f"{a:.0f}%", va="center", fontsize=8.5, color=INK)
    ax.set_yticks(y, [f"{c}  (n={int(cat.loc[c,'mutants'])})" for c in cats])
    ax.set_xlim(85, 103.5)
    ax.set_xlabel("Mutants killed (%), valid suites only")
    ax.grid(axis="y", visible=False)
    ax.legend(ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False)
    ax.set_title("Which kinds of bugs do the tests catch?", loc="left", color=INK, fontsize=11, pad=26)
    fig.savefig(OUT / "fig_kill_rate_by_category.png")
    plt.close(fig)

    # figure: difficulty distribution
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    labels = ["easy\n(≥90%)", "medium\n(50–90%)", "hard\n(<50%)", "never\nkilled"]
    ax.bar(labels, diff.values, color=["#257de0", "#7fb2ec", "#f2a600", "#ec4647"], width=0.6,
           edgecolor="white", linewidth=2)
    for i, v in enumerate(diff.values):
        ax.text(i, v + 4, f"{v}  ({100*v/len(rate):.0f}%)", ha="center", color=INK, fontsize=9)
    ax.set_ylabel("mutants")
    ax.set_ylim(0, diff.max() * 1.18)
    ax.grid(axis="x", visible=False)
    ax.set_title(f"How hard are the {len(rate)} mutants for LLM-written tests?", loc="left", color=INK, fontsize=11)
    fig.savefig(OUT / "fig_mutant_difficulty.png")
    plt.close(fig)
    print((OUT / "summary.md").read_text())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["collect", "report", "classify"])
    ap.add_argument("--budget", type=float, default=0, help="seconds; stop starting new suites after this")
    ap.add_argument("--workers", type=int, default=1, help="suites checked in parallel")
    a = ap.parse_args()
    if a.step == "collect":
        collect(a.budget, a.workers)
    elif a.step == "classify":
        import collections
        rows = mutant_table()
        print(collections.Counter(r["category"] for r in rows))
        for r in rows:
            if r["category"] == "other":
                print(r["task"], r["mutant"], r["before"], "->", r["after"])
    else:
        report()
