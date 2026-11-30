"""READ-ONLY coverage audit for the release (the Bridge's item 3), run on THIS tree's committed evidence only: which real k in [4, 30/7] at spin 3/5 (E = 4/5) are covered by an interval
certificate, from each segment's OWN verdict line ('== v6 verdict == spin 3/5|k in [a, b]'), in exact rationals.
A segment counts only if its log shows the full bar (CERTIFIED with verdict rc 0, M2F/M2T0/M2T1 rc 3, M4 rc 1, gate
n/n, M1 PASS -- the old M1 for segments graded by it, the new M1 for E19+ per m1hp/fullbar_chain_E1_E27.out).
The end sliver (30/7 - delta0, 30/7] is taken from the rigour-fix result (delta0 = 1.3728776e-11 at 3/5, E = 0.8),
and checked again with the independent S2 cross-check value 1.32869e-11.
    coverage_audit.py  V7_DIR  V7_DIR  B25_DIR  V7_DIR  FULLBAR_CHAIN  [FULLBAR_U28]   (all inside this tree)
v1.4.1: with the optional FULLBAR_U28 table, the B2-7 segments F3, F2, F1 (which split U28) are read the same way."""
import re
import sys
from fractions import Fraction as Fr

check_v7, b2_v7, b25, air, chain = sys.argv[1:6]


def verdict_interval(path):
    t = open(path, errors="replace").read()
    m = re.search(r"== v6 verdict == spin (\S+)\|k in \[(\d+(?:/\d+)?), (\d+(?:/\d+)?)\]", t)
    assert m, f"no verdict interval in {path}"
    spin = m.group(1)
    lo, hi = Fr(m.group(2)), Fr(m.group(3))
    bar = ("OUTCOME: CERTIFIED" in t and re.search(r"(?m)^verdict rc 0$", t) is not None
           and all(f"control {p} rc {r}" in t for p, r in (("M2F", 3), ("M2T0", 3), ("M2T1", 3), ("M4", 1)))
           and re.search(r"ENGINE GATE B: (\d+)/\1 ", t) is not None)
    m1 = re.search(r"C2-M control M1 \S+: (\w+)", t)
    return spin, lo, hi, bar, (m1.group(1) if m1 else None)


passed_chain = {ln.split(":")[0] for ln in open(chain) if re.match(r"E\d+: PASSED", ln)}
segs = []
for i in range(0, 28):
    L = f"U{i:02d}"
    p = f"{check_v7}/c2m_{L}.log"
    if i == 15:
        p, L = f"{b2_v7}/c2m_Pmid.log", "U15=Pmid"
    try:
        sp, lo, hi, bar, m1 = verdict_interval(p)
    except (AssertionError, OSError) as e:
        segs.append((L, None, None, False, f"no certificate ({e.__class__.__name__})")); continue
    segs.append((L, lo, hi, bar and m1 == "PASS" and sp == "3/5", f"spin {sp}, bar {bar}, M1 {m1}"))
segs.append(("U28", None, None, False, "STOPPED (cover not accepted): no verdict"))
# v1.4.1 (B2-7): F3, F2, F1 split U28; each counts only with its full-bar PASSED line (new M1) in the 6th argument
if len(sys.argv) > 6:
    passed_f = {ln.split(":")[0] for ln in open(sys.argv[6]) if re.match(r"F\d: PASSED", ln)}
    for L in ("F3", "F2", "F1"):
        sp, lo, hi, bar, m1 = verdict_interval(f"{air}/c2m_{L}.log")
        segs.append((L, lo, hi, bar and sp == "3/5" and L in passed_f,
                     f"spin {sp}, verdict-bar {bar}, full-bar table {'PASSED' if L in passed_f else 'NOT'} (B2-7)"))
sp, lo, hi, bar, m1 = verdict_interval(f"{b2_v7}/b2_B5.log")
segs.append(("P3 (B5, fixed code)", lo, hi, bar and m1 == "PASS" and sp == "3/5", f"spin {sp}, bar {bar}, M1 {m1}"))
for j in range(1, 28):
    L = f"E{j}"
    p = f"{b25}/verdict_b25_E23_POSTRESULT.log" if j == 23 else (f"{b2_v7}/c2m_{L}.log" if j % 2 else f"{air}/c2m_{L}.log")
    sp, lo, hi, bar, m1 = verdict_interval(p)
    ok = bar and sp == "3/5" and L in passed_chain
    segs.append((L, lo, hi, ok, f"spin {sp}, verdict-bar {bar}, full-bar table {'PASSED' if L in passed_chain else 'NOT'}"
                 + (" (verdict stage POST-RESULT)" if j == 23 else "")))
END = Fr(30, 7)
for name, d0 in (("rigour-fix delta0", Fr("1.3728776e-11")), ("S2 cross-check delta0", Fr("1.32869e-11"))):
    print(f"\n=== coverage of [4, 30/7] at spin 3/5, sliver from the {name} = {float(d0):.6e} ===")
    cov = sorted([(lo, hi, n) for n, lo, hi, ok, _ in segs if ok and lo is not None], key=lambda x: x[0])
    cov.append((END - d0, END, "end sliver (open at its lower end)"))
    pos, gaps = Fr(4), []
    for lo, hi, n in cov:
        if lo > pos:
            gaps.append((pos, lo))
        pos = max(pos, hi)
    if pos < END:
        gaps.append((pos, END))
    for g in gaps:
        print(f"  GAP: [{g[0]} , {g[1]}]  = [{float(g[0]):.12f}, {float(g[1]):.12f}], width {float(g[1] - g[0]):.6e}")
    e27 = [s for s in segs if s[0] == "E27"][0]
    print(f"  E27 top end 30/7 - {float(END - e27[2]):.6e}; sliver bottom 30/7 - {float(d0):.6e}: "
          f"{'OVERLAP (joined)' if e27[2] > END - d0 else 'NOT JOINED'}, by a factor {float(d0 / (END - e27[2])):.3f}")
print("\n=== segments ===")
for n, lo, hi, ok, why in segs:
    print(f"  {n}: {'[' + str(lo) + ', ' + str(hi) + ']' if lo is not None else '-'}  {'COUNTS' if ok else 'does NOT count'}  ({why})")
# contiguity inside the chain, exactly
ch = [s for s in segs if s[0].startswith("P3") or s[0].startswith("E")]
breaks = [(a[0], b[0]) for a, b in zip(ch, ch[1:]) if a[2] != b[1]]
print(f"\nP3..E27 consecutive endpoints equal exactly: {not breaks} {breaks}")
