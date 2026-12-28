"""Compare B0/B1(/B2) across prompts or across models.

    python -m eval.analyze_variants prompts    # results/runs.jsonl (default prompt) + results/runs_prompts.jsonl
    python -m eval.analyze_variants models     # results/runs.jsonl (Gemini) + results/runs_models.jsonl

Writes tables and one figure to results/analysis/<prompts|models>/.
Tests: paired two-sided Wilcoxon signed-rank on per-function means, Holm-corrected within each family.
"""
import json
import sys
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from eval.analyze import COLORS, INK, INK2, ROOT, count_assertions  # noqa: E402
from eval.stats import holm, paired_test  # noqa: E402

NAMES = {"minimal": "Minimal", "default": "Detailed (main)", "bug_focused": "Bug-focused",
         "google_genai:gemini-3.5-flash-lite": "Gemini 3.5 Flash-Lite", "deepseek:deepseek-flash": "DeepSeek Flash",
         "google_genai:gemini-3.1-flash-lite": "Gemini 3.1 Flash-Lite", "zai:glm-4.7-flash": "GLM-4.7-Flash"}


def load(files):
    rows = [json.loads(l) for f in files for l in (ROOT / "results" / f).read_text().splitlines() if l.strip()]
    d = pd.DataFrame([r for r in rows if r["status"] == "ok"])
    d["prompt"] = d.get("prompt", pd.Series(index=d.index, dtype=object)).fillna("default")
    d = d.drop_duplicates(["model", "prompt", "config", "task", "rep"], keep="last")
    d["valid_pct"] = d["valid"].astype(float) * 100
    d["mut_valid"] = d["mutation_score"].where(d["valid"])
    d["cost_cents"] = d["cost_usd"] * 100
    d["total_time"] = d["gen_seconds"] + d["eval_seconds"]
    d["assertions"] = [count_assertions(ROOT / p) for p in d["suite"]]
    return d


def family(per_task, pairs, col="mutation_score"):
    out = []
    for a, b in pairs:
        x, y = per_task.loc[a][col].align(per_task.loc[b][col], join="inner")
        mean_diff, n_differ, _, p = paired_test(x, y)
        out.append([a, b, mean_diff, n_differ, p])
    return [r + [h] for r, h in zip(out, holm([r[4] for r in out]))]


def main(kind):
    by = {"prompts": "prompt", "models": "model"}[kind]
    d = load(["runs.jsonl", f"runs_{kind}.jsonl"])
    order = [v for v in NAMES if v in set(d[by])]
    if by == "prompt":
        d = d[d.config != "B2"]
    configs = sorted(d.config.unique())
    out = ROOT / "results" / "analysis" / kind
    out.mkdir(parents=True, exist_ok=True)

    cols = {"valid_pct": "valid suites %", "mutation_score": "mutation score % (invalid = 0)",
            "mut_valid": "mutation score %, valid only", "assertions": "assertions", "cost_cents": "cost (US cents, est.)",
            "gen_seconds": "generation time (s)", "total_time": "total time (s)", "llm_calls": "LLM calls"}
    rep = d.groupby([by, "config", "rep"])[list(cols)].mean()
    mean, sd = d.groupby([by, "config"])[list(cols)].mean(), rep.groupby([by, "config"]).std()
    n = d.groupby([by, "config"]).size()
    md = [f"# B0/B1 across {kind}", "", "± = SD across repetitions.", "",
          f"| {by} | config | runs | " + " | ".join(cols.values()) + " |", "|---|---|---|" + "---|" * len(cols)]
    for v in order:
        for c in configs:
            if (v, c) in n.index:
                md.append(f"| {NAMES[v]} | {c} | {n[v, c]} | " + " | ".join(
                    f"{mean.loc[(v, c), k]:.2f} ± {sd.loc[(v, c), k]:.2f}" for k in cols) + " |")

    pt = d.groupby([by, "config", "task"])[["mutation_score", "valid_pct"]].mean()
    fams = {f"{b} vs {a} within each {by}": [((v, a), (v, b)) for v in order]
            for a, b in combinations(configs, 2)}
    for c in configs:
        fams[f"{c}: differences between {kind}"] = [((a, c), (b, c)) for a, b in combinations(order, 2)]
    for col, name in (("mutation_score", "Mutation score"), ("valid_pct", "Valid suites")):
        md += ([""] if md[-1] else []) + [f"## {name}: paired Wilcoxon tests (n = 30 functions)", ""]
        for title, pairs in fams.items():
            rows = family(pt, pairs, col)
            if not any(r[3] for r in rows):
                continue  # identical everywhere (e.g. B1 and B2 are always valid)
            md += [f"### {title}", "", "| comparison | mean diff. | functions that differ | p | p (Holm) |", "|---|---|---|---|---|"]
            for a, b, m, k, p, h in rows:
                md.append(f"| {NAMES[b[0]]} {b[1]} − {NAMES[a[0]]} {a[1]} | {m:+.2f} | {k}/30 | {p:.4f} | {h:.4f} |")
            md.append("")
    (out / "summary.md").write_text("\n".join(md) + "\n")

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    w = 0.8 / len(configs)
    x = np.arange(len(order))
    for i, c in enumerate(configs):
        off = (i - (len(configs) - 1) / 2) * w
        y = [mean.loc[(v, c), "mutation_score"] for v in order]
        e = [sd.loc[(v, c), "mutation_score"] for v in order]
        ax.bar(x + off, y, w, color=COLORS[c], edgecolor="white", linewidth=2, label=c, yerr=e,
               error_kw={"ecolor": INK2, "elinewidth": 1, "capsize": 3})
        for xi, yi, ei in zip(x + off, y, e):
            ax.text(xi, yi + (0 if np.isnan(ei) else ei) + 1.5, f"{yi:.1f}", ha="center", color=INK, fontsize=9)
    ax.set_xticks(x, [NAMES[v] for v in order])
    ax.set_ylim(0, 112)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("Mutation score (%), invalid = 0")
    ax.grid(axis="x", visible=False)
    ax.set_title({"prompts": "B1 beats B0 with every prompt, and varies far less",
                  "models": "Running the tests helps on both models; coverage feedback adds nothing"}[kind], loc="left", color=INK, fontsize=11, pad=24)
    ax.legend(ncol=len(configs), loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False, borderaxespad=0.1)
    fig.text(0.01, -0.03, "Mean over 30 functions × 3 repetitions; error bars = SD across repetitions.", color=INK2, fontsize=8)
    fig.savefig(out / f"fig_{kind}.png")
    print((out / "summary.md").read_text())


if __name__ == "__main__":
    main(sys.argv[1])
