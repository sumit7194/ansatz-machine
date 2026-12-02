"""K2 of the k^3 certificate plan (data/nve/fable_c3/CERT_PLAN.md §5): the location of the true zero of F near
k = -c2/c3 at the control spin 227/250, by the 50-digit engine (the region-A pipeline of scripts/fable_c3_engine.py,
circle R0 = 13/10), measured BEFORE the certificate runs. Secant iteration from k0 = -c2/c3 (c2, c3 from
data/nve/fable_c3/formula.jsonl) and k0 (1 + 1/100); stops when |dk| < 1e-25 |k|. Also checks F is O(k^2) at the
origin side (|F(k0/2)| > 0) and records |F| at the zero.
    NVE_SPIN=227/250 python -I -u scripts/fable_c3_zero227.py     (writes data/nve/fable_c3/zero_227_250.json)"""
import json
import os
import sys
import time

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _nve_spin_scan as S      # noqa: E402  (sets mp.dps = 50, E = 4/5, spin from NVE_SPIN)

assert S.SPIN == "227/250", "K2 is registered at spin 227/250"
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nve", "fable_c3")
fr = [json.loads(l) for l in open(os.path.join(D, "formula.jsonl")) if json.loads(l)["spin"] == S.SPIN][-1]
D = os.environ.get("C3_RUNDIR") or D                          # where this run writes its zero (inputs stay in fable_c3/)
c2, c3 = mp.mpc(*fr["c2"]), mp.mpc(*fr["c3"])
lau = S.LauA(mp.mpf(13) / 10)
st = S.kerr_points()
t0 = time.time()


def F(k):
    pr, outer, extras = lau.state(k, st)
    lasso, g = lau.loops(pr, outer, extras)
    if not g["ok"]:
        raise RuntimeError(f"geometry guard failed at k = {k}")
    return lau.evaluate(pr, outer, extras, lasso)["F"]


k0 = -c2 / c3
ka, kb = k0, k0 * (1 + mp.mpf(1) / 100)
Fa, Fb = F(ka), F(kb)
hist = []
for it in range(30):
    kc = kb - Fb * (kb - ka) / (Fb - Fa)
    ka, Fa = kb, Fb
    kb, Fb = kc, F(kc)
    hist.append(dict(it=it, k=[mp.nstr(kb.real, 30), mp.nstr(kb.imag, 30)], absF=mp.nstr(abs(Fb), 5),
                     t=round(time.time() - t0, 1)))
    print(hist[-1], flush=True)
    if abs(kb - ka) < mp.mpf(10) ** -25 * abs(kb):
        break
Fh = F(k0 / 2)
rec = dict(spin=S.SPIN, k0=[mp.nstr(k0.real, 20), mp.nstr(k0.imag, 20)], zero=[mp.nstr(kb.real, 40), mp.nstr(kb.imag, 40)],
           abs_zero=mp.nstr(abs(kb), 30), absF_at_zero=mp.nstr(abs(Fb), 5), absF_at_half_k0=mp.nstr(abs(Fh), 10),
           iterations=hist, time=round(time.time() - t0, 1))
with open(os.path.join(D, "zero_227_250.json"), "w") as fh:
    json.dump(rec, fh, indent=1)
print(f"zero at |k| = {mp.nstr(abs(kb), 20)}; |F| there {mp.nstr(abs(Fb), 3)}; |F(k0/2)| {mp.nstr(abs(Fh), 5)}", flush=True)
