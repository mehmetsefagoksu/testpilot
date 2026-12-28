# B0/B1 across models

± = SD across repetitions.

| model | config | runs | valid suites % | mutation score % (invalid = 0) | mutation score %, valid only | assertions | cost (US cents, est.) | generation time (s) | total time (s) | LLM calls |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | B0 | 90 | 76.67 ± 3.33 | 76.07 ± 3.19 | 99.23 ± 0.24 | 9.22 ± 0.23 | 0.13 ± 0.00 | 3.79 ± 0.93 | 9.78 ± 2.88 | 1.00 ± 0.00 |
| Gemini 3.5 Flash-Lite | B1 | 90 | 100.00 ± 0.00 | 98.13 ± 0.70 | 98.13 ± 0.70 | 9.11 ± 0.32 | 0.29 ± 0.02 | 10.25 ± 0.98 | 16.12 ± 1.06 | 3.29 ± 0.10 |
| Gemini 3.5 Flash-Lite | B2 | 90 | 100.00 ± 0.00 | 97.55 ± 0.59 | 97.55 ± 0.59 | 6.23 ± 0.09 | 0.30 ± 0.02 | 15.07 ± 3.66 | 20.72 ± 3.71 | 4.03 ± 0.15 |
| DeepSeek Flash | B0 | 90 | 65.56 ± 13.88 | 65.50 ± 13.97 | 99.92 ± 0.19 | 23.22 ± 0.84 | 0.10 ± 0.00 | 2.40 ± 0.17 | 6.91 ± 0.58 | 1.00 ± 0.00 |
| DeepSeek Flash | B1 | 90 | 100.00 ± 0.00 | 99.89 ± 0.10 | 99.89 ± 0.10 | 25.47 ± 0.60 | 0.38 ± 0.03 | 7.19 ± 0.39 | 13.01 ± 0.33 | 2.83 ± 0.21 |
| DeepSeek Flash | B2 | 90 | 100.00 ± 0.00 | 99.83 ± 0.00 | 99.83 ± 0.00 | 19.14 ± 0.89 | 0.46 ± 0.05 | 9.30 ± 0.50 | 15.08 ± 0.49 | 3.42 ± 0.33 |

## Mutation score: paired Wilcoxon tests (n = 30 functions)

### B1 vs B0 within each model

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Gemini 3.5 Flash-Lite B1 − Gemini 3.5 Flash-Lite B0 | +22.06 | 14/30 | 0.0011 | 0.0011 |
| DeepSeek Flash B1 − DeepSeek Flash B0 | +34.39 | 18/30 | 0.0002 | 0.0003 |

### B2 vs B0 within each model

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Gemini 3.5 Flash-Lite B2 − Gemini 3.5 Flash-Lite B0 | +21.48 | 12/30 | 0.0020 | 0.0020 |
| DeepSeek Flash B2 − DeepSeek Flash B0 | +34.33 | 18/30 | 0.0002 | 0.0003 |

### B2 vs B1 within each model

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Gemini 3.5 Flash-Lite B2 − Gemini 3.5 Flash-Lite B1 | -0.58 | 5/30 | 0.1025 | 0.2049 |
| DeepSeek Flash B2 − DeepSeek Flash B1 | -0.06 | 1/30 | 0.3173 | 0.3173 |

### B0: differences between models

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| DeepSeek Flash B0 − Gemini 3.5 Flash-Lite B0 | -10.57 | 15/30 | 0.1078 | 0.1078 |

### B1: differences between models

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| DeepSeek Flash B1 − Gemini 3.5 Flash-Lite B1 | +1.76 | 6/30 | 0.0277 | 0.0277 |

### B2: differences between models

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| DeepSeek Flash B2 − Gemini 3.5 Flash-Lite B2 | +2.28 | 6/30 | 0.0277 | 0.0277 |

## Valid suites: paired Wilcoxon tests (n = 30 functions)

### B1 vs B0 within each model

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Gemini 3.5 Flash-Lite B1 − Gemini 3.5 Flash-Lite B0 | +23.33 | 12/30 | 0.0019 | 0.0019 |
| DeepSeek Flash B1 − DeepSeek Flash B0 | +34.44 | 18/30 | 0.0001 | 0.0003 |

### B2 vs B0 within each model

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| Gemini 3.5 Flash-Lite B2 − Gemini 3.5 Flash-Lite B0 | +23.33 | 12/30 | 0.0019 | 0.0019 |
| DeepSeek Flash B2 − DeepSeek Flash B0 | +34.44 | 18/30 | 0.0001 | 0.0003 |

### B0: differences between models

| comparison | mean diff. | functions that differ | p | p (Holm) |
|---|---|---|---|---|
| DeepSeek Flash B0 − Gemini 3.5 Flash-Lite B0 | -11.11 | 15/30 | 0.0717 | 0.0717 |

