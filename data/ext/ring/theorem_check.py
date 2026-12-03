#!/usr/bin/env python3
"""Exact checks for the paper (paper_ring/main.tex, sections 3 and 4): exponents of the O1 normal equation at every singular point, symbolically in
(lambda, nu, E), in the generic and in every degenerate case, and Kovacic's degree counts from them. Seconds, exact."""
import itertools
import sympy as sp
x, nu, la, e, r = sp.symbols("x nu lambda e r")          # e = E^2
C2 = la*(la - nu)*(1 + la)/(1 - la)
F = 1 + la*x
G = (1 - x**2)*(1 + nu*x)
L = e*F/(1 - la) - 1
p = sp.Rational(1, 2)*(sp.diff(G, x)/G + sp.diff(F, x)/F + sp.diff(L, x)/L) - 1/(x + 1)
q = (1 - nu)/(2*G*L)*(2*L/(x + 1) - e*la*F/(1 - la)**2 + (x + 1)**2*C2*e/(2*(1 - la)*(1 - nu)*F))
xP = ((1 - la)/e - 1)/la


def exps(sub, pt):
    P, Q = sp.cancel(p.subs(sub)), sp.cancel(q.subs(sub))
    if pt == sp.oo:
        u = sp.symbols("u")
        p0 = sp.cancel(sp.cancel(P.subs(x, 1/u))/u).subs(u, 0); q0 = sp.cancel(sp.cancel(Q.subs(x, 1/u))/u**2).subs(u, 0)
        s = sp.simplify(sp.factor((p0 - 1)**2 - 4*q0))       # discriminant of r(r+1) - p0 r + q0
        return sp.simplify(p0), sp.simplify(q0), s
    pt = sp.sympify(pt).subs(sub)
    p0 = sp.cancel(sp.cancel((x - pt)*P)).subs(x, pt); q0 = sp.cancel(sp.cancel((x - pt)**2*Q)).subs(x, pt)
    p0, q0 = sp.simplify(p0), sp.simplify(q0)
    return p0, q0, sp.simplify((p0 - 1)**2 - 4*q0)            # square of the exponent difference


ALPHA = lambda D2: [sp.Rational(1, 2) + s*sp.sqrt(D2)/2 for s in (1, -1)]


def E2(D2):
    d = sp.sqrt(D2)
    return sorted({sp.simplify(2 + k*d) for k in (0, 2, -2) if sp.simplify(2 + k*d).is_integer})


def E3(D2, n):
    d = sp.sqrt(D2)
    return sorted({sp.simplify(6 + sp.Rational(12*k, n)*d) for k in range(-n//2, n//2 + 1) if sp.simplify(6 + sp.Rational(12*k, n)*d).is_integer}) if d.is_rational else []


def kovacic(D2s, D2inf):
    """D2s: squares of the exponent differences at the finite singular points; returns True if cases 1, 2, 3 are all impossible by degree"""
    c1 = any(sp.simplify(ai - sum(t)).is_integer and sp.simplify(ai - sum(t)) >= 0 for ai in ALPHA(D2inf) for t in itertools.product(*[ALPHA(d) for d in D2s])
             if sp.simplify(sp.im(ai - sum(t))) == 0)
    c2 = any((ei - sum(t)) % 2 == 0 and ei - sum(t) >= 0 for ei in E2(D2inf) for t in itertools.product(*[E2(d) for d in D2s]))
    c3 = False
    for n in (4, 6, 12):
        sets, si = [E3(d, n) for d in D2s], E3(D2inf, n)
        if any(not s for s in sets) or not si:
            continue
        c3 = c3 or max(si) - sum(min(s) for s in sets) >= 0
    return not c1 and not c2 and not c3


def criterion(D2s, D2inf):
    """Lemma 2, inequality (7): sum over finite points of (1 - Re D)/2 > (1 + Re D_inf)/2"""
    re_ = lambda d2: sp.re(sp.sqrt(d2))
    return sum(sp.Rational(1, 2)*(1 - re_(d)) for d in D2s) > sp.Rational(1, 2)*(1 + re_(D2inf))


ok = True


def check(name, v, note=""):
    global ok
    ok &= bool(v); print(("OK   " if v else "FAIL ") + name, note)


q_ = sp.Rational(1, 4)
gen = {}
CASES = [("generic", {}, [-1, 1, -1/nu, -1/la, xP], [q_]*5, q_),
         ("E^2 = 1", {e: 1}, [-1, 1, -1/nu, -1/la], [0, q_, q_, q_], q_),
         ("E^2 = (1-lambda)/(1+lambda)", {e: (1 - la)/(1 + la)}, [-1, 1, -1/nu, -1/la], [q_, -1, q_, q_], q_),
         ("E = 0", {e: 0}, [-1, 1, -1/nu, -1/la], [q_]*4, 0),
         ("static nu = lambda, generic E", {nu: la}, [-1, 1, -1/la, xP], [q_, q_, 0, q_], q_),
         ("static, E^2 = 1", {nu: la, e: 1}, [-1, 1, -1/la], [0, q_, 0], q_),
         ("static, E^2 = (1-lambda)/(1+lambda)", {nu: la, e: (1 - la)/(1 + la)}, [-1, 1, -1/la], [q_, -1, 0], q_),
         ("static, E = 0", {nu: la, e: 0}, [-1, 1, -1/la], [q_, q_, 0], 0)]
for nm, sub, pts, want, winf in CASES:
    got = [exps(sub, pt)[2] for pt in pts]
    gi = exps(sub, sp.oo)[2]
    check(f"{nm}: squared exponent differences {got}, at infinity {gi}", all(sp.simplify(a - b) == 0 for a, b in zip(got, want)) and sp.simplify(gi - winf) == 0)
    den = sp.factor(sp.denom(sp.cancel(sp.together(p.subs(sub))))*sp.denom(sp.cancel(sp.together(q.subs(sub)))))
    facs = {sp.factor(f) for f, _ in sp.factor_list(den, x)[1]}
    roots = {sp.simplify(sp.solve(f, x)[0]) for f in facs}
    check(f"   its poles are exactly the listed points ({len(roots)})", len(roots) == len(pts) and all(any(sp.simplify(a - sp.sympify(b).subs(sub)) == 0 for b in pts) for a in roots))
    check("   Kovacic's three cases fail by degree, so the group is SL(2)", kovacic(want, winf))
    check("   Lemma 2 (inequality (7)) applies", criterion(want, winf))
# controls: the counter must say "possible" where the group is known to be smaller
check("CONTROL four half points (three finite and infinity): cases are possible", not kovacic([q_]*3, q_))
check("CONTROL four finite half points, infinity ordinary (difference 1): possible", not kovacic([q_]*4, 1))
check("CONTROL six points, one with difference 3/2: possible (so exactness matters)", not kovacic([q_]*4 + [sp.Rational(9, 4)], q_))
check("CONTROL five finite half points and an apparent-type point of difference 2: possible", not kovacic([q_]*5 + [4], q_))
check("CONTROL criterion does not apply: four half points", not criterion([q_]*3, q_))
check("CONTROL criterion does not apply: Myers-Perry D = 6 (five of 1/2, one of 3/2, infinity ordinary)", not criterion([q_]*5 + [sp.Rational(9, 4)], 1))
check("CONTROL criterion does not apply: null orbits (difference 1 at -1/lambda; half at -1, 1, -1/nu; infinity 1/2)", not criterion([q_]*3 + [1], q_))
print("VERDICT", "PASS" if ok else "FAIL")
