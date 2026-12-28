"""Generate a FIXED mutant set for every selected function (run once).

We use mutmut 2.x's mutation operators to enumerate all mutants of solution.py
and save each one as a complete source file:
    data/functions/<task>/mutants/m000.py, m001.py, ...
plus data/functions/<task>/mutants/index.json describing each mutant.

Invalid mutants (that do not compile) and duplicates are dropped here.
Equivalent mutants (that no test can kill) are handled later, consistently
for all configurations.
"""
import hashlib
import json
import shutil
from pathlib import Path

from mutmut import Context, list_mutations, mutate

ROOT = Path(__file__).resolve().parent / "functions"


def mutants_of(source):
    ids = list_mutations(Context(source=source))
    seen = {hashlib.sha1(source.encode()).hexdigest()}
    for mid in ids:
        new_src, n = mutate(Context(source=source, mutation_id=mid))
        if n == 0:
            continue
        h = hashlib.sha1(new_src.encode()).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        try:
            compile(new_src, "solution.py", "exec")
        except SyntaxError:
            continue
        yield mid, new_src


def changed_line(a, b):
    for i, (x, y) in enumerate(zip(a.splitlines(), b.splitlines()), 1):
        if x != y:
            return i, x.strip(), y.strip()
    return None, "", ""


def main():
    total = 0
    for d in sorted(ROOT.iterdir()):
        src = (d / "solution.py").read_text()
        out = d / "mutants"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir()
        index = []
        for i, (mid, new_src) in enumerate(mutants_of(src)):
            name = f"m{i:03d}.py"
            (out / name).write_text(new_src)
            line, before, after = changed_line(src, new_src)
            index.append({"id": name, "line": line, "before": before, "after": after})
        (out / "index.json").write_text(json.dumps(index, indent=1))
        total += len(index)
        print(f"{d.name:<16} {len(index):>3} mutants")
    print(f"TOTAL {total}")


if __name__ == "__main__":
    main()
