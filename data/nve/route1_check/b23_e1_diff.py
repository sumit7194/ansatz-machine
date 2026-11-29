#!/usr/bin/env python3
"""Addendum B2-3 no-regression: E1 under 664aa5d (b2fix tree) vs E1 under the B2-3 code (b23 tree), FULL-record diff
(rule 127) of the cover JSON, every segment JSON/JSONL and the outcome lines. Excluded, by name only: the code hash,
the base name, file paths, run ids / nonces, timings and timestamps. Prints every difference; exit 0 iff none."""
import glob
import json
import os
import re
import sys

A = "/Users/sumit/Github/conjecture_machine-b2fix"
B = "/Users/sumit/Github/conjecture_machine-b23"
CA, CB = "1b4328bce78abdc1", "fd31a7387e58c897"
SKIP = re.compile(r"^(code|base|run_id|cell_run_id|nonce|t_capd|t_capd_total|t_init|wall|wall_s|elapsed|time|t|t0|t1|"
                  r"started|finished|date|timestamp|ts|seconds|secs|dur|duration|peak_rss|rss|rss_mb|sec|path|file|log)$")   # sec: the per-node timing (run 1 listed only sec diffs)


def norm(x, path=""):
    if isinstance(x, dict):
        return {k: norm(v, f"{path}.{k}") for k, v in x.items() if not SKIP.match(k)}
    if isinstance(x, list):
        return [norm(v, f"{path}[]") for v in x]
    if isinstance(x, str):
        return x.replace(CA, "<CODE>").replace(CB, "<CODE>")
    return x


def diff(a, b, path, out):
    if type(a) is not type(b):
        out.append(f"{path}: type {type(a).__name__} vs {type(b).__name__}"); return
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{path}.{k}: present only in {'B' if k not in a else 'A'}")
            else:
                diff(a[k], b[k], f"{path}.{k}", out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(f"{path}: length {len(a)} vs {len(b)}")
        for i, (u, v) in enumerate(zip(a, b)):
            diff(u, v, f"{path}[{i}]", out)
    elif a != b:
        out.append(f"{path}: {str(a)[:80]} vs {str(b)[:80]}")


def load(p):
    if p.endswith(".jsonl"):
        return [json.loads(l) for l in open(p) if l.strip()]
    return json.load(open(p))


out, n = [], 0
pairs = [("data/nve/route1_check/c2/c2m_E1_cover.json", "data/nve/route1_check/c2/c2m_E1_cover.json")]
for pa in sorted(glob.glob(f"{A}/data/nve/eps/*kc119979o28000h1o4000_{CA}*.json*")):
    rel = os.path.relpath(pa, A)
    pairs.append((rel, rel.replace(CA, CB)))
for ra, rb in pairs:
    pa, pb = os.path.join(A, ra), os.path.join(B, rb)
    if not os.path.exists(pb):
        out.append(f"{rb}: MISSING in B"); continue
    diff(norm(load(pa)), norm(load(pb)), os.path.basename(ra).replace(CA, "<CODE>"), out)
    n += 1
oa = [l.strip() for l in open(f"{A}/data/nve/route1_check/v7/c2m_E1.log") if "OUTCOME" in l or "ENGINE GATE" in l
      or re.match(r"control \w+ rc", l.strip())]
ob = [l.strip() for l in open(f"{B}/data/nve/route1_check/v7/b23logs/e1_noreg.log") if "OUTCOME" in l
      or "ENGINE GATE" in l or re.match(r"control \w+ rc", l.strip())]
strip = lambda s: re.sub(r"peak rss \d+ MB|\[\d+ s\]|\(\d+(\.\d+)? ?s\)", "", s)
if [strip(x) for x in oa] != [strip(x) for x in ob]:
    out.append(f"outcome lines differ:\n  A {oa}\n  B {ob}")
print(f"compared {n} record files and {len(oa)} outcome/gate/control lines")
for d in out:
    print("DIFF", d)
print("E1 NO-REGRESSION:", "IDENTICAL" if not out else f"{len(out)} DIFFERENCES")
sys.exit(0 if not out else 1)
