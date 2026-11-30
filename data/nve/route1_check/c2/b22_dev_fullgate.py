"""Full self-test (all five Gamma points; e0, e1, ratio and the second-derivative overlap o2) with step =
min(1e-6, (30/7 - k_hi)/1024), at P3/B5, D1, D7, D8, D16, D27. Isolated copy of a2cfe17; read-only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))
import _nve_route1_segment_v7B as B
from flint import acb, arb, fmpq
V = B.V
T = fmpq(30, 7)
segs = {"P3/B5": (fmpq(59979, 14000), fmpq(1, 2000))}
for j in (1, 7, 8, 16, 27):
    d = fmpq(1, 1000 * 2 ** j)
    segs[f"D{j}"] = (T - 3 * d / 2, d / 2)
pts = [B.GAM[j] for j in (1, len(B.GAM) // 4, len(B.GAM) // 2, 3 * len(B.GAM) // 4, len(B.GAM) - 2)]
for name, (kcq, half) in segs.items():
    kc = arb(kcq)
    stq = min(fmpq(1, 10 ** 6), (T - kcq - half) / 1024)
    h = arb(stq)
    lau_c, laud_c = V.laurent(acb(kc)), V.laurent(acb(kc), True)
    lp, lm = V.laurent(acb(kc + h)), V.laurent(acb(kc - h))
    ldp, ldm = V.laurent(acb(kc + h), True), V.laurent(acb(kc - h), True)
    worst = [0.0, 0.0, 0.0]; allok = True
    for zz in pts:
        Z = acb(zz.real, zz.imag)
        D0, D1 = V.c0_at(Z, laud_c)
        cp, cm = V.c0_at(Z, lp), V.c0_at(Z, lm)
        fd0, fd1 = (cp[0] - cm[0]) / (2 * h), (cp[1] - cm[1]) / (2 * h)
        fdq = (V.q_ball(Z, acb(kc + h), lp) - V.q_ball(Z, acb(kc - h), lm)) / (2 * h)
        sup = V.dq_sup(Z, acb(kc), None, lau_c, laud_c)[0]
        e0 = float((D0 - fd0).abs_upper()); e1 = float((D1 - fd1).abs_upper())
        rq = float(fdq.abs_lower()) / float(sup)
        e2 = V.d2kc0(Z, acb(kc))
        dp, dm = V.c0_at(Z, ldp), V.c0_at(Z, ldm)
        f2, f2p = (dp[0] - dm[0]) / (2 * h), (dp[1] - dm[1]) / (2 * h)
        o2 = e2 is not None and bool(e2[0].overlaps(f2 + arb("1e-8") * V.UNIT)) and bool(e2[1].overlaps(f2p + arb("1e-8") * V.UNIT))
        good = e0 < 1e-8 and e1 < 1e-8 and 0.5 < rq <= 1.0000001 and o2
        allok &= good
        worst = [max(worst[0], e0), max(worst[1], e1), max(worst[2], rq)]
        if not good:
            print(f"   {name} z={zz}: e0 {e0:.2e} e1 {e1:.2e} ratio {rq:.10f} o2 {o2}", flush=True)
    print(f"{name}: step {float(stq):.2e}; worst e0 {worst[0]:.2e}, e1 {worst[1]:.2e}, ratio {worst[2]:.10f}; "
          f"self-test {'PASS' if allok else 'FAIL'}", flush=True)
