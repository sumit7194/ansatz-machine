"""READ-ONLY: E23's real verdict ALARMed "proved M below a sample". For each of the 8 ellipse samples (the points v6's
verdict uses: k = KC + HALF*Re(ell_pt(j, rho)) + i HALF*Im(ell_pt(j, rho)), evaluated at their mid), compare |X| with
the cover's proved M: the stored NT 70 ball (from the verdict's node file) and a recomputed NT 140 ball.
Classes: above (|X| lower > M: a contradiction), OVERLAP (undecidable), below (decided). Writes nothing in the tree.
env: the segment's own (as m1hp/run.sh sets it), plus M1HP_COVER and E23_NODEF (the verdict's node jsonl)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "scripts"))
import _nve_c2m as M          # noqa: E402
from flint import acb, arb    # noqa: E402

V, S6 = M.V, M.S6
QS = ("F", "T0", "T1")
C = json.load(open(os.environ["M1HP_COVER"]))
Ms = [arb(x) for x in C["M"]]
old = {}
for ln in open(os.environ["E23_NODEF"]):
    d = json.loads(ln)
    if "ellipse" in d["key"]:
        old[d["key"].split("|")[-1]] = d


def cls(a, m):
    lo, up = a.abs_lower(), a.abs_upper()
    return ("above" if lo > m else "OVERLAP" if up > m else "below") + f" (M - |X|lo {float(m - lo):.2e}, |X|up - M {float(up - m):.2e})"


for j in range(8):
    tag = f"ellipse{j}/8 rho={float(M.RHO)}"
    tt = V.ell_pt(j, M.RHO)
    kre, kim = M.KC + M.HALF * arb(tt.real), M.HALF * arb(tt.imag)
    o = old[tag]
    v70 = [acb(arb(o[q][0]), arb(o[q][1])) for q in QS]
    k = acb(kre.mid(), kim.mid())
    assert acb(arb(o["k"][0]), arb(o["k"][1])).overlaps(k), "the stored sample is not at this point"
    V.NT = 140
    r = V.evaluate(kre, kim, S6.REF)
    V.NT = 70
    v140 = [acb(arb(r[q][0]), arb(r[q][1])) for q in QS]
    print(f"{tag} [{r['sec']} s]")
    for m, q in enumerate(QS):
        print(f"   {q}: NT 70 {cls(v70[m], Ms[m])}; NT 140 {cls(v140[m], Ms[m])}; NT 140 inside NT 70: "
              f"{v70[m].contains(v140[m])}")
