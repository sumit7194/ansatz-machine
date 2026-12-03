#!/usr/bin/env python3
"""Records of checks stated in the paper (main.tex, sections 3, 4 and 6) that had been made without being kept. Written and run on
4 December 2026 AFTER the checks were first made; not predictions. The numbers are evidence only; no proof uses them.
(A) the transverse block: b, m, Omega, kappa from the inverse metric, exactly. (B) the exponents of the normal equation of six-dimensional Myers-Perry (one
spin, theta = pi/2) at one parameter set. (C) loops round -1, x_P and 1 alone: from the saved matrices of run2 and rerun (six cases with p_phi = 0),
and computed here at three further parameter sets.          python data/ext/ring/paper_checks.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sympy as sp
import mpmath as mp
import ring_test as T
ok = True


def check(name, v, note=""):
    global ok
    ok &= bool(v)
    print(("OK   " if v else "FAIL ") + name, note, flush=True)


# ---- A
x, y, la, nu, E, C, r = sp.symbols("x y lambda nu E C rho", positive=True)
F = lambda s: 1 + la*s
G = lambda s: (1 - s**2)*(1 + nu*s)
om, pre = C*(1 + y)/F(y), F(x)/(x - y)**2
g = sp.zeros(5)                                        # t, x, y, phi, psi
g[0, 0] = -F(y)/F(x); g[0, 4] = g[4, 0] = F(y)/F(x)*om
g[4, 4] = -F(y)/F(x)*om**2 - pre*G(y)/F(y)
g[1, 1], g[2, 2], g[3, 3] = pre/G(x), -pre/G(y), pre*G(x)/F(x)
gi = g.inv().applyfunc(sp.factor)
Y = -1 - r**2
at0 = lambda e, k=0: sp.simplify(sp.diff(sp.cancel(e.subs(y, Y)), r, k).subs(r, 0)/sp.factorial(k))
kap = (1 - nu)/sp.sqrt(1 - la)
b = (x + 1)**2*(1 - nu)/(2*F(x))
check("A: coefficient of p_rho^2 is b", sp.simplify(at0(sp.cancel(gi[2, 2].subs(y, Y)/(4*r**2))) - b) == 0)
check("A: coefficient of p_psi^2, with p_psi = kappa l, is b/rho^2", sp.simplify(kap**2*at0(sp.cancel(gi[4, 4].subs(y, Y)*r**2)) - b) == 0)
check("A: Omega (the p_t p_psi term, p_t = -E)", sp.simplify(-E*kap*at0(gi[0, 4]) - C*E*(x + 1)**2/(2*sp.sqrt(1 - la)*F(x))) == 0)
L = E**2*F(x)/(1 - la) - 1
A0 = (x + 1)**2*G(x)/F(x)
m = 2*L/(x + 1) - E**2*la*F(x)/(1 - la)**2 + (x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x))
check("A: A0", sp.simplify(at0(gi[1, 1]) - A0) == 0)
check("A: m (the rho^2 terms of g^xx p_x^2 + g^tt E^2 on the orbit)", sp.simplify(at0(gi[1, 1], 2)*L/A0 + at0(gi[0, 0], 2)*E**2 - m) == 0)
check("A: PLANT 2C^2 in m is refused", sp.simplify(at0(gi[1, 1], 2)*L/A0 + at0(gi[0, 0], 2)*E**2 - m - (x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x))) != 0)

# ---- B
R, c = sp.symbols("R c")
a_, m_, E_ = sp.Rational(3, 4), sp.Rational(5, 2), sp.Rational(5, 4)
Sg, s2 = R**2 + a_**2*c**2, 1 - c**2
h = sp.Matrix([[-1 + m_/(R*Sg), -m_*a_*s2/(R*Sg)], [-m_*a_*s2/(R*Sg), (R**2 + a_**2)*s2 + m_*a_**2*s2**2/(R*Sg)]]).inv()
grr, gcc, W = (R**2 + a_**2 - m_/R)/Sg, s2/Sg, sp.cancel(h[0, 0]*E_**2)
ser = lambda e, k: sp.cancel(sp.diff(e, c, k).subs(c, 0)/sp.factorial(k))
a0, a1, bb, w0, w1 = ser(grr, 0), ser(grr, 2), ser(gcc, 0), ser(W, 0), ser(W, 2)
Pi = sp.cancel(-1 - w0)
p = sp.cancel(sp.diff(sp.cancel(a0*Pi/bb**2), R)/sp.cancel(a0*Pi/bb**2)/2)
q = sp.cancel((a1/a0*Pi + w1)*bb/(a0*Pi))
num = sp.factor_list(sp.denom(sp.cancel(p*R)), R)[1]
half = [f for f, _ in num if sp.degree(f, R) == 5]
check("B: one irreducible quintic of singular points", len(half) == 1)
f5 = half[0]
resid = sp.rem(sp.numer(sp.cancel(p*f5)) - sp.Rational(1, 2)*sp.diff(f5, R)*sp.denom(sp.cancel(p*f5)), f5, R)
dbl = sp.rem(sp.numer(sp.cancel(q*f5**2)), f5, R)
check("B: at its five roots residue of p = 1/2 and no double pole of q (difference 1/2)", resid == 0 and dbl == 0)
P0, Q0 = sp.cancel(R*p).subs(R, 0), sp.cancel(R**2*q).subs(R, 0)
check("B: at R = 0 the squared difference is 9/4", (P0 - 1)**2 - 4*Q0 == sp.Rational(9, 4))
u = sp.symbols("u")
Pi_, Qi_ = sp.cancel(sp.cancel(p.subs(R, 1/u))/u).subs(u, 0), sp.cancel(sp.cancel(q.subs(R, 1/u))/u**2).subs(u, 0)
check("B: at infinity the squared difference is 1 (ordinary)", (Pi_ - 1)**2 - 4*Qi_ == 1)

# ---- C
mp.mp.dps = 50
fin = [2, -2, 1, -1, 0, mp.sqrt(2), -mp.sqrt(2), (1 + mp.sqrt(5))/2, -(1 + mp.sqrt(5))/2, (mp.sqrt(5) - 1)/2, -(mp.sqrt(5) - 1)/2]


def dense(MxP, Mm1, M1):
    A, B = T.mul(MxP, Mm1), T.mul(Mm1, M1)
    Fv = T.tr(T.comm(A, B)) - 2
    good = abs(Fv) > mp.mpf("1e-10") and abs(T.tr(A)) > mp.mpf("1e-10") and min(abs(T.tr(B) - f) for f in fin) > mp.mpf("1e-10")
    return bool(good), mp.nstr(Fv, 8)


def xP_of(la, E):
    return float(((1 - la)/E**2 - 1)/la)


num_ = lambda s: mp.mpmathify(s.replace(" ", "").strip("()"))
S = sp.Rational
SAVED = [("run2", "O1 E = 5/4", S(3, 5), S(5, 4)), ("run2", "O1 E = 4/5", S(3, 5), S(4, 5))]
SAVED += [("rerun", f"{nm} O1 E = {e}", l_, e) for nm, l_ in (("balanced", S(301, 949)), ("unbalanced", S(3, 4))) for e in (S(7, 5), S(9, 10))]
for d, key, l_, e in SAVED:
    cs = json.load(open(os.path.join(HERE, d, "result.json")))["cases"][key]
    pts = [float(mp.re(num_(s))) for s in cs["points"]]
    Ms = [[[num_(v) for v in row] for row in M] for M in cs["M"]]
    pick = lambda t: Ms[min(range(len(pts)), key=lambda i: abs(pts[i] - t))]
    v, Fv = dense(pick(xP_of(l_, e)), pick(-1.0), pick(1.0))
    check(f"C: {d} {key}: loops round x_P, -1, 1 generate a dense group", v, f"F = {Fv}")
T.REC = dict(checks=[], cases={})
for nu_, l_, e in ((S(7, 20), S(3, 5), S(4, 5)), (S(7, 20), S(3, 5), S(13, 10)), (S(1, 2), S(1, 2), S(4, 5))):
    C2 = l_*(l_ - nu_)*(1 + l_)/(1 - l_)
    X = T.x
    FF, GG = 1 + l_*X, (1 - X**2)*(1 + nu_*X)
    LL = e**2*FF/(1 - l_) - 1
    pp = sp.cancel(sp.Rational(1, 2)*(sp.diff(GG, X)/GG + sp.diff(FF, X)/FF + sp.diff(LL, X)/LL) - 1/(X + 1))
    qq = sp.cancel((1 - nu_)/(2*GG*LL)*(2*LL/(X + 1) - e**2*l_*FF/(1 - l_)**2 + (X + 1)**2*C2*e**2/(2*(1 - l_)*(1 - nu_)*FF)))
    r_ = T.monodromies(T.nform(pp, qq, X), X, 50, 130, mp.mpf("0.4"), 1j)
    pts = [float(mp.re(s)) for s in r_["S"]]
    pick = lambda t: r_["M"][min(range(len(pts)), key=lambda i: abs(pts[i] - t))]
    v, Fv = dense(pick(xP_of(l_, e)), pick(-1.0), pick(1.0))
    check(f"C: (nu, lambda) = ({nu_}, {l_}), E = {e}: dense; closure and determinant gates", v and r_["closure"] < mp.mpf("1e-30") and r_["det"] < mp.mpf("1e-40"),
          f"F = {Fv}, closure {mp.nstr(r_['closure'], 3)}, det {mp.nstr(r_['det'], 3)}")
check("C: CONTROL two loops only (the words in one product) commute", T.dist(T.comm(T.mul(pick(-1.0), pick(1.0)), T.mul(T.mul(pick(-1.0), pick(1.0)), T.mul(pick(-1.0), pick(1.0)))), T.ID) < mp.mpf("1e-25"))
print("VERDICT", "PASS" if ok else "FAIL")
