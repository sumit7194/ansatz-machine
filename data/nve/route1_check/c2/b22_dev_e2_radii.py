"""Amendment-1 development check (isolated copy): radii of e2 = d2kc0 enclosures and of the FD second derivative,
the type/radius of dq_sup's value, and fdq's abs_lower/abs_upper, at P3, E8 and E27 with the scaled step."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))
import _nve_route1_segment_v7B as B
from flint import acb, arb, fmpq, ctx
V = B.V
print("ctx.prec", ctx.prec)
T = fmpq(30, 7)
segs = {"P3": (fmpq(59979, 14000), fmpq(1, 2000))}
for j in (8, 27):
    d = fmpq(1, 1000 * 2 ** j)
    segs[f"E{j}"] = (T - 3 * d / 2, d / 2)
pts = [B.GAM[j] for j in (1, len(B.GAM) // 2)]
for name, (kcq, half) in segs.items():
    kc = arb(kcq)
    h = arb(min(fmpq(1, 10 ** 6), (T - kcq - half) / 1024))
    lau_c, laud_c = V.laurent(acb(kc)), V.laurent(acb(kc), True)
    lp, lm = V.laurent(acb(kc + h)), V.laurent(acb(kc - h))
    ldp, ldm = V.laurent(acb(kc + h), True), V.laurent(acb(kc - h), True)
    for zz in pts:
        Z = acb(zz.real, zz.imag)
        sup = V.dq_sup(Z, acb(kc), None, lau_c, laud_c)[0]
        fdq = (V.q_ball(Z, acb(kc + h), lp) - V.q_ball(Z, acb(kc - h), lm)) / (2 * h)
        e2 = V.d2kc0(Z, acb(kc))
        dp, dm = V.c0_at(Z, ldp), V.c0_at(Z, ldm)
        f2, f2p = (dp[0] - dm[0]) / (2 * h), (dp[1] - dm[1]) / (2 * h)
        print(f"{name} z={zz}: sup type {type(sup).__name__} rad {float(sup.rad()) if hasattr(sup,'rad') else 'n/a'}; "
              f"fdq abs_lower/upper {float(fdq.abs_lower()):.12e} / {float(fdq.abs_upper()):.12e}, sup {float(sup):.12e}; "
              f"rad e2 {float(e2[0].rad()):.2e}, {float(e2[1].rad()):.2e}; rad f2 {float(f2.rad()):.2e}; "
              f"|e2-f2| upper {float((e2[0]-f2).abs_upper()):.2e}, {float((e2[1]-f2p).abs_upper()):.2e}; "
              f"|mid diff| {float(abs(e2[0].mid()-f2.mid())):.2e}", flush=True)
