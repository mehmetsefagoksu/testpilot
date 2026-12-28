"""Check the MCP server without any LLM: start it like a client does, list its tools and call them.

    python scripts/mcp_check.py
"""
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).resolve().parent.parent / "app" / "mcp_server.py"
SOURCE = '''def ticket_price(age):
    """Children under 12 pay 50, everyone else pays 100."""
    if age < 12:
        return 50
    return 100
'''
WRONG = "from solution import *\n\ndef test_child():\n    assert ticket_price(5) == 40\n"
WEAK = ("from solution import *\n\ndef test_child():\n    assert ticket_price(5) == 50\n\n"
        "def test_adult():\n    assert ticket_price(30) == 100\n")
STRONG = WEAK + ("\ndef test_boundary():\n    assert ticket_price(11) == 50\n    assert ticket_price(12) == 100\n")


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], env=dict(os.environ))
    async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        names = [t.name for t in (await session.list_tools()).tools]
        print("Tools:", ", ".join(names))
        ok = sorted(names) == ["get_coverage", "read_source", "run_mutation", "run_tests"]

        async def step(title, tool, expected, **args):
            nonlocal ok
            text = (await session.call_tool(tool, args)).content[0].text
            good = expected in text
            ok = ok and good
            print(f"\n[{'OK' if good else 'FAILED'}] {title}\n{text.strip()[:700]}")

        await step("A wrong test is reported", "run_tests", "0/1 passed", source_code=SOURCE, test_code=WRONG)
        await step("Weak tests still reach full coverage", "get_coverage", "Line coverage: 100.0%",
                   source_code=SOURCE, test_code=WEAK)
        await step("... but miss injected bugs", "run_mutation", "Missed bugs", source_code=SOURCE, test_code=WEAK)
        await step("Boundary tests catch them all", "run_mutation", "Mutation score: 100.0%",
                   source_code=SOURCE, test_code=STRONG)
    print("\nMCP server works." if ok else "\nSomething is wrong, see FAILED above.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
