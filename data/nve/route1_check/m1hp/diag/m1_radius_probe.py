"""READ-ONLY probe: where does the reference point ball's F radius come from? At E19 L0_0's centre, report the radii of
M0, M1 entries, T0, T1, F, and the field's c0 radius at the base point and at the walk's end; optionally at a higher ctx.prec."""
import json, os, sys, time
sys.path.insert(0, "scripts")
import _nve_c2m as M
from flint import acb, arb, ctx
V, S6 = M.V, M.S6
import _nve_route1_proto as P
prec = int(sys.argv[1]) if len(sys.argv) > 1 else 256
ctx.prec = prec
if len(sys.argv) > 2: V.NT = int(sys.argv[2])
print("NT", V.NT)
C = json.load(open(os.environ["M1HP_COVER"]))
cell = C["cells"]["L0_0"]; ex = cell["exact"]
f_ = lambda t: arb(int(t.split()[0])) * arb(2) ** int(t.split()[1])
k = acb(f_(ex["re"]), f_(ex["im"])); k = acb(k.real.mid(), k.imag.mid())
t0 = time.time()
lau = V.laurent(k)
ref = S6.REF
sing = [complex(float(p[0]), float(p[1])) for p in ref["points"]]
lasso = [complex(float(p[0]), float(p[1])) for p in ref["lasso"]]
M0, n0 = V.walk(V.circle_vertices(), k, lau, sing)
M1, n1 = V.walk(lasso, k, lau, sing)
rad = lambda z: max(float(z.real.rad()), float(z.imag.rad()))
mag = lambda z: float(abs(z).mid())
print(f"prec {prec}; steps {n0},{n1}; {time.time()-t0:.1f}s")
for nm, Mx in (("M0", M0), ("M1", M1)):
    print(nm, [f"|{mag(e):.3e}| r {rad(e):.2e}" for row in Mx for e in row])
Cm = P.mmul(P.mmul(M1, M0), P.mmul(P.minv(M1), P.minv(M0)))
F = Cm[0][0] + Cm[1][1] - 2
print("det M0", P.mmul(M0,[[acb(1),acb(0)],[acb(0),acb(1)]])[0][0]*M0[1][1]-M0[0][1]*M0[1][0])
print("F", F, "rad", rad(F))
fld = lau.field
print("field cache size", len(fld.cache), "base c0 rad", rad(fld.cache[0]["c0"]), "c0p rad", rad(fld.cache[0]["c0p"]))
print("max field c0 rad over cache", max(rad(s["c0"]) for s in fld.cache), "c0p", max(rad(s["c0p"]) for s in fld.cache))
