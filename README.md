# TestPilot

An LLM agent for automated unit test generation (CMPE 490 Term Project).

Team: Mehmet Sefa Göksu, Sena Coşkun

## Layout
- `sandbox/`  – Docker image that runs generated tests (no network, CPU/memory limits)
- `data/`     – the 30 selected HumanEval functions and their fixed mutant sets
- `testpilot/`– tools and agent (B0 / B1 / B2)
- `eval/`     – experiment runner and analysis
- `tests/`    – automated tests of this project
- `results/`  – raw results (CSV), tables and plots
- `app/`      – demo app (`streamlit_app.py`) and MCP server (`mcp_server.py`)

## Build the sandbox
    docker build -t testpilot-sandbox sandbox/

## MCP server (optional)
Lets any MCP client (e.g. Claude Desktop) use our tools: `read_source`, `run_tests`, `get_coverage`, `run_mutation`.
The experiments do not use it. Docker must be running.

    pip install -r requirements.txt
    python scripts/mcp_check.py        # checks the server without an LLM

Client configuration (use absolute paths):

    {"mcpServers": {"testpilot": {
        "command": "/path/to/testpilot/.venv/bin/python",
        "args": ["/path/to/testpilot/app/mcp_server.py"]}}}

## Tests
Checks the agent rules, the scoring, the statistics and the recorded results. No API key and no Docker needed.

    pip install -r requirements-dev.txt
    python -m pytest tests

The recorded experiments were made with the code tagged `v1-experiments`.
