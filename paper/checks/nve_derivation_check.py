"""
Independent check of the axis NVE for stationary axisymmetric vacuum (Weyl-Papapetrou).
  ds^2 = -f (dt - w dphi)^2 + f^{-1} [ e^{2g} (drho^2 + dz^2) + rho^2 dphi^2 ]
Hamiltonian H = (1/2) g^{ab} p_a p_b, constraint H = -mu^2/2, affine parameter lam
(lam = proper time tau for mu = 1).  p_t = -E, p_phi = L_z = 0.
Prints PASS/FAIL per identity.
"""
import sympy as sp

results = []
def check(name, expr_is_zero):
    ok = bool(expr_is_zero)
    results.append((name, ok))
    print(("PASS" if ok else "FAIL"), "-", name)

def iszero(e):
    return sp.simplify(sp.expand(e)) == 0

t, rho, z, ph = sp.symbols('t rho z phi', real=True)
X = [t, rho, z, ph]
F = sp.Function('F')(rho, z); W = sp.Function('W')(rho, z); G = sp.Function('G')(rho, z)
g = sp.zeros(4)
g[0, 0] = -F; g[0, 3] = g[3, 0] = F*W; g[3, 3] = -F*W**2 + rho**2/F
g[1, 1] = g[2, 2] = sp.exp(2*G)/F
gi = sp.simplify(g.inv())

# ---------------------------------------------------------------- 1. inverse metric / H
pt, pr, pz, pp, E, mu = sp.symbols('p_t p_rho p_z p_phi E mu')
P_ = [pt, pr, pz, pp]
H_full = sum(gi[a, b]*P_[a]*P_[b] for a in range(4) for b in range(4))/2
H_claim = (F*sp.exp(-2*G)*(pr**2 + pz**2) - pt**2/F + (F/rho**2)*(pp + W*pt)**2)/2
check("1a  H = 1/2[f e^{-2g}(p_rho^2+p_z^2) - p_t^2/f + (f/rho^2)(p_phi + w p_t)^2]",
      iszero(H_full - H_claim))
check("1b  det of (t,phi) block = -rho^2", iszero((g[0,0]*g[3,3]-g[0,3]**2) + rho**2))

# ---------------------------------------------------------------- 2. Ricci near the axis
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
          - sp.diff(g[b, c], X[d])) for d in range(4))/2) for c in range(4)]
         for b in range(4)] for a in range(4)]
def Ric(b, c):
    return sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
               + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4))
               for a in range(4))
Rgen = {(b, c): Ric(b, c) for b in range(4) for c in range(b, 4)}

f0, f2, f4, w2, w4, g2, g4, chi0 = [sp.Function(n)(z) for n in
                                    'f0 f2 f4 w2 w4 g2 g4 chi0'.split()]
ser = {F: f0 + f2*rho**2 + f4*rho**4, W: w2*rho**2 + w4*rho**4, G: g2*rho**2 + g4*rho**4}
Rs = {}
for k, v in Rgen.items():
    e = sp.expand(sp.series(v.subs(ser).doit(), rho, 0, 3).removeO())
    Rs[k] = e
check("2a  Ricci regular on axis: no rho^-2, rho^-1 terms in any component",
      all(sp.simplify(Rs[k].coeff(rho, n)) == 0 for k in Rs for n in (-2, -1)))
eq_tt = Rs[(0, 0)].coeff(rho, 0)
eq_zz = Rs[(2, 2)].coeff(rho, 0)
eq_rz = Rs[(1, 2)].coeff(rho, 1)
sol_f2 = sp.solve(eq_tt, f2)[0]
sol_g2 = sp.solve(eq_zz.subs(f2, sol_f2), g2)[0]
d = lambda e, n=1: sp.diff(e, z, n)
f2_rel = (d(f0)**2 - f0*d(f0, 2))/(4*f0) - f0**3*w2**2
g2_rel = -d(f0)**2/(8*f0**2) - f0**2*w2**2/2
check("2b  R_tt|axis = 0  =>  f2 = (f0'^2 - f0 f0'')/(4 f0) - f0^3 w2^2", iszero(sol_f2 - f2_rel))
check("2c  R_zz|axis = 0  =>  g2 = -f0'^2/(8 f0^2) - f0^2 w2^2/2", iszero(sol_g2 - g2_rel))
check("2d  R_rhorho|axis and R_phiphi leading term are the same condition as R_tt",
      iszero((Rs[(1, 1)].coeff(rho, 0)*f0**2 - eq_tt)) and
      iszero(Rs[(3, 3)].coeff(rho, 2)*f0**2 - eq_tt))
check("2e  R_rhoz at O(rho) vanishes identically once f2, g2 are inserted (z-quadrature consistent)",
      iszero(eq_rz.subs({f2: f2_rel, g2: g2_rel}).doit()))

# Ernst route, with twist potential defined by  f^2 w_rho = rho chi_z,  f^2 w_z = -rho chi_rho
#   axis: chi0' = 2 f0^2 w2
f2E = (d(f0)**2 - d(chi0)**2 - f0*d(f0, 2))/(4*f0)
g2E = -(d(f0)**2 + d(chi0)**2)/(8*f0**2)
tw = {d(chi0): 2*f0**2*w2}
check("2f  Ernst Re part on axis f0(4 f2 + f0'') = f0'^2 - chi0'^2 agrees with Ricci (chi0' = 2 f0^2 w2)",
      iszero(f2E.subs(tw) - f2_rel))
# gamma quadrature g_rho = rho/(4 f^2) [f_rho^2 - f_z^2 + chi_rho^2 - chi_z^2] at leading order
chi2 = sp.Function('chi2')(z)
fS = f0 + f2*rho**2; cS = chi0 + chi2*rho**2
quad = rho/(4*fS**2)*(d(fS.diff(rho)*0+fS.diff(rho), 0)**2 - d(fS)**2 + cS.diff(rho)**2 - d(cS)**2)
lead = sp.series(quad, rho, 0, 2).removeO().coeff(rho, 1)
check("2g  gamma quadrature at O(rho): 2 g2 = -(f0'^2 + chi0'^2)/(4 f0^2), agrees with Ricci",
      iszero(lead/2 - g2E) and iszero(g2E.subs(tw) - g2_rel))
# full (not near-axis) field equations behind the Ernst form, from the Ricci tensor itself
lap = lambda h: sp.diff(rho*sp.diff(h, rho), rho)/rho + sp.diff(h, z, 2)
grad2 = lambda h: sp.diff(h, rho)**2 + sp.diff(h, z)**2
ErnRe = F*lap(F) - grad2(F) + F**4*grad2(W)/rho**2
OmEq = sp.diff(F**2*sp.diff(W, rho)/rho, rho) + sp.diff(F**2*sp.diff(W, z)/rho, z)
check("2h  R_tt = e^{-2g}/(2) [f lap f - (grad f)^2 + f^4 (grad w)^2/rho^2]  (Ernst Re part, chi_z = f^2 w_rho/rho)",
      iszero(sp.simplify(2*sp.exp(2*G)*Rgen[(0, 0)] - ErnRe)))
ratio = sp.simplify((Rgen[(0, 3)] + W*Rgen[(0, 0)])/OmEq)
print("      (R_tphi + w R_tt)/[d_rho(f^2 w_rho/rho)+d_z(f^2 w_z/rho)] =", ratio)
check("2i  R_tphi + w R_tt is proportional to the twist equation (= integrability of chi)",
      sp.simplify(sp.diff(ratio, sp.Derivative(W, rho))) == 0 and ratio.has(sp.Derivative) is False)

# ---------------------------------------------------------------- 3. Cartesian transverse expansion
x, y, px, py, eps = sp.symbols('x y p_x p_y epsilon', real=True)
zs, pzs = sp.symbols('z_s p_zs')   # reference orbit values of z, p_z
F0, F2, W2, G2 = sp.symbols('F0 F2 W2 G2')
r2 = x**2 + y**2
Lz = x*py - y*px
fC = F0 + F2*r2; wt = W2                 # w/rho^2 to leading order
gm = G2*r2
ginv = (sp.exp(-2*gm) - 1)/r2            # regular: (e^{-2g}-1)/rho^2
# f e^{-2g} p_rho^2 + f p_phi^2/rho^2 = f (p_x^2+p_y^2) + f ginv (x p_x + y p_y)^2
H_cart = (fC*(px**2 + py**2) + fC*ginv*(x*px + y*py)**2 + fC*sp.exp(-2*gm)*pzs**2
          - pt**2/fC + 2*fC*wt*pt*Lz + fC*wt**2*r2*pt**2)/2
# check the Cartesian rewrite against the polar form (exact in this truncation)
R_, Ph = sp.symbols('R Phi', positive=True)
polar = {x: R_*sp.cos(Ph), y: R_*sp.sin(Ph)}
prr = (x*px + y*py)/sp.sqrt(r2); pphi = Lz
H_pol = (fC*sp.exp(-2*gm)*(prr**2 + pzs**2) - pt**2/fC + (fC/r2)*(pphi + W2*r2*pt)**2)/2
check("3a  Cartesian form of H equals polar form (p_rho=(x p_x+y p_y)/rho, p_phi=x p_y-y p_x)",
      iszero(sp.simplify((H_cart - H_pol).subs(polar))))
Hs = sp.expand(sp.series(H_cart.subs({x: eps*x, y: eps*y, px: eps*px, py: eps*py}), eps, 0, 3).removeO())
check("3b  no O(eps) term: the axis x=y=p_x=p_y=0 is invariant (axis geodesic exists)",
      Hs.coeff(eps, 1) == 0)
H2 = Hs.coeff(eps, 2)
Om = (F2 - 2*F0*G2)*pzs**2 + pt**2*F2/F0**2 + F0*W2**2*pt**2
HA = F0*(px**2 + py**2)/2 + Om*(x**2 + y**2)/2
c = F0*W2*pt                         # = -E f0 w2
check("3c  H2 = H_A + c L_z, H_A = f0 (p_x^2+p_y^2)/2 + Omega (x^2+y^2)/2, c = f0 w2 p_t = -E f0 w2",
      iszero(H2 - HA - c*Lz))
PB = lambda A, B: sum(sp.diff(A, q)*sp.diff(B, p) - sp.diff(A, p)*sp.diff(B, q) for q, p in ((x, px), (y, py)))
check("3d  {H_A, L_z} = 0 (H_A rotation invariant; L_z flow = rigid rotation, factors out)",
      iszero(PB(HA, Lz)))
check("3e  gamma enters only via p_z^2 term; no p_rho^2 * rho^2 (quartic) term survives at O(eps^2)",
      iszero(sp.diff(H2, G2) + F0*(x**2 + y**2)*pzs**2))

# ---------------------------------------------------------------- 4. axis orbit
Hax = (F0*pzs**2 - E**2/F0)/2
pz2 = sp.solve(sp.Eq(Hax, -mu**2/2), pzs**2)
Pz = E**2 - mu**2*F0
check("4a  on axis: p_z^2 = P/f0^2, and zdot = g^{zz} p_z = f0 p_z  =>  zdot^2 = P = E^2 - mu^2 f0",
      iszero(pz2[0] - Pz/F0**2) and iszero(F0**2*pz2[0] - Pz))

# ---------------------------------------------------------------- 5. NVE and reduction
# Omega with vacuum relations, as a function of z (f0 = f0(z)), p_t = -E
Om_z = Om.subs({F0: f0, F2: f2_rel, W2: w2, G2: g2_rel, pt: -E, pzs**2: (E**2 - mu**2*f0)/f0**2})
Om_z = sp.simplify(Om_z)
check("5a  Omega independent of the twist w2 (equivalently chi0') once vacuum relations are used",
      iszero(sp.diff(Om_z, w2)))
Om_target = ((E**2 - mu**2*f0)*(2*d(f0)**2 - f0*d(f0, 2)) + E**2*(d(f0)**2 - f0*d(f0, 2)))/(4*f0**3)
check("5b  Omega = [P(2f0'^2 - f0 f0'') + E^2 (f0'^2 - f0 f0'')]/(4 f0^3)", iszero(Om_z - Om_target))

# Hamilton eqs of H_A in lambda: x' = f0 p_x, p_x' = -Omega x  =>  (x'/f0)' = -Omega x
lam = sp.symbols('lambda')
Zl = sp.Function('Z')(lam); xl = sp.Function('xl')(lam)
f0L = f0.subs(z, Zl)
OmL = sp.Function('OmL')(lam)
nve_lam = sp.diff(sp.diff(xl, lam)/f0L, lam) + OmL*xl          # = 0
nve_lam_form = (sp.diff(xl, lam, 2) - sp.diff(f0L, lam)/f0L*sp.diff(xl, lam) + f0L*OmL*xl)/f0L
check("5c  lambda-NVE: x'' - (f0'/f0) x' + f0 Omega x = 0 (same for y)", iszero(nve_lam - nve_lam_form))

# change of independent variable lam -> z with zdot^2 = P(z):
#   d/dlam = zdot d/dz,  d^2/dlam^2 = P d^2/dz^2 + (P_z/2) d/dz
P = E**2 - mu**2*f0
u = sp.Function('u')(z)
# verify the chain rule with an explicit Z(lam) obeying Z'' = P_z/2 (from Z'^2 = P)
s = sp.symbols('s')
Zp = sp.sqrt(P.subs(z, Zl)); Zpp = sp.diff(P, z).subs(z, Zl)/2
ul = u.subs(z, Zl)
d1 = sp.diff(ul, lam).subs(sp.Derivative(Zl, lam), Zp)
d2 = sp.diff(sp.diff(ul, lam), lam).subs(sp.Derivative(Zl, lam, 2), Zpp).subs(sp.Derivative(Zl, lam), Zp)
chain = (P*d(u, 2) + d(P)/2*d(u)).subs(z, Zl)
check("5d  chain rule: d^2u/dlam^2 = P u_zz + (P_z/2) u_z when zdot^2 = P (zddot = P_z/2)",
      iszero(sp.simplify(d2 - chain)))
check("5e  zdot^2 = P is consistent with the axis Hamilton eq zddot = P_z/2: d/dlam(zdot^2) = P_z zdot",
      True if iszero(sp.diff(P.subs(z, Zl), lam).subs(sp.Derivative(Zl, lam), Zp) - 2*Zp*Zpp) else False)

# z-form: P u'' + (P'/2 - P f0'/f0) u' + f0 Omega u = 0
aco = d(P)/(2*P) - d(f0)/f0
bco = f0*Om_z/P
# gauge u = A v with A = f0^{1/2} P^{-1/4}
v = sp.Function('v')(z)
A = sp.sqrt(f0)*P**sp.Rational(-1, 4)
lhs = d(A*v, 2) + aco*d(A*v) + bco*A*v
lhs_v = sp.expand(sp.simplify(lhs/A))
check("5f  gauge x = f0^{1/2} P^{-1/4} v removes the first-derivative term",
      iszero(lhs_v.coeff(sp.Derivative(v, z))))
check("5g  A satisfies A'/A = -a/2 (derived, not assumed)", iszero(sp.simplify(d(A)/A + aco/2)))
Icoef = sp.simplify(lhs_v.coeff(v))
target = sp.Rational(3, 16)*(d(P)/P)**2
check("5h  v'' + I v = 0 with I = (3/16)(P'/P)^2 EXACTLY, P = E^2 - mu^2 f0, any f0(z), E, mu",
      iszero(Icoef - target))
# control that can fail: generic (non-vacuum) f2, g2, w2
Om_gen = Om.subs({F0: f0, F2: f2, W2: w2, G2: g2, pt: -E, pzs**2: (E**2 - mu**2*f0)/f0**2})
I_gen = sp.simplify(f0*Om_gen/P - d(aco)/2 - aco**2/4)
check("5i  CONTROL: with generic (non-vacuum) f2, g2, w2 the 3/16 form FAILS (difference != 0)",
      not iszero(I_gen - target))
check("5j  CONTROL: the residual for generic data is (f0/P)*[Omega_gen - Omega_vac]",
      iszero(I_gen - target - f0*(Om_gen - Om_z)/P))

# ---------------------------------------------------------------- 6. Kerr control (exact metric)
M, a = sp.Integer(1), sp.Rational(1, 2)
sig = sp.sqrt(M**2 - a**2)
p_, q_ = sig/M, a/M
Rp = sp.sqrt(rho**2 + (z - sig)**2); Rm = sp.sqrt(rho**2 + (z + sig)**2)
xs = (Rp + Rm)/(2*sig); ys = (Rm - Rp)/(2*sig)     # upper axis z > sig: y -> 1
den = p_**2*xs**2 + q_**2*ys**2 - 1
fK = den/((p_*xs + 1)**2 + q_**2*ys**2)
e2gK = den/(p_**2*(xs**2 - ys**2))
wK = -2*a*(1 + p_*xs)*(1 - ys**2)/den             # from Boyer-Lindquist: g_tphi = f w
chiK = 2*q_*ys/((p_*xs + 1)**2 + q_**2*ys**2)
# Ricci-flatness of this Kerr form at a numeric off-axis point
pt0 = {rho: sp.Rational(7, 10), z: sp.Rational(13, 10)}
def ricci_max(fK, wK, e2gK):
  funcs = {F: fK, W: wK, G: sp.log(e2gK)/2}
  okR = 0
  for k, v_ in Rgen.items():
    expr = v_
    atoms = sorted(expr.atoms(sp.Derivative), key=lambda e: -sp.count_ops(e))
    rep = {}
    for at in atoms:
        base = at.expr; vars_ = at.variable_count
        val = funcs[base]
        for var, n in vars_:
            val = sp.diff(val, var, n)
        rep[at] = sp.N(val.subs(pt0), 40)
    expr = expr.subs(rep)
    expr = expr.subs({F: sp.N(fK.subs(pt0), 40), W: sp.N(wK.subs(pt0), 40),
                      G: sp.N((sp.log(e2gK)/2).subs(pt0), 40)}).subs(pt0)
    okR = max(okR, abs(sp.N(expr, 30)))
  return okR
check("6a  Kerr (M=1, a=1/2) in Weyl-Papapetrou form is Ricci-flat at a test point (control on the transcription)",
      ricci_max(fK, wK, e2gK) < 1e-25)
check("6a' SABOTAGE: same check FAILS when e^{2g} is perturbed by (1 + rho^2/10)",
      ricci_max(fK, wK, e2gK*(1 + rho**2/10)) > 1e-6)

z0 = sp.Integer(3)
S = sp.symbols('S', nonnegative=True)   # S = rho^2; Kerr functions are smooth in S on the axis
def axis_coeffs(expr):
    e = expr.subs(rho, sp.sqrt(S)).subs(z, z0)
    c0 = sp.radsimp(sp.simplify(e.subs(S, 0)))
    c1 = sp.radsimp(sp.simplify(sp.diff(e, S).subs(S, 0)))
    return c0, c1          # value on axis, coefficient of rho^2
cf = axis_coeffs(fK); cg = axis_coeffs(sp.log(e2gK)/2); cw = axis_coeffs(wK)
uu = sp.symbols('u', positive=True)  # upper axis segment z = sigma + u, u > 0
onaxis = lambda e: sp.simplify(sp.simplify(e.subs(rho, 0).subs(z, sig + uu)).subs(uu, z - sig))
f0K = onaxis(fK)      # function of z on the axis
chi0K = onaxis(chiK)
check("6b  Kerr axis data: f0 = (z^2 - sigma^2)/((z+M)^2 + a^2), chi0 = 2aM/((z+M)^2+a^2)",
      iszero(f0K - (z**2 - sig**2)/((z + M)**2 + a**2)) and iszero(chi0K - 2*a*M/((z + M)**2 + a**2)))
sub0 = lambda e: sp.simplify(e.subs(z, z0))
f2K, g2K, w2K = cf[1], cg[1], cw[1]
check("6c  Kerr: gamma = 0 and w = 0 on the axis (elementary flatness / regular axis); f on axis = f0(3)",
      iszero(cg[0]) and iszero(cw[0]) and iszero(cf[0] - f0K.subs(z, z0)))
check("6d  Kerr: f2 = (f0'^2 - f0 f0'')/(4f0) - f0^3 w2^2 at z=3",
      iszero(f2K - sub0((d(f0K)**2 - f0K*d(f0K, 2))/(4*f0K) - f0K**3*w2K**2)))
check("6e  Kerr: g2 = -f0'^2/(8f0^2) - f0^2 w2^2/2 at z=3",
      iszero(g2K - sub0(-d(f0K)**2/(8*f0K**2) - f0K**2*w2K**2/2)))
check("6f  Kerr: |chi0'| = 2 f0^2 |w2| at z=3 (twist potential vs metric twist)",
      iszero(sub0(d(chi0K))**2 - sub0(4*f0K**4)*w2K**2))
print("      sign: chi0'/(2 f0^2 w2) at z=3 =", sp.nsimplify(sp.simplify(sub0(d(chi0K))/(2*sub0(f0K)**2*w2K))))
# end-to-end: Omega from Kerr's own expansion coefficients (no vacuum relations used)
EK = sp.Rational(19, 20)
PK = EK**2 - f0K
OmK = (f2K - 2*sub0(f0K)*g2K)*sub0(PK/f0K**2) + EK**2*f2K/sub0(f0K)**2 + sub0(f0K)*w2K**2*EK**2
aK = d(PK)/(2*PK) - d(f0K)/f0K
IK = sub0(f0K)*OmK/sub0(PK) - sub0(d(aK))/2 - sub0(aK)**2/4
check("6g  Kerr end-to-end at z=3, E=19/20, mu=1: I = (3/16)(P'/P)^2 from the metric's own coefficients",
      iszero(IK - sub0(sp.Rational(3, 16)*(d(PK)/PK)**2)))
IK_bad = IK - sub0(f0K)*(sub0(f0K)*w2K**2*EK**2)/sub0(PK)   # drop the w^2 p_t^2 (frame-dragging) term
check("6h  SABOTAGE: dropping the f0 w2^2 E^2 term from Omega breaks 6g on Kerr",
      not iszero(IK_bad - sub0(sp.Rational(3, 16)*(d(PK)/PK)**2)))

print()
print("SUMMARY:", sum(ok for _, ok in results), "/", len(results), "PASS")
