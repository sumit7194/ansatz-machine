#!/usr/bin/env python3
"""Script part of DOMAIN_ARGUMENT.md section 6 (a)-(d). One core, seconds."""
import glob, json, os
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
fails = []


def check(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# (a) symbolic
w, k = sp.symbols("w k")
B = (90 - 21*k)*w**2 - (60 - 18*k)*w + (10 - k)
check("discriminant = 240 k (k - 4)", sp.expand(sp.discriminant(B, w) - 240*k*(k - 4)) == 0)
check("B at k = 4 is 6 (w + 1)^2", sp.expand(B.subs(k, 4) - 6*(w + 1)**2) == 0)
check("B at k = 30/7 is linear, root -1/3", sp.solve(B.subs(k, sp.Rational(30, 7)), w) == [sp.Rational(-1, 3)])
S, Pr = (60 - 18*k)/(90 - 21*k), (10 - k)/(90 - 21*k)
check("root sum < 0 and product > 0 on [4, 30/7) (exact samples and signs)",
      all(S.subs(k, v) < 0 and Pr.subs(k, v) > 0 for v in [4, sp.Rational(41, 10), sp.Rational(42, 10), sp.Rational(427, 100), sp.Rational(3, 1)*sp.Rational(10, 7) - sp.Rational(1, 10**6)]))
check("numerators/denominator have fixed sign there", 60 - 18*4 < 0 and 10 - sp.Rational(30, 7) > 0 and 90 - 21*4 > 0)
wm = B.subs(w, -1)
check("B(-1) = 160 - 40 k: one root each side of w = -1 for k > 4 (y1 < 1 < y2)", sp.expand(wm - (160 - 40*k)) == 0)

# (b) loops
a = {"3/10": mp.mpf("0.3"), "3/5": mp.mpf("0.6"), "4/5": mp.mpf("0.8"), "9/10": mp.mpf("0.9")}
n = 0; mn = mp.inf; kmin, kmax = None, None
for f in glob.glob(os.path.join(ROOT, "data/nve/**/*v7B_3_5*.json"), recursive=True):
    d = json.load(open(f))
    for key, e in d.items():
        if not isinstance(e, dict) or "gam" not in e:
            continue
        pts = [mp.mpf(str(p[0])) for p in e["gam"] + e["lasso"]] + [mp.mpf(e["bB"])]
        m = min(pts); mn = min(mn, m); n += 1
print(f"region B, spin 3/5: {n} floats entries, min Re z over all loop vertices and bases = {mp.nstr(mn, 8)}")
check("every spin 3/5 region-B loop vertex has Re z > a = 0.6", n > 0 and mn > mp.mpf("0.6"))
# every segment that the published coverage audit counts must have a floats entry with its k inside the segment
from fractions import Fraction as Fr
import re
keys = set()
for f in glob.glob(os.path.join(ROOT, "data/nve/**/*v7B_3_5*.json"), recursive=True):
    keys |= {Fr(x) for x, e in json.load(open(f)).items() if isinstance(e, dict) and "gam" in e}
segs = re.findall(r"^\s+(.+?): \[(\S+), (\S+)\]\s+COUNTS", open(os.path.join(ROOT, "data/nve/route1_check/release/coverage_audit_v141.out")).read(), re.M)
miss = [nm for nm, lo, hi in segs if not any(Fr(lo) < x < Fr(hi) for x in keys)]
print(f"audit: {len(segs)} counted segments; without a loop entry inside: {miss}")
check("every counted segment has its loops among the entries", len(segs) == 28 + 3 + 1 + 27 and not miss)
for s, g in (("3/10", "geo_3_10"), ("3/5", "geo_3_5"), ("4/5", "geo_4_5"), ("9/10", "geo_9_10")):
    d = json.load(open(os.path.join(ROOT, "data/nve/t48b_spin", g + ".json")))
    ur, ui, ut = mp.mpf(d["end_up_re"]), mp.mpf(d["end_up_im"]), mp.mpf(d["end_utp"])
    h = mp.mpf("0.49")*ui if s != "3/5" else mp.mpf("0.044")
    # sliver: squares about u_p+- of half-side h; the rectangle about the turning point. Spin 3/5 uses [2.90, 3.10]
    lo = min(ur - h, ut - h if s != "3/5" else mp.mpf("2.90"))
    print(f"end sliver, spin {s}: min Re u >= {mp.nstr(lo, 6)} (u_0 is further right)")
    check(f"end sliver, spin {s}: Re u > 1", lo > 1)

# (c) the two branches on the real axis
A = mp.mpf("0.6")
PRE = -2*mp.sqrt(10)/(5*A**3)


def c0pp(u, kk, root):                     # c0'' as a function of z, u = z/a, root = value of sqrt(B) on this sheet
    return PRE*root/(u*u + 1)**3


def Bu(u, kk):
    ww = u*u
    return (90 - 21*kk)*ww*ww - (60 - 18*kk)*ww + (10 - kk)


def continue_root(path, kk, steps=4000):
    """continue sqrt(B) along a polygon in u starting with the positive root; returns (points, roots)"""
    u0 = path[0]; r = mp.sqrt(Bu(u0, kk)); us, rs = [u0], [r]
    for p, q in zip(path[:-1], path[1:]):
        for j in range(1, steps + 1):
            u = p + (q - p)*mp.mpf(j)/steps
            s = mp.sqrt(Bu(u, kk))
            r = s if abs(s - rs[-1]) <= abs(s + rs[-1]) else -s
            us.append(u); rs.append(r)
    return us, rs


def integrate_path(path, kk, steps=4000):
    """from +inf along the real axis to path[0], then along path: c0 and c0' (double integral by Simpson on c0'')."""
    zz0 = path[0]*A
    c1 = -mp.quad(lambda s: c0pp(s/A, kk, mp.sqrt(Bu(s/A, kk))), [zz0, zz0 + 1, zz0 + 10, mp.inf])
    c0 = mp.quad(lambda s: (s - zz0)*c0pp(s/A, kk, mp.sqrt(Bu(s/A, kk))), [zz0, zz0 + 1, zz0 + 10, mp.inf])
    us, rs = continue_root(path, kk, steps)
    f = [c0pp(u, kk, r) for u, r in zip(us, rs)]
    # each leg separately, Simpson with 2 panels per pair of steps: c0' and c0 by double Simpson (Taylor for c0 via c0' at panel ends)
    idx = 0
    for p, q in zip(path[:-1], path[1:]):
        h = (q - p)*A/steps
        for j in range(0, steps, 2):
            f0, f1, f2 = f[idx + j], f[idx + j + 1], f[idx + j + 2]
            # quadratic interpolant of c0'' on [0, 2h]: integrals exact
            c0 = c0 + 2*h*c1 + (2*h)**2*(f0/6 + f1/3)       # int_0^{2h} (2h - s) f ds for the quadratic through f0, f1, f2
            c1 = c1 + h/3*(f0 + 4*f1 + f2)
        idx += steps
    return c0, c1


for kk in (mp.mpf(4), mp.mpf("4.1"), mp.mpf("4.28"), mp.mpf(30)/7):
    z1 = mp.mpf("0.1"); u1 = z1/A
    y2 = mp.mpf(0)
    al = 90 - 21*kk
    far = mp.sqrt(((18*kk - 60) + mp.sqrt(240*kk*(kk - 4)))/(2*al)) if abs(al) > mp.mpf("1e-20") else mp.mpf(1)
    R = max(far, 1)*mp.mpf("1.5") + 3
    cH = integrate_path([mp.mpf(4), mp.mpc(u1)], kk)[0]                         # straight, through u = 1 on the real line
    cL = integrate_path([mp.mpf(4), mp.mpc(R), mp.mpc(R, R), mp.mpc(-R, R), mp.mpc(-R, 0), mp.mpc(u1)], kk)[0]  # round the tree
    I = mp.quad(lambda s: c0pp(s/A, kk, mp.sqrt(Bu(s/A, kk))), [-mp.inf, -1, 0, 1, mp.inf])
    print(f"k = {mp.nstr(kk, 8)}: c_H(0.1) = {mp.nstr(mp.re(cH), 12)}, c_L(0.1) = {mp.nstr(mp.re(cL), 12)} (round T_k), imag {mp.nstr(abs(mp.im(cL)), 3)}; -z*int c0'' = {mp.nstr(-z1*I, 12)}")
    d = mp.re(cH) - mp.re(cL)
    if abs(90 - 21*kk) > mp.mpf("1e-20"):
        check("c_H - c_L equals -z int c0'' (1e-6)", abs(d - (-z1*I)) < mp.mpf("1e-6"))
    check("PLANT refused: c_H = c_L", abs(d) > mp.mpf("1e-2"))
# (d) planted tree through u = 3: the criterion "every loop vertex lies to the right of the crossing" must refuse it
check("PLANT refused: a tree crossing the line at u = 3 is not cleared by the loops", not (mn/mp.mpf("0.6") > 3))
print("VERDICT", "PASS" if not fails else f"FAIL {fails}")
