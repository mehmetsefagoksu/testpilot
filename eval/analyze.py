"""Analyse the experiment: tables, statistical tests and figures.

    python -m eval.analyze                    # reads results/runs.jsonl
    python -m eval.analyze --runs results/pilot.jsonl --out results/analysis_pilot

Outputs (default results/analysis/):
    summary.md                 all tables in one readable file
    table_main.csv             per-configuration summary (mean, sd across repetitions)
    table_per_task.csv         mean mutation score per task and configuration
    table_stats.csv            paired Wilcoxon signed-rank tests (n = 30 tasks)
    fig1_quality.png           valid suites and mutation score per configuration
    fig2_cost_quality.png      cost vs. mutation score
    fig3_latency.png           generation time per function
    fig4_per_task.png          mutation score per task (heatmap)
    fig5_suite_size.png        assertions per final suite
"""
import argparse
import ast
import json
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from eval.stats import holm, paired_test  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONFIGS = ["B0", "B1", "B2"]
LABELS = {"B0": "B0  single attempt", "B1": "B1  + execution feedback",
          "B2": "B2  + execution & coverage feedback", "Human": "HumanEval official tests"}
SHORT = {"B0": "B0", "B1": "B1", "B2": "B2", "Human": "Human"}
# Categorical slots 1-3 of the reference palette (validated all-pairs) + neutral for the human reference
COLORS = {"B0": "#257de0", "B1": "#f47230", "B2": "#00b894", "Human": "#8a8a8a"}
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "figure.dpi": 200, "savefig.bbox": "tight", "savefig.facecolor": "white",
})


# ---------------------------------------------------------------- loading
def load_runs(path):
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    df = pd.DataFrame([r for r in rows if r.get("status") == "ok"])
    df = df.drop_duplicates(["model", "config", "task", "rep"], keep="last")
    df["valid_pct"] = df["valid"].astype(float) * 100
    df["cost_cents"] = df["cost_usd"] * 100
    df["total_time"] = df["gen_seconds"] + df["eval_seconds"]  # without rate-limit waits
    df["assertions"] = [count_assertions(ROOT / p) for p in df["suite"]]
    return df


def count_assertions(path):
    """Number of checks in a suite: assert statements + `with pytest.raises(...)` blocks."""
    try:
        tree = ast.parse(Path(path).read_text())
    except (SyntaxError, FileNotFoundError):
        return np.nan
    n = sum(isinstance(x, ast.Assert) for x in ast.walk(tree))
    n += sum(1 for x in ast.walk(tree) if isinstance(x, ast.With)
             and any("raises" in ast.unparse(i.context_expr) for i in x.items))
    return n


def load_human(path):
    if not Path(path).exists():
        return None
    data = json.loads(Path(path).read_text())
    h = pd.DataFrame([{"task": k, **v} for k, v in data.items()])
    h["valid_pct"] = h["valid"].astype(float) * 100
    h["assertions"] = [count_assertions(ROOT / "data" / "functions" / t / "official_test.py") for t in h["task"]]
    return h


# ---------------------------------------------------------------- tables
def main_table(df, human):
    metrics = [("valid_pct", "Valid suites (%)"), ("line_cov", "Line coverage (%)"),
               ("branch_cov", "Branch coverage (%)"), ("mutation_score", "Mutation score (%)")]
    extra = [("cost_cents", "Cost per function (US cents, est.)"), ("gen_seconds", "Generation time (s)"),
             ("eval_seconds", "Scoring time (s)"), ("total_time", "Total time (s)"),
             ("input_tokens", "Input tokens"), ("output_tokens", "Output tokens"),
             ("llm_calls", "LLM calls"), ("tool_calls", "Tool calls"), ("rounds", "Rejected submissions"),
             ("tests_collected", "Test functions per suite"), ("assertions", "Assertions per suite")]
    out = []
    for c in CONFIGS:
        d = df[df.config == c]
        row = {"config": c, "runs": len(d)}
        for col, name in metrics + extra:
            per_rep = d.groupby("rep")[col].mean()
            row[name] = d[col].mean()
            row[name + " sd"] = per_rep.std(ddof=1) if len(per_rep) > 1 else np.nan
        v = d[d.valid]
        row["Mutation score, valid suites only (%)"] = v["mutation_score"].mean()
        out.append(row)
    if human is not None:
        row = {"config": "Human", "runs": len(human)}
        for col, name in metrics:
            row[name] = human[col].mean()
        row["Mutation score, valid suites only (%)"] = human[human.valid]["mutation_score"].mean()
        row["Test functions per suite"] = human["tests_collected"].mean()
        if "assertions" in human:
            row["Assertions per suite"] = human["assertions"].mean()
        out.append(row)
    return pd.DataFrame(out).set_index("config")


def per_task_table(df, human):
    t = df.pivot_table(index="task", columns="config", values="mutation_score", aggfunc="mean")[CONFIGS]
    if human is not None:
        t["Human"] = human.set_index("task")["mutation_score"]
    order = sorted(t.index, key=lambda s: int(s.split("_")[1]))
    return t.loc[order]


def stats_table(df):
    """Paired two-sided Wilcoxon signed-rank tests on per-task means (n = number of tasks)."""
    metrics = {"mutation_score": "Mutation score (%)", "valid_pct": "Valid suites (%)",
               "cost_cents": "Cost (US cents)", "gen_seconds": "Generation time (s)", "total_time": "Total time (s)",
               "assertions": "Assertions per suite"}
    per_task = df.groupby(["config", "task"])[list(metrics)].mean()
    rows = []
    for col, name in metrics.items():
        pairs = list(combinations(CONFIGS, 2))
        raw = []
        for a, b in pairs:
            x, y = per_task.loc[a][col], per_task.loc[b][col]
            x, y = x.align(y, join="inner")
            raw.append((a, b, *paired_test(x, y), len(x)))
        adj = holm([r[5] for r in raw])  # over the three pairwise comparisons of this metric
        for (a, b, md, nz, stat, p, n), pa in zip(raw, adj):
            rows.append({"metric": name, "comparison": f"{b} vs {a}", "mean difference": md,
                         "tasks": n, "tasks with a difference": nz, "W": stat,
                         "p": p, "p (Holm)": pa, "significant (0.05)": pa < 0.05})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- figures
def _bar(ax, names, values, errs, fmt, ylim=None, ref=None, ref_label=None):
    x = np.arange(len(names))
    bars = ax.bar(x, values, width=0.6, color=[COLORS[n] for n in names],
                  yerr=errs, error_kw={"ecolor": INK2, "elinewidth": 1, "capsize": 3},
                  edgecolor="white", linewidth=2)
    for xi, v, e in zip(x, values, errs):
        top = v + (0 if np.isnan(e) else e)
        ax.text(xi, top + (ylim[1] - ylim[0]) * 0.015 if ylim else top, fmt.format(v),
                ha="center", va="bottom", color=INK, fontsize=9)
    ax.set_xticks(x, [SHORT[n] for n in names])
    ax.grid(axis="x", visible=False)
    if ylim:
        ax.set_ylim(*ylim)
    if ref is not None:
        ax.axhline(ref, color=COLORS["Human"], linestyle=(0, (4, 3)), linewidth=1.2)
        ax.text(-0.42, ref + 1.2, ref_label, color=INK2, fontsize=8, va="bottom", ha="left")
    return bars


def fig_quality(t, out):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.4))
    errs = lambda col: [t.loc[c, col + " sd"] for c in CONFIGS]
    _bar(axes[0], CONFIGS, [t.loc[c, "Valid suites (%)"] for c in CONFIGS], errs("Valid suites (%)"),
         "{:.1f}%", ylim=(0, 110))
    axes[0].set_title("Valid test suites", loc="left", color=INK, fontsize=11)
    axes[0].set_ylabel("% of runs")
    ref = t.loc["Human", "Mutation score (%)"] if "Human" in t.index else None
    _bar(axes[1], CONFIGS, [t.loc[c, "Mutation score (%)"] for c in CONFIGS], errs("Mutation score (%)"),
         "{:.1f}%", ylim=(0, 110), ref=ref, ref_label=f"human tests {ref:.1f}%" if ref else None)
    axes[1].set_title("Mutation score (invalid suite = 0)", loc="left", color=INK, fontsize=11)
    axes[1].set_ylabel("% of mutants killed")
    fig.text(0.01, -0.04, "Mean over 30 functions × 3 repetitions; error bars = SD across repetitions.",
             color=INK2, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig1_quality.png")
    plt.close(fig)


def fig_cost_quality(df, out):
    fig, ax = plt.subplots(figsize=(5.6, 3.8))
    for c in CONFIGS:
        d = df[df.config == c]
        rep = d.groupby("rep")[["cost_cents", "mutation_score"]].mean()
        x, y = d["cost_cents"].mean(), d["mutation_score"].mean()
        ax.errorbar(x, y, xerr=rep["cost_cents"].std(ddof=1), yerr=rep["mutation_score"].std(ddof=1),
                    fmt="o", color=COLORS[c], ecolor=INK2, elinewidth=1, capsize=3, markersize=9,
                    markeredgecolor="white", markeredgewidth=2, zorder=3)
        offset, ha = {"B0": ((12, -4), "left"), "B1": ((-12, 8), "right"), "B2": ((12, -14), "left")}[c]
        ax.annotate(f"{c}  {y:.1f}%", (x, y), xytext=offset, textcoords="offset points",
                    color=INK, fontsize=9, ha=ha)
    ax.set_xlabel("Estimated cost per function (US cents)")
    ax.set_ylabel("Mutation score (%)")
    ax.set_title("Quality vs. cost", loc="left", color=INK, fontsize=11)
    ax.set_xlim(0, df["cost_cents"].mean() * 1.9)
    lo = df.groupby("config")["mutation_score"].mean().min()
    ax.set_ylim(max(0, lo - 10), 102)
    fig.tight_layout()
    fig.savefig(out / "fig2_cost_quality.png")
    plt.close(fig)


def fig_simple_bars(t, col, title, ylabel, fname, fmt, out):
    fig, ax = plt.subplots(figsize=(4.4, 3.2))
    vals = [t.loc[c, col] for c in CONFIGS]
    _bar(ax, CONFIGS, vals, [t.loc[c, col + " sd"] for c in CONFIGS], fmt, ylim=(0, max(vals) * 1.25))
    ax.set_title(title, loc="left", color=INK, fontsize=11)
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    fig.savefig(out / fname)
    plt.close(fig)


def fig_per_task(pt, out):
    cols = list(pt.columns)
    data = pt.values.astype(float)
    cmap = LinearSegmentedColormap.from_list("blues", ["#eef5fd", "#9cc6f2", "#257de0", "#0d3f7a"])
    fig, ax = plt.subplots(figsize=(4.6, 9.2))
    im = ax.imshow(data, cmap=cmap, vmin=0, vmax=100, aspect="auto")
    ax.set_xticks(range(len(cols)), [SHORT.get(c, c) for c in cols])
    ax.set_yticks(range(len(pt.index)), [s.replace("HumanEval_", "HE/") for s in pt.index], fontsize=8)
    ax.xaxis.tick_top()
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            if not np.isnan(v) and v < 99.95:
                ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=7,
                        color="white" if v > 55 else INK)
    ax.set_xticks(np.arange(-0.5, len(cols)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(pt.index)), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.05, pad=0.03)
    cb.set_label("Mutation score (%), mean of 3 runs", color=INK2)
    cb.outline.set_visible(False)
    ax.set_title("Mutation score per function\n(cells without a number = 100%)", color=INK, fontsize=10, pad=28)
    fig.tight_layout()
    fig.savefig(out / "fig4_per_task.png")
    plt.close(fig)


# ---------------------------------------------------------------- report
def fmt_table(t):
    cols = ["runs", "Valid suites (%)", "Line coverage (%)", "Branch coverage (%)", "Mutation score (%)",
            "Mutation score, valid suites only (%)", "Cost per function (US cents, est.)",
            "Generation time (s)", "Scoring time (s)", "Total time (s)", "LLM calls", "Tool calls",
            "Rejected submissions", "Test functions per suite",
            "Assertions per suite",
            "Input tokens", "Output tokens"]
    lines = ["| metric | " + " | ".join(LABELS[c] for c in t.index) + " |",
             "|---|" + "---|" * len(t.index)]
    for col in cols:
        cells = []
        for c in t.index:
            v = t.loc[c].get(col, np.nan)
            sd = t.loc[c].get(col + " sd", np.nan)
            if pd.isna(v):
                cells.append("–")
            elif col == "runs":
                cells.append(f"{int(v)}")
            elif col.startswith("Cost"):
                cells.append(f"{v:.3f}" + (f" ± {sd:.3f}" if not pd.isna(sd) else ""))
            elif "tokens" in col:
                cells.append(f"{v:.0f}")
            else:
                cells.append(f"{v:.2f}" + (f" ± {sd:.2f}" if not pd.isna(sd) else ""))
        lines.append(f"| {col} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def write_summary(df, t, pt, st, out, runs_path):
    model = ", ".join(sorted(df.model.unique()))
    stop = df[df.config != "B0"].groupby(["config", "stop_reason"]).size()
    md = [f"# TestPilot – experiment results", "",
          f"- Runs file: `{runs_path}`  |  model: `{model}`",
          f"- {df.task.nunique()} functions × {df.rep.nunique()} repetitions × {df.config.nunique()} configurations "
          f"= {len(df)} runs", "- ± values are the standard deviation across the 3 repetitions.",
          "- Cost is estimated from token counts and the provider's paid-tier price.", "",
          "## Main results", "", fmt_table(t), "",
          "What the numbers mean:", "",
          "- **Generation time** covers the model and the agent's own tool calls. **Scoring time** is our final "
          "evaluation; invalid suites skip mutation testing, which shortens it. Rate-limit waits are excluded.",
          "- **Tool calls** counts `run_tests`, `get_coverage` and checked submissions. A B2 submission check runs "
          "two tools but counts once; `read_source` calls and the final evaluation are not counted.",
          "- **Rejected submissions** is not the number of all revisions: the agent can also run and change its "
          "tests before it submits.", "",
          "## Statistical tests", "",
          "Paired two-sided Wilcoxon signed-rank tests on per-function means (n = 30), tied differences share a rank, "
          "Holm-corrected over the three pairwise comparisons of each metric.", "",
          "| metric | comparison | mean diff. | functions that differ | p | p (Holm) | significant |",
          "|---|---|---|---|---|---|---|"]
    for _, r in st.iterrows():
        md.append(f"| {r['metric']} | {r['comparison']} | {r['mean difference']:+.3f} | "
                  f"{r['tasks with a difference']}/{r['tasks']} | {r['p']:.4f} | {r['p (Holm)']:.4f} | "
                  f"{'yes' if r['significant (0.05)'] else 'no'} |")
    md += ["", "## Why did B1/B2 stop?", "", "| config | stop reason | runs |", "|---|---|---|"]
    md += [f"| {c} | {s} | {n} |" for (c, s), n in stop.items()]
    md += ["", "## Mutation score per function (mean of 3 runs)", "",
           "| function | " + " | ".join(pt.columns) + " |", "|---|" + "---|" * len(pt.columns)]
    for task, row in pt.iterrows():
        md.append(f"| {task} | " + " | ".join("–" if pd.isna(v) else f"{v:.1f}" for v in row) + " |")
    (out / "summary.md").write_text("\n".join(md) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(ROOT / "results" / "runs.jsonl"))
    ap.add_argument("--human", default=str(ROOT / "results" / "official_baseline.json"))
    ap.add_argument("--out", default=str(ROOT / "results" / "analysis"))
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    df = load_runs(args.runs)
    human = load_human(args.human)
    t = main_table(df, human)
    pt = per_task_table(df, human)
    st = stats_table(df)
    t.to_csv(out / "table_main.csv")
    pt.to_csv(out / "table_per_task.csv")
    st.to_csv(out / "table_stats.csv", index=False)

    fig_quality(t, out)
    fig_cost_quality(df, out)
    fig_simple_bars(t, "Generation time (s)", "Generation time per function", "seconds",
                    "fig3_latency.png", "{:.1f}s", out)
    fig_per_task(pt, out)
    fig_simple_bars(t, "Assertions per suite", "Checks per final test suite", "assertions",
                    "fig5_suite_size.png", "{:.1f}", out)
    write_summary(df, t, pt, st, out, Path(args.runs).relative_to(ROOT) if Path(args.runs).is_relative_to(ROOT) else args.runs)
    print(f"{len(df)} runs analysed -> {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    print(t[["Valid suites (%)", "Mutation score (%)", "Cost per function (US cents, est.)",
             "Generation time (s)", "Total time (s)"]].round(3).to_string())


if __name__ == "__main__":
    main()
