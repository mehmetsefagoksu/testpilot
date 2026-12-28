# TestPilot – experiment results

- Runs file: `results/runs.jsonl`  |  model: `google_genai:gemini-3.5-flash-lite`
- 30 functions × 3 repetitions × 3 configurations = 270 runs
- ± values are the standard deviation across the 3 repetitions.
- Cost is estimated from token counts and the provider's paid-tier price.

## Main results

| metric | B0  single attempt | B1  + execution feedback | B2  + execution & coverage feedback | HumanEval official tests |
|---|---|---|---|---|
| runs | 90 | 90 | 90 | 30 |
| Valid suites (%) | 76.67 ± 3.33 | 100.00 ± 0.00 | 100.00 ± 0.00 | 100.00 |
| Line coverage (%) | 76.67 ± 3.33 | 99.76 ± 0.00 | 99.76 ± 0.00 | 99.52 |
| Branch coverage (%) | 76.67 ± 3.33 | 99.67 ± 0.00 | 99.67 ± 0.00 | 99.33 |
| Mutation score (%) | 76.07 ± 3.19 | 98.13 ± 0.70 | 97.55 ± 0.59 | 95.94 |
| Mutation score, valid suites only (%) | 99.23 | 98.13 | 97.55 | 95.94 |
| Cost per function (US cents, est.) | 0.128 ± 0.002 | 0.286 ± 0.023 | 0.305 ± 0.019 | – |
| Generation time (s) | 3.79 ± 0.93 | 10.25 ± 0.98 | 15.07 ± 3.66 | – |
| Scoring time (s) | 5.98 ± 2.26 | 5.87 ± 0.13 | 5.66 ± 0.05 | – |
| Total time (s) | 9.78 ± 2.88 | 16.12 ± 1.06 | 20.72 ± 3.71 | – |
| LLM calls | 1.00 ± 0.00 | 3.29 ± 0.10 | 4.03 ± 0.15 | – |
| Tool calls | 0.00 ± 0.00 | 2.29 ± 0.10 | 3.03 ± 0.15 | – |
| Rejected submissions | 0.00 ± 0.00 | 0.08 ± 0.05 | 0.08 ± 0.05 | – |
| Test functions per suite | 6.87 ± 0.15 | 5.27 ± 0.23 | 3.38 ± 0.08 | 1.00 |
| Assertions per suite | 9.22 ± 0.23 | 9.11 ± 0.32 | 6.23 ± 0.09 | 6.70 |
| Input tokens | 446 | 3850 | 5233 | – |
| Output tokens | 458 | 682 | 591 | – |

What the numbers mean:

- **Generation time** covers the model and the agent's own tool calls. **Scoring time** is our final evaluation; invalid suites skip mutation testing, which shortens it. Rate-limit waits are excluded.
- **Tool calls** counts `run_tests`, `get_coverage` and checked submissions. A B2 submission check runs two tools but counts once; `read_source` calls and the final evaluation are not counted.
- **Rejected submissions** is not the number of all revisions: the agent can also run and change its tests before it submits.

## Statistical tests

Paired two-sided Wilcoxon signed-rank tests on per-function means (n = 30), tied differences share a rank, Holm-corrected over the three pairwise comparisons of each metric.

| metric | comparison | mean diff. | functions that differ | p | p (Holm) | significant |
|---|---|---|---|---|---|---|
| Mutation score (%) | B1 vs B0 | +22.056 | 14/30 | 0.0011 | 0.0034 | yes |
| Mutation score (%) | B2 vs B0 | +21.475 | 12/30 | 0.0020 | 0.0040 | yes |
| Mutation score (%) | B2 vs B1 | -0.580 | 5/30 | 0.1025 | 0.1025 | no |
| Valid suites (%) | B1 vs B0 | +23.333 | 12/30 | 0.0019 | 0.0056 | yes |
| Valid suites (%) | B2 vs B0 | +23.333 | 12/30 | 0.0019 | 0.0056 | yes |
| Valid suites (%) | B2 vs B1 | +0.000 | 0/30 | 1.0000 | 1.0000 | no |
| Cost (US cents) | B1 vs B0 | +0.158 | 30/30 | 0.0000 | 0.0000 | yes |
| Cost (US cents) | B2 vs B0 | +0.177 | 30/30 | 0.0000 | 0.0000 | yes |
| Cost (US cents) | B2 vs B1 | +0.019 | 30/30 | 0.4522 | 0.4522 | no |
| Generation time (s) | B1 vs B0 | +6.453 | 30/30 | 0.0000 | 0.0000 | yes |
| Generation time (s) | B2 vs B0 | +11.276 | 30/30 | 0.0000 | 0.0000 | yes |
| Generation time (s) | B2 vs B1 | +4.824 | 30/30 | 0.0000 | 0.0000 | yes |
| Total time (s) | B1 vs B0 | +6.340 | 30/30 | 0.0000 | 0.0000 | yes |
| Total time (s) | B2 vs B0 | +10.949 | 30/30 | 0.0000 | 0.0000 | yes |
| Total time (s) | B2 vs B1 | +4.609 | 30/30 | 0.0000 | 0.0000 | yes |
| Assertions per suite | B1 vs B0 | -0.089 | 26/30 | 0.7990 | 0.7990 | no |
| Assertions per suite | B2 vs B0 | -2.967 | 30/30 | 0.0000 | 0.0000 | yes |
| Assertions per suite | B2 vs B1 | -2.878 | 30/30 | 0.0000 | 0.0000 | yes |

## Why did B1/B2 stop?

| config | stop reason | runs |
|---|---|---|
| B1 | accepted | 90 |
| B2 | accepted | 87 |
| B2 | no_improvement | 3 |

## Mutation score per function (mean of 3 runs)

| function | B0 | B1 | B2 | Human |
|---|---|---|---|---|
| HumanEval_4 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_5 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_8 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_14 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_17 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_21 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_37 | 33.3 | 100.0 | 100.0 | 100.0 |
| HumanEval_39 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_40 | 93.3 | 90.0 | 93.3 | 70.0 |
| HumanEval_43 | 100.0 | 100.0 | 100.0 | 85.7 |
| HumanEval_73 | 33.3 | 100.0 | 100.0 | 100.0 |
| HumanEval_74 | 63.0 | 92.6 | 88.9 | 100.0 |
| HumanEval_78 | 66.7 | 100.0 | 100.0 | 100.0 |
| HumanEval_85 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_87 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_92 | 66.7 | 100.0 | 100.0 | 100.0 |
| HumanEval_93 | 0.0 | 91.7 | 91.7 | 87.5 |
| HumanEval_94 | 0.0 | 95.0 | 85.0 | 90.0 |
| HumanEval_99 | 0.0 | 78.3 | 75.0 | 45.0 |
| HumanEval_101 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_107 | 66.7 | 100.0 | 100.0 | 100.0 |
| HumanEval_110 | 66.7 | 100.0 | 100.0 | 100.0 |
| HumanEval_113 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_117 | 66.7 | 100.0 | 100.0 | 100.0 |
| HumanEval_120 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_142 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_143 | 33.3 | 100.0 | 100.0 | 100.0 |
| HumanEval_147 | 92.6 | 96.3 | 92.6 | 100.0 |
| HumanEval_148 | 100.0 | 100.0 | 100.0 | 100.0 |
| HumanEval_154 | 100.0 | 100.0 | 100.0 | 100.0 |
