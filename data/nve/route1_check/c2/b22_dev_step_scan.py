"""Development diagnostic for addendum B2-2 (read-only, isolated copy of a2cfe17): the self-test with the scaled step
step = min(1e-6, (30/7 - k_hi)/64) at D8, D16, D27 (and B5/P3), reporting truncation and enclosure radii.
Env (for module import only): the D8 segment's; k values are passed explicitly."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))
import _nve_route1_segment_v7B as B
from flint import acb, arb, fmpq
V = B.V
T = fmpq(30, 7)
segs = {"P3/B5": (fmpq(59979, 14000), fmpq(1, 2000))}
for j in range(1, 28):
    d = fmpq(1, 1000 * 2 ** j)
    segs[f"D{j}"] = (T - 3 * d / 2, d / 2)
pts = [B.GAM[j] for j in (1, len(B.GAM) // 2)]
for name, (kcq, half) in segs.items():
    kc = arb(kcq)
    khi = kcq + half
    dist = T - khi
    step_q = min(fmpq(1, 10 ** 6), dist / 1024)
    for label, stq in (("scaled/1024", step_q),):
        h = arb(stq)
        if not (kcq + stq <= T):
            print(f"{name} {label}: step {float(stq):.2e} crosses 30/7 -> the c0 constructor would refuse")
            continue
        lau_c, laud_c = V.laurent(acb(kc)), V.laurent(acb(kc), True)
        lp, lm = V.laurent(acb(kc + h)), V.laurent(acb(kc - h))
        for zz in pts[:1]:
            Z = acb(zz.real, zz.imag)
            D0, D1 = V.c0_at(Z, laud_c)
            cp, cm = V.c0_at(Z, lp), V.c0_at(Z, lm)
            fd0 = (cp[0] - cm[0]) / (2 * h)
            fdq = (V.q_ball(Z, acb(kc + h), lp) - V.q_ball(Z, acb(kc - h), lm)) / (2 * h)
            sup = V.dq_sup(Z, acb(kc), None, lau_c, laud_c)[0]
            e0 = float((D0 - fd0).abs_upper())
            rq = float(fdq.abs_lower()) / float(sup)
            print(f"{name} {label}: dist {float(dist):.2e}, step {float(stq):.2e}: |D0-FD| <= {e0:.2e} "
                  f"(rad c0(k+h) {float(cp[0].rad()):.1e}, rad FD {float(fd0.rad()):.1e}); ratio {rq:.10f}; "
                  f"{'PASS' if e0 < 1e-8 and 0.5 < rq <= 1.0000001 else 'FAIL'}", flush=True)
