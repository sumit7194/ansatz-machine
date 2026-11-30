#!/usr/bin/env python3
"""B2-7, read-only: do F3, F2, F1 (each read from its OWN verdict line, "== v6 verdict == spin 3/5|k in [a, b]") fill
the U28 gap exactly, i.e. F3 starts at U27's top 171/40, F3.hi == F2.lo, F2.hi == F1.lo, and F1 ends at P3's bottom
14993/3500 = 30/7 - 1/500? Exact rationals. Exit 0 iff all joins hold and all three are spin 3/5.
    u28_join_check.py AIR_INPUTS_DIR"""
import re
import sys
from fractions import Fraction as Fr

d = sys.argv[1]
iv = {}
for L in ("F1", "F2", "F3"):
    t = open(f"{d}/c2m_{L}.log", errors="replace").read()
    m = re.search(r"== v6 verdict == spin (\S+)\|k in \[(\d+(?:/\d+)?), (\d+(?:/\d+)?)\]", t)
    assert m, L
    iv[L] = (m.group(1), Fr(m.group(2)), Fr(m.group(3)))
    print(f"{L}: spin {iv[L][0]}, k in [{iv[L][1]}, {iv[L][2]}] = [{float(iv[L][1]):.12f}, {float(iv[L][2]):.12f}]")
U27_TOP, P3_BOT = Fr(171, 40), Fr(14993, 3500)
checks = {
    "all spin 3/5": all(v[0] == "3/5" for v in iv.values()),
    "F3.lo == U27 top 171/40": iv["F3"][1] == U27_TOP,
    "F3.hi == F2.lo": iv["F3"][2] == iv["F2"][1],
    "F2.hi == F1.lo": iv["F2"][2] == iv["F1"][1],
    "F1.hi == P3 bottom 14993/3500 (30/7 - 1/500)": iv["F1"][2] == P3_BOT and P3_BOT == Fr(30, 7) - Fr(1, 500),
}
for k, v in checks.items():
    print(f"  {k}: {v}")
ok = all(checks.values())
print("U28 GAP FILLED EXACTLY:" if ok else "NOT FILLED:", ok)
sys.exit(0 if ok else 1)
