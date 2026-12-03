#!/usr/bin/env python3
"""Field-by-field comparison of two registered runs' records (every JSON, every field), and of the .out files with the
timings removed.   python3 -I tools/c3_run_compare.py data/nve/fable_c3/run4 data/nve/fable_c3/run5"""
import json
import os
import re
import sys
A, B = sys.argv[1:3]
TIMING = re.compile(r"(^|/)(time|build_time)$|/iterations\[\d+\]/t$")


def diff(a, b, p=""):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append((p + "/" + k, "ADDED", ""))
            elif k not in b:
                out.append((p + "/" + k, "REMOVED", ""))
            else:
                out += diff(a[k], b[k], p + "/" + k)
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [(p, "LENGTH", f"{len(a)} {len(b)}")]
        return [z for i, (x, y) in enumerate(zip(a, b)) for z in diff(x, y, f"{p}[{i}]")]
    return [] if a == b and type(a) is type(b) else [(p, "CHANGED", f"{str(a)[:60]} -> {str(b)[:60]}")]


files = sorted(x for x in set(os.listdir(A)) | set(os.listdir(B)) if x.endswith(".json"))
changed = 0
for f in files:
    if not (os.path.exists(f"{A}/{f}") and os.path.exists(f"{B}/{f}")):
        print(f, "ONLY IN ONE RUN")
        changed += 1
        continue
    d = [x for x in diff(json.load(open(f"{A}/{f}")), json.load(open(f"{B}/{f}"))) if not TIMING.search(x[0])]
    print(f, "identical apart from timings" if not d else "")
    for x in d:
        print("    ", *x)
        changed += x[1] in ("CHANGED", "REMOVED", "LENGTH") and not x[0].startswith("/modules")
strip = lambda s: re.sub(r"\[\s*\d+ s\]|\d{4}-\d\d-\d\d \d\d:\d\d:\d\d|run\d/|(?<='t': )[\d.]+", "", s)
for f in sorted(x for x in set(os.listdir(A)) & set(os.listdir(B)) if x.endswith(".out")):
    if strip(open(f"{A}/{f}").read()) != strip(open(f"{B}/{f}").read()):
        print("out differs:", f)
print("fields changed, removed or only in one run (modules aside):", changed)
