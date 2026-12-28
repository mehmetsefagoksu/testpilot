# B0/B1 across prompts

± = SD across repetitions.

| prompt | config | runs | valid suites % | mutation score % (invalid = 0) | mutation score %, valid only | assertions | cost (US cents, est.) | generation time (s) | total time (s) | LLM calls |
|---|---|---|---|---|---|---|---|---|---|---|
| Minimal | B0 | 90 | 87.78 ± 5.09 | 85.47 ± 4.80 | 97.38 ± 0.20 | 6.94 ± 0.13 | 0.11 ± 0.00 | 2.19 ± 0.68 | 7.49 ± 0.89 | 1.00 ± 0.00 |
| Minimal | B1 | 90 | 100.00 ± 0.00 | 97.41 ± 0.77 | 97.41 ± 0.77 | 6.76 ± 0.18 | 0.20 ± 0.00 | 5.74 ± 0.58 | 11.54 ± 0.66 | 3.03 ± 0.03 |
| Detailed (main) | B0 | 90 | 76.67 ± 3.33 | 76.07 ± 3.19 | 99.23 ± 0.24 | 9.22 ± 0.23 | 0.13 ± 0.00 | 3.79 ± 0.93 | 9.78 ± 2.88 | 1.00 ± 0.00 |
| Detailed (main) | B1 | 90 | 100.00 ± 0.00 | 98.13 ± 0.70 | 98.13 ± 0.70 | 9.11 ± 0.32 | 0.29 ± 0.02 | 10.25 ± 0.98 | 16.12 ± 1.06 | 3.29 ± 0.10 |
| Bug-focused | B0 | 90 | 73.33 ± 5.77 | 72.93 ± 5.77 | 99.45 ± 0.56 | 12.14 ± 0.22 | 0.16 ± 0.00 | 2.28 ± 0.37 | 6.87 ± 0.63 | 1.00 ± 0.00 |
| Bug-focused | B1 | 90 | 100.00 ± 0.00 | 99.04 ± 0.32 | 99.04 ± 0.32 | 10.98 ± 0.27 | 0.31 ± 0.02 | 6.98 ± 0.62 | 12.79 ± 0.60 | 3.26 ± 0.08 |

## Mutation score: paired Wilcoxon tests (n = 30 functions)

### B1 vs B0 within each prompt

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Minimal B1 − Minimal B0 | +11.94 | 10/30 | 0.0045 | 0.0045 |
| Detailed (main) B1 − Detailed (main) B0 | +22.06 | 14/30 | 0.0011 | 0.0034 |
| Bug-focused B1 − Bug-focused B0 | +26.11 | 13/30 | 0.0013 | 0.0034 |

### B0: differences between prompts

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Detailed (main) B0 − Minimal B0 | -9.40 | 12/30 | 0.0481 | 0.1329 |
| Bug-focused B0 − Minimal B0 | -12.54 | 15/30 | 0.0443 | 0.1329 |
| Bug-focused B0 − Detailed (main) B0 | -3.14 | 9/30 | 0.4729 | 0.4729 |

### B1: differences between prompts

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Detailed (main) B1 − Minimal B1 | +0.72 | 5/30 | 0.1041 | 0.1041 |
| Bug-focused B1 − Minimal B1 | +1.63 | 6/30 | 0.0277 | 0.0831 |
| Bug-focused B1 − Detailed (main) B1 | +0.91 | 5/30 | 0.0422 | 0.0843 |

## Valid suites: paired Wilcoxon tests (n = 30 functions)

### B1 vs B0 within each prompt

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Minimal B1 − Minimal B0 | +12.22 | 8/30 | 0.0084 | 0.0084 |
| Detailed (main) B1 − Detailed (main) B0 | +23.33 | 12/30 | 0.0019 | 0.0038 |
| Bug-focused B1 − Bug-focused B0 | +26.67 | 13/30 | 0.0013 | 0.0038 |

### B0: differences between prompts

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Detailed (main) B0 − Minimal B0 | -11.11 | 9/30 | 0.0210 | 0.0420 |
| Bug-focused B0 − Minimal B0 | -14.44 | 15/30 | 0.0123 | 0.0368 |
| Bug-focused B0 − Detailed (main) B0 | -3.33 | 9/30 | 0.4652 | 0.4652 |

