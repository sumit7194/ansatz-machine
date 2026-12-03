#!/usr/bin/env python3
"""python-flint's acb_series, used as scripts/_nve_c3_certify.py uses it, against EXACT rational references (Fractions,
written here, no FLINT): every ball must contain its exact coefficient, compared exactly. Caps 32 (box series), 73 (the
walk) and 422 (the Laurent data). Operations: product, division, powers, sqrt, exp, integral, derivative; and the
certificate's own recentring s(z + eta), compose() and eta_series() (imported). Control: each reference shifted by 1e-25
must fall outside its ball. A4: the centres are complex (Gaussian rationals, exact); the certificate's own laurent_m; its
Frame.predict (against 120-digit values, so overlap with a ball of radius 1e-110); and the cap-1 path of q_jets. Run with the certificate's interpreter (python-flint 0.9.0)."""
import os
import sys
from fractions import Fraction as Q

os.environ.update(NVE_SPIN="9/10", C3_R0="1.2639", C3_U0="-0.4")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
import _nve_c3_certify as C                                  # noqa: E402
from flint import acb, acb_series, arb, ctx                  # noqa: E402

ctx.prec = 256
BAD = []


def ball(x):
    lo, hi = C._arb_frac(x)
    return lo, hi


class G:
    """Gaussian rational (exact)."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    @staticmethod
    def of(x):
        return x if isinstance(x, G) else G(x)

    def __add__(self, o):
        o = G.of(o)
        return G(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-G.of(o))

    def __rsub__(self, o):
        return G.of(o) - self

    def __mul__(self, o):
        o = G.of(o)
        return G(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = G.of(o)
        n = o.a * o.a + o.b * o.b
        return G((self.a * o.a + self.b * o.b) / n, (self.b * o.a - self.a * o.b) / n)

    def __rtruediv__(self, o):
        return G.of(o) / self

    def __bool__(self):
        return bool(self.a or self.b)


def aq(q):
    q = G.of(q)
    return acb(arb(q.a.numerator) / q.a.denominator, arb(q.b.numerator) / q.b.denominator)


def check(name, series, ref, n):
    c = series.coeffs()
    miss = weak = wide = 0
    for i in range(n):
        x = c[i] if i < len(c) else acb(0)
        r = G.of(ref[i] if i < len(ref) else 0)
        lo, hi = ball(x.real)
        ilo, ihi = ball(x.imag)
        miss += not (lo <= r.a <= hi and ilo <= r.b <= ihi)
        sc = max(abs(r.a), abs(r.b), Q(1))
        weak += (lo <= r.a + sc / 10 ** 25 <= hi) or (ilo <= r.b + sc / 10 ** 25 <= ihi)
    ok = miss == 0 and weak == 0
    print(("PASS " if ok else "FAIL ") + f"{name}: {n} coefficients, {miss} outside, {weak} too wide for a 1e-25 shift, len {len(c)}")
    if not ok:
        BAD.append(name)


# ---- exact rational power series (plain lists of Fractions, length n)
def mul(a, b, n):
    out = [Q(0)] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n - i]):
                out[i + j] += x * y
    return out


def inv(a, n):
    r = [1 / a[0]]
    for m in range(1, n):
        r.append(-sum((a[i] * r[m - i] for i in range(1, min(m, len(a) - 1) + 1)), Q(0)) * r[0])
    return r


def sqrt1(a, n):                                             # a[0] = 1
    r = [Q(1)]
    for m in range(1, n):
        am = a[m] if m < len(a) else Q(0)
        r.append((am - sum((r[i] * r[m - i] for i in range(1, m)), Q(0))) / 2)
    return r


def integ(a, n):
    return ([Q(0)] + [x / (i + 1) for i, x in enumerate(a)])[:n]


def expo(u, n):                                              # u[0] = 0
    r = [Q(1)]
    for m in range(1, n):
        r.append(sum((j * u[j] * r[m - j] for j in range(1, m + 1) if j < len(u)), Q(0)) / m)
    return r


A, E2 = Q(9, 10), Q(16, 25)
z0 = G(Q(5, 4), Q(31, 100))
for cap in (32, 73):
    ctx.cap = cap
    t = acb_series([aq(z0), 1])
    T = [z0, Q(1)]
    t2 = mul(T, T, cap)
    Nq = [(E2 - 1) * x for x in t2]
    Nq[0] += (2 - 4 * E2) * z0 + E2 * (4 + A * A) - A * A
    Nq[1] += 2 - 4 * E2
    Dq = mul([z0 - 2, Q(1)], [z0 - 2, Q(1)], cap)
    Dq[0] += A * A
    ND = mul(Nq, Dq, cap)
    sc = ND[0]
    ND1 = [x / sc for x in ND]
    nd = ((t * t * aq(E2 - 1) + t * aq(2 - 4 * E2) + aq(E2 * (4 + A * A) - A * A)) * ((t - 2) * (t - 2) + aq(A * A))) / aq(sc)
    check(f"product, cap {cap}", nd, ND1, cap)
    sq = nd.sqrt()
    S = sqrt1([G.of(x) for x in ND1], cap)
    check(f"sqrt, cap {cap}", sq, S, cap)
    check(f"inverse, cap {cap}", 1 / sq, inv(S, cap), cap)
    U = (1 / sq).integral()
    Uq = integ(inv(S, cap), cap)
    check(f"integral, cap {cap}", U, Uq, cap)
    ctx.cap = cap
    Ut = acb_series(U.coeffs()[:cap])
    check(f"exp, cap {cap}", (Ut * aq(Q(27, 25))).exp(), expo([x * Q(27, 25) for x in Uq], cap), cap)
    check(f"derivative, cap {cap}", sq.derivative(), [(i + 1) * S[i + 1] for i in range(cap - 1)], cap - 1)
    u2 = [x / (A * A) for x in t2]
    num = [21 * x for x in mul(u2, u2, cap)]
    num = [x - 18 * y for x, y in zip(num, u2)]
    num[0] += 1
    d3 = [3 * x for x in u2]
    d3[0] -= 1
    ph = mul(num, inv([10 * x for x in mul(d3, d3, cap)], cap), cap)
    ub = t * t / aq(A * A)
    check(f"phi (rational), cap {cap}", (21 * ub * ub - 18 * ub + 1) / (10 * (3 * ub - 1) * (3 * ub - 1)), ph, cap)
# cap 422: the Laurent data of c_m: the certificate's own laurent_m, and a direct build
binq = [Q(1)]
for m in range(1, 9):
    binq.append(binq[-1] * (Q(1, 2) - (m - 1)) / m)
LAUR = {m: C.laurent_m(m)[0] for m in (1, 2, 8)}
ctx.cap = 422
w = acb_series([0, 1])
x2 = w * w * aq(A * A)
cK2 = w * w * w * w * aq(-4 * A) * (3 - x2) / ((1 + x2) * (1 + x2) * (1 + x2))
phi = (21 - 18 * x2 + x2 * x2) / (10 * (3 - x2) * (3 - x2))
H = 212                                                      # in x = a^2 w^2 (only even powers), length H


def poly(cs):
    return cs + [Q(0)] * (H - len(cs))


k_x = mul([Q(3), Q(-1)], inv(poly([Q(1), Q(3), Q(3), Q(1)]), H), H)
ph_x = mul([Q(21), Q(-18), Q(1)], inv(poly([Q(90), Q(-60), Q(10)]), H), H)


def to_w(sx):                                                # sum sx_j (a w)^(2j) * (-4 a) w^4
    out = [Q(0)] * 422
    for j, v in enumerate(sx):
        if 2 * j + 4 < 422:
            out[2 * j + 4] = -4 * A * v * A ** (2 * j)
    return out


for m, dcoef in LAUR.items():
    gx = k_x
    for _ in range(m):
        gx = mul(gx, ph_x, H)
    check(f"laurent_m({m}), cap 422", acb_series(dcoef), [x * binq[m] * (-1) ** m for x in to_w(gx)], 422)
for m in (0, 1, 8):
    g = cK2
    gx = k_x
    for _ in range(m):
        g = g * phi
        gx = mul(gx, ph_x, H)
    check(f"Laurent data, phi^{m}, cap 422", g, to_w(gx), 422)
# the certificate's eta_series and compose against exact substitution into a polynomial of degree 40 > cap
KJ, NZ = C.KJ, 32
al = [G(1)] + [G(Q(1, 7 + m) * (-1) ** m, Q(1, 5 + m)) for m in range(1, KJ + 1)]
be = [G(0)] + [G(Q(-1, 11 + m), Q(2, 9 + m)) for m in range(1, KJ + 1)]
ctx.cap = NZ
eta = C.eta_series([aq(x) for x in al], [aq(x) for x in be], aq(z0), NZ)
for m in range(1, KJ + 1):
    check(f"eta_series, k^{m}", eta[m], [al[m] * z0 + be[m], al[m]], NZ)
deg = 40
pc = [G(Q((-1) ** i, 3 + i), Q(1, 4 + i)) for i in range(deg + 1)]           # s(zc + u) = sum pc_i u^i
ser = acb_series([aq(x) for x in pc[:NZ]])
res = C.compose(ser, eta, NZ)
# exact: u -> u + eta(u, k), eta = sum_m k^m (e_m0 + e_m1 u); bivariate polynomials as dict {(m, n): Q}, m <= KJ, n < NZ
base = {(0, 1): G(1)}
for m in range(1, KJ + 1):
    base[(m, 0)] = al[m] * z0 + be[m]
    base[(m, 1)] = base.get((m, 1), Q(0)) + al[m]


def bmul(p_, q_):
    out = {}
    for (m1, n1), v1 in p_.items():
        for (m2, n2), v2 in q_.items():
            if m1 + m2 <= KJ and n1 + n2 < NZ:
                key = (m1 + m2, n1 + n2)
                out[key] = out.get(key, Q(0)) + v1 * v2
    return out


tot, pw = {}, {(0, 0): G(1)}
for i in range(deg + 1):
    for key, v in pw.items():
        tot[key] = tot.get(key, Q(0)) + pc[i] * v
    pw = bmul(pw, base)
for m in range(0, KJ + 1):
    check(f"compose, k^{m} (valid below cap - KJ)", res[m], [tot.get((m, n), Q(0)) for n in range(NZ - KJ)], NZ - KJ)
# Frame.predict against 120-digit values (spin 9/10, from b = R0 to b + 0.02 + 0.013 i)
import mpmath as mp                                          # noqa: E402
mp.mp.dps = 130
ar, e2r = mp.mpf(9) / 10, mp.mpf(16) / 25


def nd(z):
    return ((e2r - 1) * z * z + (2 - 4 * e2r) * z + e2r * (4 + ar * ar) - ar * ar) * ((z - 2) ** 2 + ar * ar)


bF = float(Q("1.2639"))
bm, z1m = mp.mpf(bF), mp.mpf(bF) + mp.mpc(0.02, 0.013)
rsq = mp.sqrt(nd(z1m))
rU = mp.quad(lambda x: 1 / mp.sqrt(nd(x)), mp.linspace(0, bm, 9)) + mp.quad(lambda x: (z1m - bm) / mp.sqrt(nd(bm + x * (z1m - bm))), [0, 0.5, 1])
bb, sqb, Ub = C.chain_to_b()
sqv, uv = C.Frame(bb, sqb, Ub, rout=0.08).predict(acb(bF) + acb(0.02, 0.013))


def mball(z):
    return acb(arb(mp.nstr(z.real, 118)) + arb(0, "1e-110"), arb(mp.nstr(z.imag, 118)) + arb(0, "1e-110"))


for nm, v, r in (("Frame.predict sqrt(ND)", sqv, rsq), ("Frame.predict U", uv, rU)):
    inside = (v - mball(r)).contains(0)
    shift = (v - mball(r) + 20 * (v.real.rad() + v.imag.rad())).contains(0)
    ok = bool(inside) and not shift and float(v.real.rad()) < 1e-12
    print(("PASS " if ok else "FAIL ") + f"{nm}: holds the 120-digit value, a shift of 20 radii does not; radius {float(v.real.rad()):.1e}")
    if not ok:
        BAD.append(nm)
# the cap-1 path of q_jets: the box value must contain the point values inside the box
miss = far = 0
for zc in (acb(1.2639, 0.0), acb(0.4, 1.2), acb(1.6, 0.6)):
    box = C.q_jets(C.box(zc, 0.004), 1)[0]
    other = C.q_jets(zc + acb(0.4, 0.4), 2)[0]
    for dx, dy in ((0, 0), (0.0039, 0.0039), (-0.0039, 0.002), (0.001, -0.0039)):
        pt = C.q_jets(zc + acb(dx, dy), 2)[0]
        miss += sum(not box[m].coeffs()[0].contains(pt[m].coeffs()[0]) for m in range(C.KJ + 1))
    if not (abs(complex(zc) - (0.4 + 1.2j)) < 1e-9):         # there the crude box is too wide to exclude anything (safe, no power)
        far += sum(bool(box[m].coeffs()[0].contains(other[m].coeffs()[0])) for m in range(0, 4))
ok = miss == 0 and far == 0
print(("PASS " if ok else "FAIL ") + f"q_jets cap 1: {miss} point values outside their box value; {far} far values inside (must be 0; tested at two of the three centres)")
if not ok:
    BAD.append("cap 1")
print("ALL PASS" if not BAD else f"FAILED: {BAD}")
sys.exit(1 if BAD else 0)
