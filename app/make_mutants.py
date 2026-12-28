"""Runs INSIDE the sandbox: print all valid mutants of a source file as one JSON line.
Uses the same generator as the experiment (data/generate_mutants.py)."""
import json
import sys
from pathlib import Path

from generate_mutants import changed_line, mutants_of

src = Path(sys.argv[1]).read_text()
out = []
for _, m in mutants_of(src):
    line, before, after = changed_line(src, m)
    out.append({"source": m, "line": line, "before": before, "after": after})
print(json.dumps(out))
