# TestPilot

An LLM agent that writes pytest unit tests, runs them, and fixes its own mistakes.

CMPE 490 term project, Fall 2026. Team: Mehmet Sefa Göksu and Sena Coşkun.

**Research question:** How much does it help to let a language model run its tests and see their coverage, and is it worth the extra cost?

**Short answer:** Running the tests raised the mutation score from 76% to 98%, mainly because the agent fixes wrong tests. Showing coverage on top of that gave no significant improvement on these short functions.

![Valid test files and mutation score of B0, B1 and B2](results/analysis/fig1_quality.png)

## The three setups

| Setup | What the model can do | Accepted when |
|---|---|---|
| **B0** Single attempt | Writes the tests once and never runs them | Handed in as written |
| **B1** Execution feedback | Runs its tests, sees failures, fixes them | All tests pass |
| **B2** Coverage feedback | Same as B1, and also sees uncovered lines and branches | All tests pass, and coverage is 100% or stops improving |

All setups use the same model and the same base prompt. B1 and B2 also get tools and short instructions for using them. Both have the same budget per function: at most 3 rejected submissions and 12 model calls.

## How it works

```mermaid
flowchart LR
    F[Python function] --> A[Agent<br/>our own tool loop, LangChain]
    A -- submit --> C[Controller<br/>checks every submission]
    C -- feedback --> A
    C --> E[Evaluation<br/>same for all setups]
    A <-- run_tests, get_coverage --> D[(Docker sandbox)]
    C <--> D
    E <--> D
```

- The model never runs code. It asks for a tool, our code runs it and sends the result back.
- All generated tests run in Docker without network access, with 512 MB of memory, 1 CPU and 5 seconds per test.
- The agent never sees the mutation score. Mutation testing is used only in the final evaluation.
- B0 skips the loop: one model call, then evaluation.

## Results

30 HumanEval functions, 3 repetitions, 90 runs per setup, Gemini 3.5 Flash-Lite. An invalid test file scores 0 for coverage and mutation score.

| Average per function | B0 | B1 | B2 |
|---|---:|---:|---:|
| Valid test files | 76.7% | 100% | 100% |
| Mutation score | 76.1% | 98.1% | 97.5% |
| Line coverage | 76.7% | 99.8% | 99.8% |
| Branch coverage | 76.7% | 99.7% | 99.7% |
| Estimated cost (US cents) | 0.13 | 0.29 | 0.30 |
| Generation time | 3.8 s | 10.2 s | 15.1 s |
| Total time, with our scoring | 9.8 s | 16.1 s | 20.7 s |
| Checks per test file | 9.2 | 9.1 | 6.2 |

- **B1 is better than B0** by 22 points in mutation score (p = 0.003). B2 and B1 do not differ significantly (p = 0.10). We use paired Wilcoxon tests over the 30 functions with Holm correction.
- **Most of the gain comes from more valid files.** On the 27 functions where B0 produced at least one valid file, valid files from B0 and B1 score about the same: 99.3% and 99.2%.
- **The result holds in other conditions.** B1 also beats B0 with two other prompts and with DeepSeek Flash (65.5% to 99.9%).
- **For comparison,** HumanEval's own human-written tests reach 95.9% on the same mutants.

All tables: [main experiment](results/analysis/summary.md), [prompts](results/analysis/prompts/summary.md), [models](results/analysis/models/summary.md), [mutant difficulty](results/analysis/mutants/summary.md).

## Installation

You need Python 3.11 or newer and Docker. We used Python 3.13 on macOS.

```bash
git clone https://github.com/mehmetsefagoksu/testpilot.git
cd testpilot
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker build -t testpilot-sandbox sandbox/
```

Check the sandbox without any API key. This runs HumanEval's own tests on 3 functions:

```bash
python scripts/check_tools.py 3
```

### API keys

Only needed for new runs. The recorded results, the replays in the demo and the tests work without a key.

```bash
cp .env.example .env
```

Then fill in `.env`, which is git-ignored:

| Variable | Meaning |
|---|---|
| `TESTPILOT_MODEL` | Model for the experiments, for example `google_genai:gemini-3.5-flash-lite` |
| `GOOGLE_API_KEY`, `DEEPSEEK_API_KEY` | Key of the provider you use |
| `TESTPILOT_TEMPERATURE` | Optional. We left it empty, so the provider default was used |

## Demo

```bash
streamlit run app/streamlit_app.py
```

- **Live:** choose a function or paste your own code, and watch B0 and B1 side by side. Needs Docker and an API key.
- **Recorded:** replays a saved run without Docker or a key. The `encode` run saved on 28 Dec 2026 at 13:59 shows a wrong test in B0 and a corrected one in B1.

## Reproducing the experiments

Create the tables and figures again from our recorded runs (no key, no Docker):

```bash
python -m eval.analyze
python -m eval.analyze_variants prompts
python -m eval.analyze_variants models
```

Make new runs. Use a new output file, because runs that are already recorded are skipped:

```bash
# quick try: 3 functions, 1 repetition
python -m eval.run --configs B0 B1 B2 --tasks 3 --reps 1 --out results/new_runs.jsonl

# full main experiment: 270 runs
python -m eval.run --configs B0 B1 B2 --reps 3 --out results/new_runs.jsonl
python -m eval.analyze --runs results/new_runs.jsonl --out results/analysis_new
```

For the other two experiments, change the first command:

```bash
# other prompts: 360 runs
python -m eval.run --configs B0 B1 --reps 3 --prompts minimal bug_focused --out results/new_prompts.jsonl

# second model: 270 runs
python -m eval.run --configs B0 B1 B2 --reps 3 --model deepseek:deepseek-flash --thinking off --out results/new_models.jsonl
```

If the API limit is reached, the script waits, or stops at the daily limit. Run the same command again later and it continues with the missing runs. Model output is random, so new numbers will differ slightly.

The recorded runs were made with the agent and evaluation code tagged [`v1-experiments`](https://github.com/mehmetsefagoksu/testpilot/tree/v1-experiments). Later commits do not change the agent's rules. They count skipped tests as invalid, which affects none of the recorded runs.

## What we measure

| Metric | Definition |
|---|---|
| Validity | All tests really run and pass on the correct code |
| Line and branch coverage | Share of the function that the tests execute (Coverage.py) |
| Mutation score | Share of small injected bugs (mutants) that make a test fail or time out |
| Cost | Estimated from token counts and paid-tier prices |
| Generation time | Model calls and the agent's own tool calls, without rate-limit waits |
| Rejected submissions | Files that the controller sent back. The agent can also change its tests before it submits, so this is not the number of all revisions |

**Data.** From 164 HumanEval tasks we kept 132 that use only the standard library, contain a branch or a loop, and have at least 3 mutants. We drew 30 of them at random (seed 42). Mutmut created 385 mutants. We removed 24 that never change the result, so every setup is scored on the same 361.

## Limitations

- HumanEval is public, so the models may have seen these functions in training.
- The functions are short. Coverage feedback may help more on longer code.
- The mutants are simple: 95% are caught by at least 9 out of 10 valid test files.
- We tested 30 functions and two small, fast models.
- B1 is accepted only when its tests pass, so its 100% validity is partly by design.
- Our pilot used functions from the same 30. After it we adjusted the agent prompt once, before the main experiment.

Next steps would be longer real-world code, larger models, harder bugs, and an agent that keeps its best valid test file instead of its last one.

## MCP server (optional)

Any MCP client can use our tools: `read_source`, `run_tests`, `get_coverage` and `run_mutation`. The experiments call the tools directly and do not use this server. Docker must be running.

```bash
python scripts/mcp_check.py    # checks the server without an LLM
```

Client configuration, with absolute paths:

```json
{"mcpServers": {"testpilot": {
    "command": "/path/to/testpilot/.venv/bin/python",
    "args": ["/path/to/testpilot/app/mcp_server.py"]}}}
```

## Tests

32 automated tests check the agent rules, the scoring, the statistics and the recorded results. They need no API key and no Docker.

```bash
pip install -r requirements-dev.txt
python -m pytest tests
```

## Project layout

| Folder | Content |
|---|---|
| `testpilot/` | Agent (B0, B1, B2), tools, prompts, evaluation |
| `sandbox/` | Docker image and the script that runs inside it |
| `data/` | The 30 functions and their fixed mutants |
| `eval/` | Experiment runner and analysis |
| `results/` | All recorded runs, generated test files, tables and figures |
| `app/` | Demo and MCP server |
| `tests/` | Automated tests of this project |
| `scripts/` | Small checks and helpers |

## Built with

[LangChain](https://github.com/langchain-ai/langchain), [pytest](https://pytest.org), [Coverage.py](https://coverage.readthedocs.io), [Mutmut](https://github.com/boxed/mutmut), [Streamlit](https://streamlit.io) and the [HumanEval](https://github.com/openai/human-eval) dataset.
