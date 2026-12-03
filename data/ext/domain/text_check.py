#!/usr/bin/env python3
"""Checks of the sentences added to the paper in version 4 after the second cold read (2026-12-04): the exact bound on the branch
points for 0 < k <= 4, the turning point r_- on the physical lower axis, and the two-line proof that a path crossing the imaginary axis once
below the far pair arrives on another branch. One core, seconds."""
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
K307 = mp.mpf(30)/7
E2 = mp.mpf(16)/25
SPINS = {"3/10": mp.mpf("0.3"), "3/5": mp.mpf("0.6"), "4/5": mp.mpf("0.8"), "9/10": mp.mpf("0.9")}
fails = []


def check(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# 1. Re u <= 1/sqrt(3) for 0 < k <= 4: exact
k = sp.symbols("k", real=True)
al = 90 - 21*k
rew, mod2 = (30 - 9*k)/al, (10 - k)/al
check("2/3 - Re w = (30 - 5k)/(90 - 21k)", sp.simplify(sp.Rational(2, 3) - rew - (30 - 5*k)/al) == 0)
check("(30 - 5k)^2 - (10 - k)(90 - 21k) = 4k^2 (so |w| <= 2/3 - Re w)", sp.expand((30 - 5*k)**2 - (10 - k)*(90 - 21*k) - 4*k**2) == 0)
check("PLANT refused: the same with 1/sqrt(3) replaced by 1/2 fails at k = 1/10",
      not bool(((sp.Rational(1, 2) - rew)**2 - mod2).subs(k, sp.Rational(1, 10)) >= 0))
check("0.9/sqrt(3) < 0.5197 < 0.5641 (the rod end at spin 0.9) and 0.9 a <= 0.81 < 0.85", mp.mpf("0.9")/mp.sqrt(3) < mp.mpf("0.5197") < 1 - mp.sqrt(1 - mp.mpf("0.81")))


def Bu(u, kk):
    w = u*u
    return (90 - 21*kk)*w*w - (60 - 18*kk)*w + (10 - kk)


def c0pp(s, kk, a):
    """the straight branch on the real line, negative"""
    return -2*mp.sqrt(10)/(5*a**3)*mp.sqrt(Bu(s/a, kk))/((s/a)**2 + 1)**3


def cL(z, kk, a):
    """physical lower axis, z < 1 - sqrt(1 - a^2): +int for k < 30/7, the opposite sign at 30/7"""
    sg = -1 if kk == K307 else 1
    pts = [-mp.inf, z - 10, z - 1, z] if z > -2 else [-mp.inf, z - 10, z]
    return sg*mp.quad(lambda s: (z - s)*c0pp(s, kk, a), pts).real


def G1(z, kk, a):
    f0 = 1 - 2*z/(z*z + a*a)
    return E2*(f0**2 + cL(z, kk, a)**2) - f0


# 2. the real zeros of G1 on the lower axis: sign changes on a grid, then refined
lo_all, hi_all = mp.mpf(0), -mp.inf
for s, a in SPINS.items():
    for kk, nm in ((mp.mpf("0.01"), "0.01"), (mp.mpf(2), "2"), (mp.mpf(4), "4"), (K307 - mp.mpf("1e-9"), "30/7 - 1e-9"), (K307, "30/7")):
        top = 1 - mp.sqrt(1 - a*a)
        mp.mp.dps = 20
        zs = [top - mp.mpf("1e-6") - (mp.mpf(60) + top)*mp.mpf(j)/240 for j in range(241)]
        v = [G1(z, kk, a) for z in zs]
        ch = [(zs[i], zs[i + 1]) for i in range(240) if v[i]*v[i + 1] < 0]
        mp.mp.dps = 40
        rs = [mp.findroot(lambda z: G1(z, kk, a), c, solver="anderson", tol=mp.mpf("1e-25")) for c in ch]
        pos = v[0] > 0
        lo_all, hi_all = min([lo_all] + rs), max([hi_all] + rs)
        print(f"spin {s}, k = {nm}: zeros of G1 on (-60, rod end) (grid of 241): {[mp.nstr(r, 7) for r in rs]}; G1 > 0 next to the rod: {bool(pos)}")
        check("   exactly one sign change on the grid, G1 > 0 (P > 0) next to the rod", len(rs) == 1 and pos)
print(f"r_- over these spins and k: from {mp.nstr(lo_all, 6)} to {mp.nstr(hi_all, 6)}")

# 3. a path through a gap on the imaginary axis arrives on a non-real branch
for a in (mp.mpf("0.6"), mp.mpf("0.9")):
    for kk in (mp.mpf("4.02"), mp.mpf("4.1"), mp.mpf("4.28"), K307):
        al_ = 90 - 21*kk
        if kk == K307:
            y1, s_ = 1/mp.sqrt(3), None
        else:
            d = mp.sqrt(240*kk*(kk - 4))
            y1, s_ = mp.sqrt(((18*kk - 60) - d)/(2*al_)), mp.sqrt(((18*kk - 60) + d)/(2*al_))
        pre = -2*mp.sqrt(10)/(5*a**3)
        # lower gap (y1, 1): beta = 2 a int_0^{y1} c0''(i a t) dt, one-signed integrand
        g = lambda t: pre*mp.sqrt(max(mp.re(Bu(mp.mpc(0, t), kk)), mp.mpf(0)))/(1 - t*t)**3
        b1 = 2*a*mp.quad(g, [0, y1])
        check(f"a = {mp.nstr(a, 2)}, k = {mp.nstr(kk, 6)}: integrand one-signed on (0, y1), beta = {mp.nstr(b1, 8)} != 0", all(g(y1*j/50) < 0 for j in range(50)) and b1 < 0)
        paths = [("(y1, 1)", (y1 + 1)/2, b1)]
        if s_ is not None:
            h = lambda t: pre*mp.sqrt(max(mp.re(Bu(mp.mpc(0, t), kk)), mp.mpf(0)))/(1 - t*t)**3
            b2 = 2*a*mp.quad(h, [s_, s_ + 1, s_ + 10, mp.inf])        # the sign of sqrt(B) on this stretch is fixed below by the path test
            check(f"   and on (s, infinity): one-signed, |beta| = {mp.nstr(abs(b2), 8)} != 0", all(h(s_*(1 + mp.mpf(j)/10) + mp.mpf("1e-9")) > 0 for j in range(1, 60)) and abs(b2) > 0)
            paths.append(("(1, s)", (1 + s_)/2, b2))
        # direct continuation through the gap to the real point z = -0.3, with RK-free double Simpson, against i beta z
        for nm, y, b in paths:
            z = mp.mpf("-0.3")
            path = [mp.mpf(4), mp.mpc(4, y), mp.mpc(-4, y), mp.mpc(-4, 0), mp.mpc(z/a)]
            n = 4000
            z0 = path[0]*a
            c1 = -mp.quad(lambda q: c0pp(q, kk, a), [z0, z0 + 1, z0 + 10, mp.inf]); c0 = mp.quad(lambda q: (q - z0)*c0pp(q, kk, a), [z0, z0 + 1, z0 + 10, mp.inf])
            r = mp.sqrt(Bu(path[0], kk)); last = pre*r/(path[0]**2 + 1)**3
            for p, q in zip(path[:-1], path[1:]):
                hh = (q - p)/n; f = [last]
                for j in range(1, n + 1):
                    u = p + hh*j; t = mp.sqrt(Bu(u, kk)); r = t if abs(t - r) <= abs(t + r) else -t
                    f.append(pre*r/(u*u + 1)**3)
                H = hh*a
                for j in range(0, n, 2):
                    c0 = c0 + 2*H*c1 + (2*H)**2*(f[j]/6 + f[j + 1]/3); c1 = c1 + H/3*(f[j] + 4*f[j + 1] + f[j + 2])
                last = f[-1]
            check(f"   gap {nm}: Im c_G(-0.3) = {mp.nstr(mp.im(c0), 9)}, |beta z| = {mp.nstr(abs(b*z), 9)}", abs(abs(mp.im(c0)) - abs(b*z)) < mp.mpf("1e-6")*max(1, abs(b)) and abs(mp.im(c0)) > mp.mpf("1e-9"))
print("VERDICT", "PASS" if not fails else f"FAIL {fails}")
