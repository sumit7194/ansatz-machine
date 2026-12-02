"""Grading of Fable's c3 answer, test 3 (plan data/nve/fable_c3/GRADING.md): Fable's order-4 remainder bound
(part 2 §3.1-3.2) evaluated in floating point with the TRUE sup integrals (not its leading-order recipe of §4), and
compared with the true remainder |F - c2 k^2 - c3 k^3| at the engine's 16 points on |k| = t.
Everything here is re-implemented from the definitions in Fable's text, not from its code:
  * frame: sqrt(ND) = C0 prod sqrt(1 - z/root) continued factor by factor along the path, U(z) = int_0^z dz/sqrt(ND)
    (U(0) = 0, along [0, R0] then along the path), v+- = (ND)^(1/4) e^(+-kappa U), W = -2 kappa, the u0 scaling
    T = diag(e^(-kappa u0), e^(kappa u0)), psi = |sqrt(ND)| cosh(2 kappa (Re U - u0)) / kappa;
  * Dq(z; k) at finite k, subtraction-free through P/P_K = (1 + E^2 s/G1K)/(1 + s/G2K), s = 2 c_K d + d^2,
    d = c0 - c_K from the Laurent series of c_K'' (sqrt(1 - k phi) - 1); q1, q2 as exact k-Taylor coefficients
    (truncated-series arithmetic from the definition of q);
  * X, Y (= int B2 + ordered double integral of B1), Xi, Xihat from composite Gauss-Legendre with cumulative tableau;
  * root motion rho1, rho2, pi1, pi2 from Newton roots of G1 and G2 at k on a small circle (Cauchy), not from
    Fable's formulas; alpha, beta with J = 2 matching (Fable's §2.3); S(k) from Phi_K at zeta_b = alpha b + beta;
    S1 by Cauchy (Fable's closed form is printed beside it as a check);
  * sups over |k| = t: the maximum over NK points of the circle (the 16 engine points are among them).
Inputs: data/nve/fable_c3/formula.jsonl (50-digit c2, c3) and data/nve/fable_c3/engine_<spin>.jsonl (F at 50 digits).
Output: data/nve/fable_c3/bound_<spin>.json.
    NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 python -I -u scripts/fable_c3_bound.py
"""
import json
import math
import os
import sys
import time

import mpmath as mp
import numpy as np

mp.mp.dps = 50
SPIN = os.environ["NVE_SPIN"]
TAG = SPIN.replace("/", "_")
a = int(SPIN.split("/")[0]) / int(SPIN.split("/")[1])
R0 = float(os.environ["C3_R0"])
U0 = float(os.environ["C3_U0"])
NK = int(os.environ.get("C3_NK", "64"))
E2 = 0.64
kap = 0.6 * a
W = -2 * kap
D_ = os.environ.get("C3_DATA") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nve",
                                              "fable_c3")
JL = 160
NG = 12

# ---------------- Laurent machinery in x = a^2/z^2 (float, JL terms)
def ps_mul(p, q):
    return np.convolve(p, q)[:JL + 1]


def ps_inv(p):
    r = np.zeros(JL + 1, dtype=complex)
    r[0] = 1 / p[0]
    for n in range(1, JL + 1):
        r[n] = -np.dot(p[1:n + 1], r[n - 1::-1]) / p[0]
    return r


def pad(lst):
    v = np.zeros(JL + 1, dtype=complex)
    v[:len(lst)] = lst
    return v


E0 = ps_mul(pad([3, -1]), ps_inv(ps_mul(pad([1, 1]), ps_mul(pad([1, 1]), pad([1, 1])))))
PHI = ps_mul(pad([21, -18, 1]), ps_inv(10 * ps_mul(pad([3, -1]), pad([3, -1]))))
jj = np.arange(JL + 1)
EM1 = -0.5 * ps_mul(E0, PHI)
EM2 = -0.125 * ps_mul(E0, ps_mul(PHI, PHI))


def sqrt_minus_one(k):
    """power series in x of sqrt(1 - k phi(x)) - 1, subtraction-free in the constant term."""
    p = -k * PHI
    s = np.zeros(JL + 1, dtype=complex)
    s0 = np.sqrt(1 + p[0])
    for n in range(1, JL + 1):
        s[n] = (p[n] - np.dot(s[1:n], s[n - 1:0:-1])) / (2 * s0)
    s[0] = p[0] / (s0 + 1)
    return s


def lau(Ec, z):
    w = 1 / z
    x = a * a * w * w
    c = -4 * a * w * w * np.polyval((Ec / ((2 * jj + 3) * (2 * jj + 2)))[::-1], x)
    d = 4 * a * w**3 * np.polyval((Ec / (2 * jj + 3))[::-1], x)
    return c, d


def kerr(z):
    Dp = z * z + a * a
    f0 = 1 - 2 * z / Dp
    df0 = 2 * (z * z - a * a) / Dp**2
    cK = -2 * a / Dp
    dcK = 4 * a * z / Dp**2
    G2 = f0 * f0 + cK * cK
    dG2 = 2 * (f0 * df0 + cK * dcK)
    G1 = E2 * G2 - f0
    dG1 = E2 * dG2 - df0
    return f0, df0, cK, dcK, G1, dG1, G2, dG2


def qK(z):
    _, _, _, _, G1, dG1, G2, dG2 = kerr(z)
    return 3 / 16 * (dG1 / G1 - dG2 / G2)**2


def _dqK(z):
    # derivative of q_K = (3/16) L^2 with L = N'/N - D'/D (exactly, since P_K = N/D)
    n2, n1 = E2 - 1, 2 - 4 * E2
    n0 = E2 * (4 + a * a) - a * a
    N = n2 * z * z + n1 * z + n0
    dN = 2 * n2 * z + n1
    D = (z - 2)**2 + a * a
    dD = 2 * (z - 2)
    L = dN / N - dD / D
    Lp = 2 * n2 / N - (dN / N)**2 - 2 / D + (dD / D)**2
    return 3 / 8 * L * Lp


def dq_exact(z, Sk):
    """q(z; k) - q_K(z) at finite k, subtraction-free. Sk = sqrt_minus_one(k)."""
    f0, df0, cK, dcK, G1, dG1, G2, dG2 = kerr(z)
    d, dd = lau(ps_mul(E0, Sk), z)
    s = 2 * cK * d + d * d
    ds = 2 * (dcK * d + cK * dd) + 2 * d * dd
    u1 = E2 * s / G1
    du1 = E2 * (ds * G1 - s * dG1) / G1**2
    u2 = s / G2
    du2 = (ds * G2 - s * dG2) / G2**2
    lam = du1 / (1 + u1) - du2 / (1 + u2)
    L = dG1 / G1 - dG2 / G2
    return 3 / 16 * (2 * L * lam + lam * lam)


def qorders(z):
    """q1, q2: exact k-Taylor coefficients from the definition (truncated series, orders 0..2)."""
    f0, df0, cK, dcK, _, _, _, _ = kerr(z)
    c1, d1 = lau(EM1, z)
    c2, d2 = lau(EM2, z)
    c = (cK, c1, c2)
    dc = (dcK, d1, d2)

    def mul(x, y):
        return (x[0] * y[0], x[0] * y[1] + x[1] * y[0], x[0] * y[2] + x[1] * y[1] + x[2] * y[0])

    def inv(y):
        i0 = 1 / y[0]
        i1 = -y[1] * i0 * i0
        return (i0, i1, -(y[2] * i0 + y[1] * i1) * i0)

    zero = 0 * z
    F0 = (f0, zero, zero)
    G2 = tuple(u + v for u, v in zip(mul(F0, F0), mul(c, c)))
    dG2 = tuple(2 * (u + v) for u, v in zip(mul(F0, (df0, zero, zero)), mul(c, dc)))
    G1 = tuple(E2 * u - v for u, v in zip(G2, F0))
    dG1 = tuple(E2 * u - v for u, v in zip(dG2, (df0, zero, zero)))
    lg = tuple(u - v for u, v in zip(mul(dG1, inv(G1)), mul(dG2, inv(G2))))
    q = mul(lg, lg)
    return 3 / 16 * q[1], 3 / 16 * q[2]


def fable_closed_forms(z):
    """Fable part 1 §1.4, transcribed from its text: c(2), c(2)' closed forms, and q2 from Lambda2 (diagnostic only)."""
    u = z / a
    w = u * u
    s3 = math.sqrt(3)
    Lg = np.log((u * s3 - 1) / (u * s3 + 1))
    ac = np.log((u + 1j) / (u - 1j)) / 2j
    l3 = np.log((w + 1) / (w - 1 / 3))
    F2 = 0.25 + 25 / 8 / (w + 1) + 1 / 8 / (3 * w - 1) - 15 / 8 * u * ac - 13 * s3 / 16 * u * Lg - 15 / 16 * l3
    F2p = 3 * u / (4 * (3 * w - 1)) - 3 * u / (4 * (3 * w - 1)**2) - 25 * u / (4 * (w + 1)**2) - 15 / 8 * ac - 13 * s3 / 16 * Lg
    c2c, d2c = F2 / (200 * a), F2p / (200 * a * a)

    def Lam(z_):
        n2, n1 = E2 - 1, 2 - 4 * E2
        N = n2 * z_ * z_ + n1 * z_ + n0_
        D = (z_ - 2)**2 + a * a
        c1, _ = lau(EM1, z_)
        u_ = z_ / a
        w_ = u_ * u_
        Lg_ = np.log((u_ * s3 - 1) / (u_ * s3 + 1))
        ac_ = np.log((u_ + 1j) / (u_ - 1j)) / 2j
        l3_ = np.log((w_ + 1) / (w_ - 1 / 3))
        c2_ = (0.25 + 25 / 8 / (w_ + 1) + 1 / 8 / (3 * w_ - 1) - 15 / 8 * u_ * ac_ - 13 * s3 / 16 * u_ * Lg_
               - 15 / 16 * l3_) / (200 * a)
        S1 = -4 * a * c1
        S2 = -4 * a * c2_ + (z_ * z_ + a * a) * c1 * c1
        L1 = (E2 / N - 1 / D) * S1
        L2 = (E2 / N - 1 / D) * S2 - 0.5 * (E2 * E2 / N**2 - 1 / D**2) * S1 * S1
        return L1, L2
    h = 1e-4                                   # fourth-order central difference
    Lp, Lpp, Lm, Lmm = Lam(z + h), Lam(z + 2 * h), Lam(z - h), Lam(z - 2 * h)
    L1p = (-Lpp[0] + 8 * Lp[0] - 8 * Lm[0] + Lmm[0]) / (12 * h)
    L2p = (-Lpp[1] + 8 * Lp[1] - 8 * Lm[1] + Lmm[1]) / (12 * h)
    n2, n1 = E2 - 1, 2 - 4 * E2
    N = n2 * z * z + n1 * z + n0_
    D = (z - 2)**2 + a * a
    L = (2 * n2 * z + n1) / N - 2 * (z - 2) / D
    q2f = 3 / 8 * L * L2p + 3 / 16 * L1p**2
    return c2c, d2c, q2f


# ---------------- quadrature tableau (computed at 60 digits, used in float)
def tableau(n):
    with mp.workdps(60):
        xs, ws = [], []
        for i in range(1, n + 1):
            x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
            for _ in range(100):
                dx = mp.legendre(n, x) / mp.diff(lambda t: mp.legendre(n, t), x)
                x -= dx
                if abs(dx) < mp.mpf(10)**-55:
                    break
            xs.append(x)
        c = sorted([(1 + x) / 2 for x in xs])
        V = mp.matrix(n, n)
        for m in range(n):
            for j in range(n):
                V[m, j] = c[j]**m
        b = mp.lu_solve(V, mp.matrix([mp.mpf(1) / (m + 1) for m in range(n)]))
        A_ = [[float(v) for v in mp.lu_solve(V, mp.matrix([c[i]**(m + 1) / (m + 1) for m in range(n)]))] for i in range(n)]
    return np.array([float(v) for v in c]), np.array(A_), np.array([float(b[j]) for j in range(n)])


TC, TA, TB = tableau(NG)

# ---------------- geometry
n2_, n1_ = E2 - 1, 2 - 4 * E2
n0_ = E2 * (4 + a * a) - a * a
dsc = math.sqrt(n1_ * n1_ - 4 * n2_ * n0_)
rp, rm = (-n1_ - dsc) / (2 * n2_), (-n1_ + dsc) / (2 * n2_)
pp, pm = complex(2, a), complex(2, -a)
ROOTS = [rp, rm, pp, pm]
C0 = math.sqrt(n0_ * (4 + a * a))


def pieces_circle(npc):
    return [("arc", 0j, R0, 2 * math.pi * i / npc, 2 * math.pi * (i + 1) / npc) for i in range(npc)]


def pieces_lasso(fine=4):
    clear = min(abs(pm - rp), abs(rm - rp))
    delta = min(0.15, 0.4 * clear)
    e = (pp - rp) / abs(pp - rp)
    th = math.atan2(e.imag, e.real)
    b = complex(R0, 0)
    ent_dir = math.atan2((b - rp).imag, (b - rp).real)
    ent = rp + delta * complex(math.cos(ent_dir), math.sin(ent_dir))
    a_end = th + 3 * math.pi / 2
    a_ent = ent_dir
    while a_ent < th + math.pi / 2:
        a_ent += 2 * math.pi
    while a_ent > a_end:
        a_ent -= 2 * math.pi
    nseg = lambda ln: max(3, int(math.ceil(fine * ln / delta)))
    ex = lambda t: complex(math.cos(t), math.sin(t))
    out = []

    def line(z0, z1, n):
        out.extend(("line", z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n) for i in range(n))

    def arcp(cen, t0, t1, n):
        out.extend(("arc", cen, delta, t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n) for i in range(n))

    nl = max(4, int(math.ceil(fine * abs(ent - b) / delta)))
    line(b, ent, nl)
    arcp(rp, a_ent, a_end, nseg(delta * (a_end - a_ent)))
    line(rp + delta * ex(th - math.pi / 2), pp + delta * ex(th - math.pi / 2), nseg(abs(pp - rp)))
    arcp(pp, th - math.pi / 2, th + math.pi / 2, nseg(delta * math.pi))
    line(pp + delta * ex(th + math.pi / 2), rp + delta * ex(th + math.pi / 2), nseg(abs(pp - rp)))
    arcp(rp, th + math.pi / 2, a_ent, nseg(delta * (a_ent - th - math.pi / 2) + 1e-9))
    line(ent, b, nl)
    return out, delta


def nodes(pcs, al=1.0, be=0.0):
    """ordered sample points: for each piece, its NG Gauss nodes and its end point. Returns z, dz/ds, h-weights."""
    Z, DZ, ZE = [], [], []
    for p in pcs:
        if p[0] == "line":
            z0, z1 = p[1], p[2]
            Z.append(z0 + (z1 - z0) * TC)
            DZ.append(np.full(NG, z1 - z0, dtype=complex))
            ZE.append(z1)
        else:
            cen, rad, t0, t1 = p[1], p[2], p[3], p[4]
            t = t0 + (t1 - t0) * TC
            Z.append(cen + rad * np.exp(1j * t))
            DZ.append(1j * (t1 - t0) * rad * np.exp(1j * t))
            ZE.append(cen + rad * np.exp(1j * t1))
    Z, DZ, ZE = np.array(Z), np.array(DZ), np.array(ZE)
    return al * Z + be, al * DZ, al * ZE + be


def sqrtND(zseq, start_signs):
    """factor-by-factor continuation of sqrt(1 - z/root) along the ordered sequence zseq (dense enough that each
    factor turns by less than 90 degrees between neighbours). start_signs: the sign of each factor relative to its
    principal value at zseq[0]. Returns sqrt(ND) at every point and the end signs (relative to principal)."""
    out = np.full(zseq.shape, C0, dtype=complex)
    ends = []
    for i, r in enumerate(ROOTS):
        s = np.sqrt(1 - zseq / r)
        fl = np.ones(len(s))
        fl[1:] = np.where((s[1:] * np.conj(s[:-1])).real < 0, -1.0, 1.0)
        sg = start_signs[i] * np.cumprod(fl)
        out = out * s * sg
        ends.append(float(sg[-1]))
    return out, ends


def path_start(pcs, al=1.0, be=0.0):
    p = pcs[0]
    z = p[1] if p[0] == "line" else p[1] + p[2] * complex(math.cos(p[3]), math.sin(p[3]))
    return al * z + be


def frame_on(pcs, Ub, signs_b, al=1.0, be=0.0):
    """nodes, dz, sqrt(ND), U at the nodes of a path starting at its first point with U = Ub and factor signs
    signs_b there."""
    Z, DZ, ZE = nodes(pcs, al, be)
    npc = len(pcs)
    seq = np.concatenate([[path_start(pcs, al, be)], np.concatenate([Z, ZE[:, None]], axis=1).ravel()])
    sq, _ = sqrtND(seq, signs_b)
    sq = sq[1:].reshape(npc, NG + 1)
    sqn = sq[:, :NG]
    f = DZ / sqn
    U = np.zeros((npc, NG), dtype=complex)
    Ue = Ub
    for i in range(npc):
        U[i] = Ue + f[i] @ TA.T
        Ue = Ue + f[i] @ TB
    return Z, DZ, sqn, U, Ue


def U_to(z1, z0=0j, signs=(1.0, 1.0, 1.0, 1.0), n=64):
    """U(z1) - U(z0) along the straight segment, sqrt(ND) continued from z0 (factor signs at z0 given).
    Returns the increment, sqrt(ND) at z1, and the factor signs at z1."""
    x, w = np.polynomial.legendre.leggauss(n)
    tq = (1 + x) / 2
    seq = np.concatenate([[z0], z0 + (z1 - z0) * tq, [z1]])
    sq, ends = sqrtND(seq, list(signs))
    return np.sum(w * (z1 - z0) / 2 / sq[1:-1]), sq[-1], ends


def Vm(sq, U):
    ep = np.exp(2 * kap * U)
    V = np.empty(sq.shape + (2, 2), dtype=complex)
    V[..., 0, 0] = sq
    V[..., 0, 1] = sq / ep
    V[..., 1, 0] = -sq * ep
    V[..., 1, 1] = -sq
    return V


T = np.diag([math.exp(-kap * U0), math.exp(kap * U0)])
Ti = np.diag([math.exp(kap * U0), math.exp(-kap * U0)])
sc = lambda M: Ti @ M @ T
fn = lambda M: float(np.linalg.norm(sc(M)))


def psi(sq, U):
    return np.abs(sq) * np.cosh(2 * kap * (U.real - U0)) / kap


def integ(f, DZ):
    """sum over pieces of int f(z) dz = sum_i sum_j TB_j f_ij DZ_ij (DZ already carries the piece length)."""
    return np.einsum("ij...,ij,j->...", f, DZ, TB)


def integ_abs(f, DZ):
    return float(np.sum(np.abs(f) * np.abs(DZ) * TB[None, :]))


def main():
    t0 = time.time()
    rep = dict(spin=SPIN, R0=R0, u0=U0, NK=NK, NG=NG, JL=JL)
    # base point b = R0: U(b) = int_0^R0, principal branch (all factors positive there)
    sg0 = [1.0] * 4                       # at b = R0 every factor is on its principal branch (no cut crossed from 0)
    Ub, _, _ = U_to(complex(R0, 0), 0j, sg0)
    circ = pieces_circle(160)
    las, delta = pieces_lasso(fine=5)
    Zc, DZc, sqc, Uc, Uce = frame_on(circ, Ub, sg0)
    Zl, DZl, sql, Ul, Ule = frame_on(las, Ub, sg0)
    rep["delta"] = delta
    rep["circle_U_return"] = abs(Uce - Ub)
    kom = kap * (Ule - Ub)
    m = np.exp(kom)
    sh2 = np.sinh(kom)**2
    Dm = np.diag([-m, -1 / m])
    Dmi = np.diag([-1 / m, -m])
    rep["kappa_omega"] = [kom.real, kom.imag]
    # first and second order on the circle, first order on the lasso
    q1c, q2c = qorders(Zc)
    q1l, _ = qorders(Zl)
    Vc, Vl = Vm(sqc, Uc), Vm(sql, Ul)
    B1c = q1c[..., None, None] * Vc / W
    B2c = q2c[..., None, None] * Vc / W
    B1l = q1l[..., None, None] * Vl / W
    X = integ(B1c, DZc)
    Xi = integ(B1l, DZl)
    # ordered double integral: A(z) = int_b^z B1 (cumulative per piece with the tableau)
    Acum = np.zeros_like(B1c)
    run_ = np.zeros((2, 2), dtype=complex)
    for i in range(B1c.shape[0]):
        g = B1c[i] * DZc[i][:, None, None]
        Acum[i] = run_ + np.einsum("ij,jab->iab", TA, g)
        run_ = run_ + np.einsum("j,jab->ab", TB, g)
    Y = integ(B2c, DZc) + integ(B1c @ Acum, DZc)
    c2f = -4 * sh2 * X[0, 1] * X[1, 0]
    c3f = (-4 * sh2 * (X[0, 1] * Y[1, 0] + X[1, 0] * Y[0, 1]) + 2 * (m * m - 1) * X[0, 0] * X[1, 0] * Xi[0, 1]
           + 2 * (1 - m**-2) * X[0, 0] * X[0, 1] * Xi[1, 0] - 2 * (m * m - m**-2) * Xi[0, 0] * X[0, 1] * X[1, 0])
    # the 50-digit values
    fr = [json.loads(l) for l in open(os.path.join(D_, "formula.jsonl")) if json.loads(l)["spin"] == SPIN][-1]
    c2 = complex(float(fr["c2"][0]), float(fr["c2"][1]))
    c3 = complex(float(fr["c3"][0]), float(fr["c3"][1]))
    c2m, c3m = mp.mpc(*fr["c2"]), mp.mpc(*fr["c3"])
    zz = np.concatenate([Zc.ravel(), Zl.ravel()])
    c2c, d2c, q2f = fable_closed_forms(zz)
    c2s, d2s = lau(EM2, zz)
    _, q2s = qorders(zz)
    rep["fable_closed_forms_vs_series"] = dict(
        c2_rel=float(np.max(np.abs(c2c - c2s) / np.abs(c2s))), dc2_rel=float(np.max(np.abs(d2c - d2s) / np.abs(d2s))),
        q2_rel_finite_difference=float(np.max(np.abs(q2f - q2s) / np.abs(q2s))), points=int(zz.size))
    rep["frame_check"] = dict(c2_float=[c2f.real, c2f.imag], c3_float=[c3f.real, c3f.imag],
                              c2_rel=abs(c2f - c2) / abs(c2), c3_rel=abs(c3f - c3) / abs(c3))
    # ---- root motion by Newton + Cauchy (independent of Fable's formulas)
    def newton_root(z0, k, which):
        Sk = sqrt_minus_one(k)
        z = complex(z0)
        for _ in range(60):
            zz = np.array([z])
            f0, df0, cK, dcK, G1, dG1, G2, dG2 = kerr(zz)
            d, dd = lau(ps_mul(E0, Sk), zz)
            c, dc = cK + d, dcK + dd
            g2 = f0 * f0 + c * c
            gp2 = 2 * (f0 * df0 + c * dc)
            g, gp = (E2 * g2 - f0, E2 * gp2 - df0) if which == 1 else (g2, gp2)
            step = (g / gp)[0]
            z -= step
            if abs(step) < 1e-15:
                break
        return z
    hk = 2e-3
    kc = hk * np.exp(2j * np.pi * np.arange(16) / 16)
    rr = np.array([newton_root(rp, k, 1) for k in kc]) - rp
    pr_ = np.array([newton_root(pp, k, 2) for k in kc]) - pp
    rho1, rho2 = np.mean(rr / kc), np.mean(rr / kc**2)
    pi1, pi2 = np.mean(pr_ / kc), np.mean(pr_ / kc**2)
    rep["roots"] = dict(rho1=[rho1.real, rho1.imag], rho2=[rho2.real, rho2.imag], pi1=[pi1.real, pi1.imag],
                        pi2=[pi2.real, pi2.imag])
    al1 = -(pi1 - rho1) / (pp - rp)
    be1 = -rho1 - al1 * rp

    def albe(k):
        Rk = rp + k * rho1 + k * k * rho2
        Pk = pp + k * pi1 + k * k * pi2
        al = (pp - rp) / (Pk - Rk)
        return al, rp - al * Rk
    # tamed first order
    qh1 = q1l - 2 * al1 * qK(Zl) - (al1 * Zl + be1) * _dqK(Zl)        # Fable part 2 §2.4
    Xih = integ(qh1[..., None, None] * Vl / W, DZl)
    psil, psic = psi(sql, Ul), psi(sqc, Uc)
    l1c = integ_abs(q1c * psic, DZc)
    l1h = integ_abs(qh1 * psil, DZl)
    l1l = integ_abs(q1l * psil, DZl)

    # S(k) = Phi_K(zeta_b)^-1 diag(1, 1/alpha) Phi_K(b)
    def PhiK(z, Uz, sqz):
        n2, n1 = E2 - 1, 2 - 4 * E2
        N = n2 * z * z + n1 * z + n0_
        dN = 2 * n2 * z + n1
        D = (z - 2)**2 + a * a
        dD = 2 * (z - 2)
        dlog = (dN * D + N * dD) / (4 * N * D)
        s4 = np.sqrt(sqz)
        vp, vm = s4 * np.exp(kap * Uz), s4 * np.exp(-kap * Uz)
        return np.array([[vp, vm], [vp * (dlog + kap / sqz), vm * (dlog - kap / sqz)]]), s4

    sqb = C0 * np.prod([np.sqrt(1 - R0 / r) for r in ROOTS])
    Phib, s4b = PhiK(complex(R0), Ub, sqb)

    def S_of(k):
        al, be = albe(k)
        zb = al * R0 + be
        dU, sqzb, sg = U_to(zb, complex(R0), sg0)
        Phz, s4 = PhiK(zb, Ub + dU, sqzb)
        if (s4 * np.conj(s4b)).real < 0:            # keep the quarter-root branch continuous from b
            Phz = -Phz
        return np.linalg.inv(Phz) @ np.diag([1, 1 / al]) @ Phib, al, be, zb, Ub + dU, sg

    hS = 1e-4
    kS = hS * np.exp(2j * np.pi * np.arange(16) / 16)
    Sks = [S_of(k)[0] for k in kS]
    S1 = np.mean([(S - np.eye(2)) / k for S, k in zip(Sks, kS)], axis=0)
    etab = al1 * R0 + be1
    S1_fable = -np.linalg.inv(Phib) @ np.array([[0, etab], [-etab * qK(np.array([complex(R0)]))[0], al1]]) @ Phib
    S1D = Dmi @ S1 @ Dm
    rep["S1_check"] = dict(cauchy_vs_fable_closed_form=float(np.abs(S1 - S1_fable).max()), S1_norm=fn(S1))
    rep["Xi_identity"] = float(np.abs(Xi - (Xih + S1 - S1D)).max())
    nX, nY, nXi, nXh, nS1, nS1D = fn(X), fn(Y), fn(Xi), fn(Xih), fn(S1), fn(S1D)
    Xs, Ys = sc(X), sc(Y)
    mu2 = max(abs(m)**2, abs(m)**-2)
    rep["norms"] = dict(X=nX, Y=nY, Xi=nXi, Xihat=nXh, S1=nS1, D_S1_D=nS1D, ell1_circle=l1c, ell1_lasso_untamed=l1l,
                        ell1hat_lasso=l1h, mu2=mu2, sinh2=abs(sh2))
    # ---- truth: engine F
    ef = os.path.join(D_, f"engine_{TAG}.jsonl")
    eng = [json.loads(l) for l in open(ef)] if os.path.exists(ef) else []
    pts = [r for r in eng if r["kind"] == "point"]
    radii = sorted({r["rho"] for r in pts}, key=float) or os.environ.get("C3_TEST_RADII", "").split(",")
    rep["radii"] = []
    q0l = qK(Zl)
    for rs in radii:
        t = float(rs)
        P = [r for r in pts if r["rho"] == rs]
        truth = []
        for r in P:
            k = mp.mpc(*r["k"])
            F = mp.mpc(*r["F"])
            truth.append(float(abs(F - c2m * k**2 - c3m * k**3)))
        truth = truth or [float("nan")]          # development mode only (no engine file): no truth
        # sups over |k| = t (NK points; includes the 16 engine points when NK is a multiple of 16)
        e2s, e3s, eh2s, sgs, sAs, wind_ok = [], [], [], [], [], True
        for j in range(NK):
            k = t * np.exp(2j * np.pi * j / NK)
            Sk = sqrt_minus_one(k)
            dq = dq_exact(Zc, Sk)
            e2s.append(integ_abs((dq - k * q1c) * psic, DZc))
            e3s.append(integ_abs((dq - k * q1c - k * k * q2c) * psic, DZc))
            S, al, be, zb, Uzb, sgzb = S_of(k)
            sgs.append(fn(S - np.eye(2) - k * S1))
            sAs.append(fn(Dmi @ np.linalg.inv(S) @ Dm - np.eye(2) + k * S1D))
            # shifted lasso Lhat = alpha L + beta, based at zeta_b, frame continued from b
            Zh, DZh, sqh, Uh, _ = frame_on(las, Uzb, sgzb, al, be)
            loop = np.concatenate([Zh.ravel(), Zh.ravel()[:1]])
            wn = [int(round(np.sum(np.angle((loop[1:] - c) / (loop[:-1] - c))) / (2 * np.pi))) for c in ROOTS]
            wind_ok = wind_ok and wn == [1, 0, 1, 0]
            ql = q0l + dq_exact(Zl, Sk)
            fhat = ql / al - al * qK(Zh)                 # alpha * Dqhat(alpha z + beta; k)
            Vh = Vm(sqh, Uh)
            diff = (fhat[..., None, None] * Vh - k * qh1[..., None, None] * Vl) / W
            nrm = np.linalg.norm(np.einsum("ab,ijbc,cd->ijad", Ti, diff, T), axis=(2, 3))
            eh2s.append(float(np.sum(nrm * np.abs(DZl) * TB[None, :])))
        e2, e3, eh2, sg, sA = max(e2s), max(e3s), max(eh2s), max(sgs), max(sAs)
        ell = t * l1c + e2
        nu = e3 + t * l1c * e2 + e2 * e2 / 2 + ell**3 * math.exp(ell) / 6
        nn2 = t * t * nY + nu
        nn = t * nX + nn2
        EC = 4 * abs(sh2) * (t**4 * abs(Ys[0, 1] * Ys[1, 0]) + (t * abs(Xs[0, 1]) + t * t * abs(Ys[0, 1])) * nu
                             + (t * abs(Xs[1, 0]) + t * t * abs(Ys[1, 0])) * nu + nu * nu)
        lh = t * l1h + eh2
        rZ = eh2 + lh * lh * math.exp(lh) / 2
        A_ = t * nS1D + sA
        B_ = t * nXh + rZ
        C_ = t * nS1 + sg
        zeta = sA + rZ + sg + A_ * B_ + A_ * C_ + B_ * C_ + A_ * B_ * C_
        EL = mu2 * (2 * t * nXi * nn2 * nn + 2 * t * t * nXi * nX * nn2 + ((t * nXi + zeta)**2 + 2 * zeta) * nn * nn)
        bound = EC + EL
        z1_margin = abs(c2) * t * t / (abs(c3) * t**3 + bound)
        row = dict(t=t, n_truth=len(truth), truth_max=max(truth), truth_min=min(truth), bound=bound,
                   PASS=bool(bound >= max(truth)), slack_min=bound / max(truth), slack_max=bound / min(truth),
                   E_C=EC, E_L=EL, C4_eff=bound / t**4, eps2=e2, eps3=e3, epshat2=eh2, sigma=sg, sigma_A=sA,
                   nu_over_t3=nu / t**3, zeta_over_t2=zeta / t**2, rho_Z=rZ, Z1_margin=z1_margin,
                   winding_Lhat_ok=wind_ok, recipe_eps2=float(integ_abs(q2c * psic, DZc)) * t * t)
        rep["radii"].append(row)
        print(f"spin {SPIN} t={t:.6g}: truth max {max(truth):.3e} (min {min(truth):.3e}, {len(truth)} pts); bound {bound:.3e} "
              f"(E_C {EC:.2e}, E_L {EL:.2e}, C4_eff {bound / t**4:.2f}); {'PASS' if bound >= max(truth) else 'FAIL'} "
              f"slack {bound / max(truth):.0f}; (Z1) margin {z1_margin:.2f}", flush=True)
    rep["time"] = round(time.time() - t0, 1)
    print(json.dumps({k: v for k, v in rep.items() if k != "radii"}, indent=1, default=str), flush=True)
    with open(os.path.join(D_, f"bound_{TAG}.json"), "w") as fh:
        json.dump(rep, fh, indent=1, default=str)


if __name__ == "__main__":
    main()
