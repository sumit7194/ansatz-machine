#!/usr/bin/env python3
"""Isolation (the Bridge's ask, 2026-12-03): which line moved homotopy_eta_sup at spin 3/10 between run3 and run4?
homotopy_check is re-executed from its own source with ONE line changed, at every grid radius of cert_3_10.json.
    NVE_SPIN=3/10 C3_R0=1.1492 C3_U0=0.7 python -I data/nve/fable_c3/post_result/a3_homotopy_factor.py"""
import inspect
import json
import os
import sys
H = os.path.dirname(os.path.abspath(__file__))
G = os.path.dirname(H)
sys.path.insert(0, os.path.join(G, "..", "..", "..", "scripts"))
import _nve_c3_certify as C     # noqa: E402
src = inspect.getsource(C.homotopy_check)
LINE = "sups.append(etaT(box(zc, up_float(r) * 1.0000001)).abs_upper())"
assert src.count(LINE) == 1
VAR = dict(run4_as_coded=LINE,
           factor_1=LINE.replace(" * 1.0000001", " * 1"),
           line_reverted=LINE.replace("up_float(r) * 1.0000001", "float(r.upper())"))
r3 = json.load(open(os.path.join(G, "run3", "cert_3_10.json")))["grid"]
r4 = json.load(open(os.path.join(G, "run4", "cert_3_10.json")))["grid"]
mc = C.matching_constants()
tT = C.target_float(C.Fraction(1, 320))
hl = 0.002
idx = [i for i in range(len(r3)) if "homotopy_eta_sup" in r3[i]]
for name, ln in VAR.items():
    ns = dict(C.__dict__)
    exec(src.replace(LINE, ln), ns)
    m3 = m4 = 0
    for i in idx:
        v = ns["homotopy_check"](mc, r4[i]["t"], tT, hl)["eta_sup"]
        m3 += v == r3[i]["homotopy_eta_sup"]
        m4 += v == r4[i]["homotopy_eta_sup"]
        if r3[i]["homotopy_eta_sup"] != r4[i]["homotopy_eta_sup"]:
            print(f"{name}: grid {i}, t = {r4[i]['t']!r}: {v!r}; run3 {r3[i]['homotopy_eta_sup']!r} ({'same' if v == r3[i]['homotopy_eta_sup'] else 'rel %.2e' % ((v - r3[i]['homotopy_eta_sup']) / v)});"
                  f" run4 {r4[i]['homotopy_eta_sup']!r} ({'same' if v == r4[i]['homotopy_eta_sup'] else 'rel %.2e' % ((v - r4[i]['homotopy_eta_sup']) / v)})", flush=True)
    print(f"{name}: equals run3 at {m3} and run4 at {m4} of {len(idx)} grid radii", flush=True)
