# Mutant difficulty analysis

- 361 non-equivalent mutants in 30 functions
- kill rate = share of VALID final suites that kill the mutant (LLM suites: 249; human: HumanEval official tests)

## How hard are the mutants? (all LLM suites together)

| difficulty | mutants | share |
|---|---|---|
| easy (killed by ≥90% of suites) | 344 | 95.3% |
| medium (50–90%) | 9 | 2.5% |
| hard (<50%) | 7 | 1.9% |
| never killed | 1 | 0.3% |

## Kill rate by mutation type (%)

| type | mutants | B0 | B1 | B2 | Human | LLM (all) |
|---|---|---|---|---|---|---|
| assignment (+= to =) | 14 | 91.0 | 92.9 | 88.1 | 100.0 | 90.7 |
| number | 101 | 99.2 | 95.4 | 93.1 | 91.1 | 94.2 |
| string | 44 | 100.0 | 97.0 | 95.5 | 93.2 | 96.2 |
| arithmetic | 85 | 99.1 | 98.4 | 98.8 | 94.1 | 98.7 |
| boolean / keyword | 31 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| comparison | 38 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| value to None | 48 | 100.0 | 100.0 | 100.0 | 97.9 | 100.0 |

Valid suites only. B0 has no valid suite for some of the hardest functions, so its per-type rates
are not comparable with B1/B2 (survivorship bias). The next table applies the main metric's rule.

## Kill rate by mutation type, invalid suite = 0 (%)

| type | mutants | B0 | B1 | B2 |
|---|---|---|---|---|
| assignment (+= to =) | 14 | 61.9 | 92.9 | 88.1 |
| number | 101 | 68.0 | 95.4 | 93.1 |
| string | 44 | 74.2 | 97.0 | 95.5 |
| arithmetic | 85 | 79.6 | 98.4 | 98.8 |
| boolean / keyword | 31 | 75.3 | 100.0 | 100.0 |
| comparison | 38 | 66.7 | 100.0 | 100.0 |
| value to None | 48 | 62.5 | 100.0 | 100.0 |

## Hardest mutants for the LLM suites (killed by < 50%)

| function | mutant | type | change | B0 | B1 | B2 | Human |
|---|---|---|---|---|---|---|---|
| HumanEval_99 | m020.py | number | `elif len(value) > 0:` → `elif len(value) > 1:` | – | 0 | 0 | 0 |
| HumanEval_94 | m010.py | number | `maxx = 0` → `maxx = 1` | – | 33 | 0 | 0 |
| HumanEval_99 | m016.py | number | `if num > 0:` → `if num > 1:` | – | 0 | 33 | 0 |
| HumanEval_74 | m006.py | assignment (+= to =) | `l2 += len(st)` → `l2 = len(st)` | 50 | 33 | 0 | 100 |
| HumanEval_93 | m000.py | string | `vowels = "aeiouAEIOU"` → `vowels = "XXaeiouAEIOUXX"` | – | 33 | 33 | 0 |
| HumanEval_94 | m004.py | number | `for i in range(2,int(n**0.5)+1):` → `for i in range(2,int(n**0.5)+2):` | – | 67 | 0 | 0 |
| HumanEval_147 | m010.py | number | `for j in range(i+1,n):` → `for j in range(i+2,n):` | 33 | 67 | 33 | 100 |
| HumanEval_147 | m019.py | assignment (+= to =) | `ans += [(A[i],A[j],A[k])]` → `ans = [(A[i],A[j],A[k])]` | 33 | 67 | 33 | 100 |

## Killed by the human tests but by < 50% of LLM suites: 3
## Missed by the human tests but killed by ≥ 90% of LLM suites: 5

- HumanEval_40 m001.py (number): `for j in range(i + 1, len(l)):` → `for j in range(i + 2, len(l)):`
- HumanEval_43 m001.py (number): `for j in range(i + 1, len(l)):` → `for j in range(i + 2, len(l)):`
- HumanEval_99 m007.py (arithmetic): `value = value[:-1]` → `value = value[:+1]`
- HumanEval_99 m009.py (value to None): `value = value[:-1]` → `value = None`
- HumanEval_99 m011.py (arithmetic): `if value[-2:] == '.5':` → `if value[+2:] == '.5':`
