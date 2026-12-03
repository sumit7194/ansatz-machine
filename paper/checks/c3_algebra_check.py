#!/usr/bin/env python3
"""Symbolic check (SymPy, exact) of the algebra behind the k^3 coefficient of F = tr[M1, M0] - 2.
General 2x2 jets, no Kerr input: M0 = I + kX + k^2 Y + k^3 Z + O(k^4), M1 = D (I + k Xi + k^2 Th + O(k^3)), D = -diag(m, 1/m),
det M0 = 1 and det M1 = 1 imposed order by order (tr X = 0, tr Y = -det X, tr Xi = 0, ...). Checks:
 (1) F = tr N^2 - tr(M1 N M1^-1 N), N = M0 - I, for det M0 = det M1 = 1 (identity);
 (2) the k^2 coefficient is -4 sinh^2(kw) x12 x21 with m = e^{kw};
 (3) the k^3 coefficient is the formula used by the certificate (scripts/_nve_c3_certify.py, build());
 (4) control: the formula with the Xi_11 term dropped, or with one sign flipped, does NOT agree.
"""
import sympy as sp
k, m = sp.symbols("k m")
def mat(n):
    return sp.Matrix(2, 2, sp.symbols(f"{n}11 {n}12 {n}21 {n}22"))
# (1) the identity: generic SL2 matrices
a, b, c, p, q, r = sp.symbols("a b c p q r")
M0 = sp.Matrix([[a, b], [c, (1 + b * c) / a]])
M1 = sp.Matrix([[p, q], [r, (1 + q * r) / p]])
F = (M1 * M0 * M1.inv() * M0.inv()).trace() - 2
N = M0 - sp.eye(2)
ok1 = sp.simplify(F - ((N * N).trace() - (M1 * N * M1.inv() * N).trace())) == 0
# (2), (3): jets
X, Y, Xi = mat("x"), mat("y"), mat("xi")
Z, Th = mat("z"), mat("t")
sub = {X[1, 1]: -X[0, 0], Xi[1, 1]: -Xi[0, 0]}
X, Xi = X.subs(sub), Xi.subs(sub)
Y = Y.subs(Y[1, 1], -X.det() - Y[0, 0])                     # det M0 = 1 at order k^2: tr Y = -det X
D = -sp.diag(m, 1 / m)
Nj = k * X + k ** 2 * Y + k ** 3 * Z
Zm = sp.eye(2) + k * Xi + k ** 2 * Th
adj = lambda A: sp.Matrix([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]])
G = (Nj * Nj).trace() - (D * Zm * Nj * adj(Zm) * D.inv() * Nj).trace()
G = sp.expand(G)
f2, f3 = sp.simplify(G.coeff(k, 2)), sp.expand(G.coeff(k, 3))
sh2 = ((m - 1 / m) / 2) ** 2
x11, x12, x21, y12, y21 = X[0, 0], X[0, 1], X[1, 0], Y[0, 1], Y[1, 0]
c3 = (-4 * sh2 * (x12 * y21 + x21 * y12) + 2 * (m ** 2 - 1) * x11 * x21 * Xi[0, 1]
      + 2 * (1 - m ** -2) * x11 * x12 * Xi[1, 0] - 2 * (m ** 2 - m ** -2) * Xi[0, 0] * x12 * x21)
ok2 = sp.simplify(f2 + 4 * sh2 * x12 * x21) == 0
ok3 = sp.simplify(f3 - c3) == 0
bad1 = sp.simplify(f3 - (c3 + 2 * (m ** 2 - m ** -2) * Xi[0, 0] * x12 * x21)) != 0
bad2 = sp.simplify(f3 - (c3 - 4 * (m ** 2 - 1) * x11 * x21 * Xi[0, 1])) != 0
for n, v in (("identity F = tr N^2 - tr(M1 N M1^-1 N)", ok1), ("k^2 coefficient", ok2), ("k^3 coefficient = c3 formula", ok3),
             ("control: dropped xi11 term disagrees", bad1), ("control: flipped sign disagrees", bad2)):
    print(("PASS " if v else "FAIL ") + n)
raise SystemExit(0 if all((ok1, ok2, ok3, bad1, bad2)) else 1)
