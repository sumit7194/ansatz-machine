#!/usr/bin/env python3
"""Near-Kerr phase 1, pilot P-a (NEARKERR_P1_REGISTRATION.md §3): a single-node probe at the worst node of the 0.9
chain's bottom segment [1/10240, 1/5120], at NT 140 and the Laurent order NW given by the environment (250, then 300).
DIAGNOSTIC: it certifies nothing and writes no record in the tree except the result line it appends to its JSONL.

"The worst node": the segment's LOWER end, k = k_c - half (j = n). In F/k^2 mode the binding node is the lower end
(P4R_3_10_4_5_SEAL.md:32), and phase 0 measured exactly that at S2 (worst node j 20 of n 20, logs/probes_S2.log). The
node count n does not matter at j = n (cos(pi) = -1).

PASS (§3, a judgment margin, E5): radius of F/k^2 <= 1e-3 x |F/k^2| at NW 250, with |F/k^2| taken at its LOWER bound
(|midpoint| - radius), the conservative side.
    NVE_SPIN=9/10 R1_R0=1.2639 R1_KC=3/20480 R1_HALF=1/20480 R1_FLOATS=<abs path> R1_RHOS=4 R1_MODE=Fk2
    R1_TOLMODE=rel NK_NT=140 NK_NW=250|300 PY313=... PY314=... <.venv313 python> -I -u scripts/nk_pa.py <out.jsonl>
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_v6p1 as N                         # noqa: E402  (setup only: the segment, V.NT / V.NW; nothing is written)
from flint import acb, arb                  # noqa: E402

V, S6 = N.V, N.S6


def main():
    out = sys.argv[1]
    t0 = time.time()
    k = arb(S6.KC - S6.HALF)                                  # the lower end (j = n); exact rational -> arb
    km = acb(k.mid())
    r = V.evaluate(k, arb(0), S6.REF)
    F = acb(arb(r["F"][0]), arb(r["F"][1]))
    f = F / (km * km)
    rad = max(float(f.real.rad()), float(f.imag.rad()))
    absmid = float(abs(acb(f.real.mid(), f.imag.mid())))
    lower = absmid - rad
    ratio = rad / lower if lower > 0 else float("inf")
    rec = dict(probe="P-a", spin=os.environ["NVE_SPIN"], k=str(k), NT=V.NT, NW=V.NW, stamp=N.STAMP,
               radius_F_over_k2=f"{rad:.4e}", abs_F_over_k2_lower=f"{lower:.6e}", ratio=f"{ratio:.4e}",
               passes_1e_3=bool(ratio <= 1e-3), radius_F=f"{max(float(F.real.rad()), float(F.imag.rad())):.4e}",
               engine_sec=r.get("sec"), sec=round(time.time() - t0, 1), when=time.strftime("%F %T"))
    with open(out, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(f"P-a k {k} NT {V.NT} NW {V.NW}: radius of F/k^2 {rad:.4e}, |F/k^2| >= {lower:.6e}, ratio {ratio:.4e} -> "
          f"{'PASS' if ratio <= 1e-3 else 'NOT PASS'} (1e-3 judgment margin); {rec['sec']} s", flush=True)


if __name__ == "__main__":
    main()
