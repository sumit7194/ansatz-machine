#!/usr/bin/env python3
"""Near-Kerr phase 0 single-node probes (NEARKERR_P0_REGISTRATION.md). Read-only on the production; writes nothing in
the tree (prints only).
  worst NODEF N      from an R70 node file: the node j whose F/k^2 ball (F / k_mid^2, as v6's first()) is widest
  node J N           evaluate node j of the n-node set at the environment's NK_NT / NK_NW (via nk_v6's setup), and
                     print the radius of F/k^2 (as v6: max of the re/im radii of F / k_mid^2) and of F
  gateerr NODEF J N  the region-A engine gate's 50-digit value at node j (its own engine, unchanged), recomputed at
                     mp.dps 80; prints |value(80) - value(50)| for F, tr M0, tr M1 (an estimate of the engine's error)
The segment comes from the environment (NVE_SPIN, R1_R0, R1_KC, R1_HALF, R1_FLOATS, ...), exactly as nk_v6 reads it.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
mode = sys.argv[1]


def radf(F, k):
    from flint import acb
    f = F / (k * k)
    return max(float(f.real.rad()), float(f.imag.rad()))


if mode in ("worst", "node"):
    import nk_v6 as NK                      # noqa: E402  (setup only: the segment, V.NT/V.NW from NK_NT/NK_NW)
    from flint import acb, arb              # noqa: E402
    V, S6 = NK.V, NK.S6
    KC, HALF = S6.KC, S6.HALF

    def node_k(j, n):
        kj = KC + HALF * (arb.pi() * j / n).cos()
        return kj, acb(kj.mid())

if mode == "worst":
    nodef, n = sys.argv[2], int(sys.argv[3])
    best = None
    for ln in open(nodef):
        r = json.loads(ln)
        if f"|n={n}|node" not in r["key"]:
            continue
        j = int(r["key"].split("|node")[1])
        F = acb(arb(r["F"][0]), arb(r["F"][1]))
        _kj, km = node_k(j, n)
        rf = radf(F, km)
        if best is None or rf > best[1]:
            best = (j, rf)
    print(f"worst node j {best[0]} of n {n}: radius of F/k^2 {best[1]:.4e}")

elif mode == "node":
    j, n = int(sys.argv[2]), int(sys.argv[3])
    kj, km = node_k(j, n)
    r = V.evaluate(kj, arb(0), S6.REF)
    F = acb(arb(r["F"][0]), arb(r["F"][1]))
    print(f"node j {j} of n {n}, NT {V.NT}, NW {V.NW}: radius of F/k^2 {radf(F, km):.4e}; radius of F "
          f"{max(float(F.real.rad()), float(F.imag.rad())):.4e}; [{r['sec']} s]")

elif mode == "gateerr":
    import mpmath as mp
    import _nve_spin_scan as S              # noqa: E402  (the gate's engine, mp.dps 50 at import)
    nodef, j, n = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    kcs, halfs = os.environ["R1_KC"], os.environ["R1_HALF"]
    q = lambda s: mp.mpf(s.split("/")[0]) / mp.mpf(s.split("/")[1]) if "/" in s else mp.mpf(s)
    ref = json.load(open(os.path.join(HERE, "..", "data", "nve", "eps", os.environ["R1_FLOATS"])))[kcs]

    def value(dps):
        mp.mp.dps = dps
        kc, half = q(kcs), q(halfs)
        lasso = [mp.mpc(mp.mpf(p[0]), mp.mpf(p[1])) for p in ref["lasso"]]
        lau = S.LauA(mp.mpf(os.environ["R1_R0"]))
        cur = S.kerr_points()
        k = mp.mpc(kc + half * mp.cos(mp.pi * j / n), 0)
        for jj in range(1, 9):
            pr, outer, extras = lau.state(k * jj / 8, cur)
            cur = outer
        return lau.evaluate(pr, outer, extras, lasso)

    v50, v80 = value(50), value(80)
    mp.mp.dps = 80
    print(f"gate engine at node j {j} of n {n}: |value(dps 80) - value(dps 50)| = "
          + ", ".join(f"{nm} {mp.nstr(abs(v80[nm] - v50[nm]), 3)}" for nm in ("F", "T0", "T1")))
