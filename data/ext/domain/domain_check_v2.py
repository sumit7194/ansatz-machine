#!/usr/bin/env python3
"""Corrected script for DOMAIN_ARGUMENT.md section 9 (after the cold read of 2026-12-04). domain_check.py and its output
are kept as they ran. One core, under a minute."""
import glob, json, os, re
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
K307 = mp.mpf(30)/7
SPINS = {"3/10": mp.mpf("0.3"), "3/5": mp.mpf("0.6"), "4/5": mp.mpf("0.8"), "9/10": mp.mpf("0.9")}
DELTA = {"3/10": "7.37e-15", "3/5": "1.37e-11", "4/5": "2.4e-10", "9/10": "3.6e-10"}
UC = mp.mpf("0.9")            # the tree's crossing, in units of a, at every spin
fails = []


def check(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def roots_w(k):
    al = 90 - 21*k
    if abs(al) < mp.mpf("1e-25"):
        return [-(10 - k)/(18*k - 60)]
    d = mp.sqrt(mp.mpc(240*k*(k - 4)))
    return [((60 - 18*k) + d)/(2*al), ((60 - 18*k) - d)/(2*al)]


def upper_points(k):
    """finite singular points of c0'' in u, upper half plane (Im > 0); the mirror images by symmetry"""
    pts = [mp.mpc(0, 1)]
    for w in roots_w(k):
        s = mp.sqrt(w)
        for v in (s, -s):
            if mp.im(v) > mp.mpf("1e-30"):
                pts.append(v)
    return pts


def star_max_re(k, uc):
    """the star tree: straight segments from every finite singular point to uc; its largest Re u"""
    return max([uc] + [mp.re(p) for p in upper_points(k)])


# ---- 1. the tree and the rod, all spins
for s, a in SPINS.items():
    inner, outer = 1 - mp.sqrt(1 - a**2), 1 + mp.sqrt(1 - a**2)
    check(f"spin {s}: crossing z = 0.9 a = {mp.nstr(UC*a, 5)} lies inside the rod ({mp.nstr(inner, 4)}, {mp.nstr(outer, 5)})", inner < UC*a < outer)
W, K = sp.symbols("w k")
BS = (90 - 21*K)*W**2 - (60 - 18*K)*W + (10 - K)
check("B > 0 on the real line for 10/3 < k <= 30/7: all three coefficients are >= 0, the last > 0 (exact, linear in k)",
      all(c.subs(K, sp.Rational(10, 3) + sp.Rational(1, 10**9)) >= 0 and c.subs(K, sp.Rational(30, 7)) >= 0 for c in (90 - 21*K, 18*K - 60, 10 - K)))
check("for real k in (4, 30/7] every singular point is imaginary (samples)", all(abs(mp.re(p)) < mp.mpf("1e-30") for q in ("4", "4.05", "4.1", "4.28") for p in upper_points(mp.mpf(q))))

# ---- 2. loops to the right of the tree (real k in [4, 30/7])
mn = mp.inf; n = 0
for f in glob.glob(os.path.join(ROOT, "data/nve/**/*v7B_3_5*.json"), recursive=True):
    for e in json.load(open(f)).values():
        if isinstance(e, dict) and "gam" in e:
            n += 1
            mn = min([mn, mp.mpf(e["bB"])] + [mp.mpf(str(p[0])) for p in e["gam"] + e["lasso"]])
keys = set()
for f in glob.glob(os.path.join(ROOT, "data/nve/**/*v7B_3_5*.json"), recursive=True):
    keys |= {Fr(x) for x, e in json.load(open(f)).items() if isinstance(e, dict) and "gam" in e}
segs = re.findall(r"^\s+(.+?): \[(\S+), (\S+)\]\s+COUNTS", open(os.path.join(ROOT, "data/nve/route1_check/release/coverage_audit_v141.out")).read(), re.M)
check(f"{len(segs)} audited segments, each with a loop entry inside; {n} entries, min Re u = {mp.nstr(mn/mp.mpf('0.6'), 6)}",
      len(segs) == 59 and all(any(Fr(lo) < x < Fr(hi) for x in keys) for _, lo, hi in segs))
clears = lambda uc, lo, ks: all(star_max_re(k, uc) < lo for k in ks)
KS = [mp.mpf(q) for q in ("4", "4.01", "4.1", "4.2", "4.28")] + [K307 - mp.mpf("1e-9"), K307]
check("spin 3/5 region-B loops clear the tree", clears(UC, mn/mp.mpf("0.6"), KS))
check("PLANT refused: a tree crossing at u = 3 does not clear the same loops", not clears(mp.mpf(3), mn/mp.mpf("0.6"), KS))
LOGS = {"3/10": "data/nve/t48b_s4/out_3_10.txt", "3/5": "data/nve/t48b_fixed/out_fixed.txt", "4/5": "data/nve/t48b_spin/out_4_5.txt", "9/10": "data/nve/t48b_spin/out_9_10.txt"}
for s, f in LOGS.items():
    txt = open(os.path.join(ROOT, f)).read()
    lo = min(mp.mpf(v) for v in re.findall(r"K box: Re\(u\) >= \[([\d.]+),", txt))
    check(f"end sliver, spin {s}: enclosure boxes have Re u >= {mp.nstr(lo, 6)} (the certificate's log), clear of the tree", clears(UC, lo, KS))

# ---- 3. c0: the two continuations, squared
PRE = lambda a: -2*mp.sqrt(10)/(5*a**3)


def Bu(u, k):
    w = u*u
    return (90 - 21*k)*w*w - (60 - 18*k)*w + (10 - k)


def cont(path, k, a, steps):
    z0 = path[0]*a
    r0 = lambda s: PRE(a)*mp.sqrt(Bu(s/a, k))/((s/a)**2 + 1)**3
    c1 = -mp.quad(r0, [z0, z0 + 1, z0 + 10, mp.inf])
    c0 = mp.quad(lambda s: (s - z0)*r0(s), [z0, z0 + 1, z0 + 10, mp.inf])
    r = mp.sqrt(Bu(path[0], k)); fv = [PRE(a)*r/(path[0]**2 + 1)**3]
    for p, q in zip(path[:-1], path[1:]):
        h = (q - p)/steps
        g = []
        for j in range(1, steps + 1):
            u = p + h*j
            s = mp.sqrt(Bu(u, k)); r = s if abs(s - r) <= abs(s + r) else -s
            g.append(PRE(a)*r/(u*u + 1)**3)
        f = [fv[-1]] + g; H = h*a
        for j in range(0, steps, 2):
            c0 = c0 + 2*H*c1 + (2*H)**2*(f[j]/6 + f[j + 1]/3)
            c1 = c1 + H/3*(f[j] + 4*f[j + 1] + f[j + 2])
        fv.append(g[-1])
    return c0


def squares_differ(c, d):
    return abs(c**2 - d**2) > mp.mpf("0.5")


a = mp.mpf("0.6"); z = mp.mpf("0.1"); u1 = z/a
for k in (mp.mpf(4), mp.mpf("4.1"), mp.mpf("4.28"), K307):
    far = max([abs(mp.sqrt(w)) for w in roots_w(k)] + [1])
    R = far*mp.mpf("1.5") + 3
    Hp = [mp.mpf(4), mp.mpc(u1)]
    Lp = [mp.mpf(4), mp.mpc(R), mp.mpc(R, R), mp.mpc(-R, R), mp.mpc(-R, 0), mp.mpc(u1)]
    cH, cL = mp.re(cont(Hp, k, a, 2000)), mp.re(cont(Lp, k, a, 2000))
    err = max(abs(cont(Hp, k, a, 1000) - cH), abs(cont(Lp, k, a, 1000) - cL))
    I = mp.quad(lambda s: PRE(a)*mp.sqrt(Bu(s/a, k))/((s/a)**2 + 1)**3, [-mp.inf, -1, 0, 1, mp.inf]).real
    lhs = cH + cL if k == K307 else cH - cL
    f0 = 1 - 2*z/(z*z + a*a); fm = lambda c: f0/(f0**2 + c**2)
    print(f"k = {mp.nstr(k, 8)}: c_H = {mp.nstr(cH, 10)}, c_L = {mp.nstr(cL, 10)}; f0- from c_H {mp.nstr(fm(cH), 5)}, physical {mp.nstr(fm(cL), 5)}; step error {mp.nstr(err, 2)}")
    check(f"   {'c_H + c_L' if k == K307 else 'c_H - c_L'} = -z int c0'' (1e-6)", abs(lhs - (-z*I)) < mp.mpf("1e-6"))
    check("   c_H^2 != c_L^2 (the equation sees c0 only squared), difference > 0.5", squares_differ(cH, cL))
    check("   PLANT refused: the same test on the pair (c_H, -c_H), which v1's test would have passed", not squares_differ(cH, -cH) and abs(cH - (-cH)) > mp.mpf("1e-2"))
    # the lower arc must give the same c_L (single-valuedness round the tree)
    cLo = cont([mp.conj(q) for q in Lp], k, a, 2000)
    check("   round the tree by the lower arc gives the same c_L (1e-6)", abs(cLo - cL) < mp.mpf("1e-6"))
    # cross-check against data/nve/rodend_c0.out (an earlier, separate program): c0 at the lower rod end z = 0.2
    ref = {4: "-4.2108339092", 4.1: "-4.0977251119"}.get(float(k), "3.81358300953" if k == K307 else None)
    if ref:
        e = mp.re(cont(Lp[:-1] + [mp.mpf("0.2")/a], k, a, 2000))
        check(f"   c_L at the lower rod end {mp.nstr(e, 10)} = rodend_c0.out {ref} (1e-6)", abs(e - mp.mpf(ref)) < mp.mpf("1e-6"))
    if 4 < k < K307:
        # a path through a bounded gap (between i and the far point) is another branch: neither c_L nor -c_L
        yg = (1 + far)/2
        Gp = [mp.mpf(4), mp.mpc(4, yg), mp.mpc(-4, yg), mp.mpc(-4, 0), mp.mpc(u1)]
        cG = cont(Gp, k, a, 2000); eG = abs(cont(Gp, k, a, 1000) - cG)
        dif = min(abs(cG - cL), abs(cG + cL))
        print(f"   through the gap at i*{mp.nstr(yg, 4)}: c_G = {mp.nstr(mp.re(cG), 10)} (imag {mp.nstr(mp.im(cG), 3)}), distance to +-c_L {mp.nstr(dif, 3)}, step error {mp.nstr(eG, 2)}")
        check("   the gap path is not the physical branch (distance to +-c_L above 100 x step error)", dif > 100*eG)

# the same comparison at the other spins, at the middle of the piece, k = 30/7 (the only k that all four certificates reach)
for sp_, aa in SPINS.items():
    zz = (1 - mp.sqrt(1 - aa**2))/2
    Rr = mp.mpf(6)
    h_ = mp.re(cont([mp.mpf(4), mp.mpc(zz/aa)], K307, aa, 2000))
    l_ = mp.re(cont([mp.mpf(4), mp.mpc(Rr), mp.mpc(Rr, Rr), mp.mpc(-Rr, Rr), mp.mpc(-Rr, 0), mp.mpc(zz/aa)], K307, aa, 2000))
    f0 = 1 - 2*zz/(zz*zz + aa*aa); fm = lambda c: f0/(f0**2 + c**2)
    print(f"spin {sp_}, k = 30/7, z = {mp.nstr(zz, 4)}: c_H = {mp.nstr(h_, 8)}, c_L = {mp.nstr(l_, 8)}, f0- {mp.nstr(fm(h_), 5)} against {mp.nstr(fm(l_), 5)} (physical)")
    check(f"   spin {sp_}: relative difference of the squares above 10 percent", abs(h_**2 - l_**2) > mp.mpf("0.1")*l_**2)

# ---- 4. spin 9/10, the chain's square
a9 = mp.mpf("0.9"); lo_S = mp.mpf("0.85"); rod = 1 - mp.sqrt(1 - a9**2)
mx = max(a9*mp.re(p) for j in range(0, 4001) for p in upper_points(mp.mpf("1.895") + (mp.mpf(4) - mp.mpf("1.895"))*j/4000))
print(f"spin 9/10: largest Re z of a branch point on k in [1.895, 4]: {mp.nstr(mx, 6)}; rod inner end {mp.nstr(rod, 6)}; the square has Re z > 0.85")
check("crossing 0.81 is right of every branch point and of the rod end, and left of the square", mx < mp.mpf("0.81") and rod < mp.mpf("0.81") < lo_S)
check("PLANT refused: the printed crossing z = a = 0.9 is inside the square", not a9 < lo_S)
for s, aa in SPINS.items():
    big = max(aa*mp.re(p) for j in range(0, 401) for p in upper_points(mp.mpf("2.895") + (mp.mpf(4) - mp.mpf("2.895"))*j/400))
    check(f"spin {s}: tree in Re z <= {mp.nstr(max(big, UC*aa), 4)} < 0.85 on k in [2.895, 4]", max(big, UC*aa) < lo_S)

# ---- 5. main.tex: "free of c0's singularities" on the half-plane
p395 = max(mp.re(p) for p in upper_points(mp.mpf("3.95")))
check(f"k = 3.95 has a branch point with Re u = {mp.nstr(p395, 4)} > 0: the half-plane is not free of them", p395 > mp.mpf("0.2"))
mxr = mp.mpf(0); angmin = mp.pi
for i in range(0, 121):
    for j in range(-60, 61):
        kk = mp.mpc(mp.mpf("3.95") + (K307 - mp.mpf("1e-12") - mp.mpf("3.95"))*i/120, mp.mpf("0.25")*j/60)
        for w in roots_w(kk):
            v = mp.sqrt(w)
            v = v if mp.re(v) >= 0 else -v
            mxr = max(mxr, mp.re(v))
print(f"counts' rectangle [3.95, 30/7 - 1e-12] x [-1/4, 1/4] i (grid 121 x 121): largest Re u of a branch point = {mp.nstr(mxr, 4)}")
check("the half-plane is not free of branch points for complex k on that rectangle", mxr > 1)
kc = K307 - mp.mpf("1e-12") + mp.mpc(0, "1e-12")
far = max((abs(mp.re(mp.sqrt(w))) for w in roots_w(kc)))
print(f"   the grid value depends on the grid: at the rectangle's point k = 30/7 - 1e-12 + 1e-12 i it is {mp.nstr(far, 4)}")
bad = 0
for i in range(0, 121):
    for j in range(-60, 61):
        kk = mp.mpc(mp.mpf("3.95") + (K307 - mp.mpf("1e-12") - mp.mpf("3.95"))*i/120, mp.mpf("0.25")*j/60)
        for w in roots_w(kk):
            v = mp.sqrt(w); v = v if mp.re(v) >= 0 else -v
            if mp.re(v)*mp.mpf("0.6") > mp.mpf("1.4") and abs(mp.im(v))*mp.mpf("0.6") < mp.mpf("0.6"):
                bad += 1
print(f"   grid points with a branch point in Re z > 1.4, |Im z| < 0.6 at spin 3/5 (where the real-k loops are): {bad}")

# ---- 6. the size of the far pair at the sliver's lower end
for s, d in DELTA.items():
    L = 21*mp.mpf(d)
    print(f"spin {s}: at k = 30/7 - {d} the far pair is at |u| = {mp.nstr(mp.sqrt(max(-mp.re(w) for w in roots_w(K307 - mp.mpf(d)))), 4)} (sqrt(17.14/L) = {mp.nstr(mp.sqrt(mp.mpf(120)/7/L), 4)})")
print("VERDICT", "PASS" if not fails else f"FAIL {fails}")
