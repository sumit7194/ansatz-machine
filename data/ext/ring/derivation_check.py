#!/usr/bin/env python3
"""Symbolic check of the hand derivation in RING_REGISTRATION.md (normal variational equations only).
No monodromy, no group, no Ricci tensor. It starts from the metric components, inverts the 5x5 matrix itself,
and compares with the formulas written by hand. R = 1, mu = 1."""
import sympy as sp
x, y, lam, nu, E, pph, pps, C = sp.symbols("x y lambda nu E p_phi p_psi C")
z = sp.symbols("z")                       # transverse squared radius
F = lambda s: 1 + lam*s
G = lambda s: (1 - s**2)*(1 + nu*s)
om = C*(1 + y)/F(y)
pre = F(x)/(x - y)**2
# coordinates t, x, y, phi, psi
g = sp.zeros(5)
g[0, 0] = -F(y)/F(x); g[0, 4] = g[4, 0] = F(y)/F(x)*om
g[4, 4] = -F(y)/F(x)*om**2 - pre*G(y)/F(y)
g[1, 1] = pre/G(x); g[2, 2] = -pre/G(y); g[3, 3] = pre*G(x)/F(x)
gi = g.inv().applyfunc(sp.factor)
W = sp.together(gi[0, 0]*E**2 - 2*gi[0, 4]*E*pps + gi[4, 4]*pps**2 + gi[3, 3]*pph**2)
Axx, Ayy = gi[1, 1], gi[2, 2]
ok = lambda name, e: print("OK  " if sp.simplify(e) == 0 else "BAD ", name)


def nve(Along, Aperp, sub, var, Wfun):
    """H = (Along p^2 + Aperp p_perp^2 + W)/2, perp coordinate = sub(z), z = r^2. Returns p, q of r'' + p r' + q r = 0."""
    pc, d = sub                            # perp coordinate name, its value in z
    al = Along.subs(pc, d); w = Wfun.subs(pc, d)
    kin = sp.simplify(Aperp.subs(pc, d)/sp.diff(d, z)**2/(4*z))   # p_perp^2 -> p_r^2/(4 z (dd/dz)^2)
    b = sp.factor(sp.limit(sp.simplify(kin), z, 0))
    a0 = sp.factor(al.subs(z, 0)); a1 = sp.factor(sp.diff(al, z).subs(z, 0))
    w0 = sp.factor(sp.limit(sp.cancel(w), z, 0)); w1 = sp.factor(sp.limit(sp.cancel(sp.diff(sp.cancel(w), z)), z, 0))
    Pi = sp.factor(-1 - w0)
    c = a1/a0*Pi + w1
    s2 = sp.factor(a0*Pi/b**2)
    p = sp.diff(sp.log(s2), var)/2
    return sp.together(p), sp.factor(c*b/(a0*Pi)), s2, Pi


# orbit 1 and 2: y = -1, p_psi = 0, p_phi general
p, q, s2, Pi = nve(Axx, Ayy, (y, -1 - z), x, W.subs(pps, 0))
L = E**2*F(x)/(1 - lam) - 1
N = (1 - x)*(1 + nu*x)*L - (x + 1)*pph**2
ok("y=-1: Pi", Pi - N/((1 - x)*(1 + nu*x)))
ok("y=-1: sigma^2 ~ F N/(1+x)", sp.diff(sp.simplify(s2/(F(x)*N/(1 + x))), x))
qh = (1 - nu)/(2*(1 + x)*N)*(2*L/(x + 1) - E**2*lam*F(x)/(1 - lam)**2 + (x + 1)**2*C**2*E**2/(2*(1 - lam)*(1 - nu)*F(x)))
ok("y=-1: q", q - qh)
# orbit 3: x = +1, p_phi = 0, p_psi = 0
p3, q3, s3, Pi3 = nve(Ayy, Axx, (x, 1 - z), y, W.subs({pps: 0, pph: 0}))
Q2 = (1 + nu*y)*(E**2*(1 + lam) - F(y)) + E**2*C**2*(1 - y**2)/(1 + lam)
ok("x=+1: sigma^2 ~ (1+y) Q2/(F (1-y))", sp.diff(sp.simplify(s3/((1 + y)*Q2/(F(y)*(1 - y)))), y))
c3 = (-2/(1 - y) + lam/(1 + lam))*(E**2*(1 + lam)/F(y) - 1) + E**2*lam/F(y)
ok("x=+1: q", q3 + c3*(1 + nu)*F(y)/(2*(1 - y**2)*Q2))


def exps(P, Q, v, pt):
    r = sp.symbols("r")
    if pt == sp.oo:
        u = sp.symbols("u"); Pu = sp.cancel(P.subs(v, 1/u)/u); Qu = sp.cancel(Q.subs(v, 1/u)/u**2)
        return sp.solve(sp.expand(r*(r + 1) - Pu.subs(u, 0)*r + Qu.subs(u, 0)), r)
    P0 = sp.cancel((v - pt)*P).subs(v, pt); Q0 = sp.cancel((v - pt)**2*Q).subs(v, pt)
    return sp.solve(sp.expand(r*(r - 1) + P0*r + Q0), r)


R_ = sp.Rational
num = {lam: R_(3, 5), nu: R_(1, 3), C: R_(4, 5), E: R_(5, 4), pph: 0}
xP = ((1 - lam)/E**2 - 1)/lam
P1, Q1 = sp.cancel(p.subs(num)), sp.cancel(q.subs(num))
print("y=-1, p_phi=0, nu=1/3, lam=3/5, E=5/4: denominators", sp.factor(sp.denom(P1)), "|", sp.factor(sp.denom(Q1)))
for pt in (-1, 1, -1/nu, -1/lam, xP, sp.oo):
    pv = pt if pt == sp.oo else sp.sympify(pt).subs(num)
    print("   exponents at", pv, exps(P1, Q1, x, pv))
P3, Q3 = sp.cancel(p3.subs(num)), sp.cancel(q3.subs(num))
print("x=+1, same: denominators", sp.factor(sp.denom(P3)), "|", sp.factor(sp.denom(Q3)))
for pt in (-1, 1, -1/num[lam], -1/num[nu], sp.oo):
    print("   exponents at", pt, exps(P3, Q3, y, pt))
for rt in sp.roots(sp.Poly(Q2.subs(num), y)):
    P0 = sp.cancel(P3); print("   zero of Q2", rt)
