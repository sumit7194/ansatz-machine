"""Grading of Fable's c3 answer, test 1 and 2 (plan data/nve/fable_c3/GRADING.md): Fable's c3 FORMULA (part 1 §1.3)
evaluated at 60 digits with X, Y, Xi computed here by an independent route, not Fable's code and not its Kerr-frame
quadrature:
  * q(z; k) from its definition, q = (3/16)(G1'/G1 - G2'/G2)^2, G2 = f0^2 + c0^2, G1 = E^2 G2 - f0, with
    c0 = c_K + k c1 + k^2 c(2) from the Laurent series at infinity of c0'' = c_K'' sqrt(1 - k phi) (binomial in k),
    carried as a truncated power series in k (orders 0, 1, 2: exact Taylor coefficients, no differencing).
  * The variational equations of Y' = [[0, 1], [-q, 0]] Y (orders 0, 1, 2 in k) integrated round the circle |z| = R0
    and round a capsule lasso (winding +1 about r+ and p+, based at R0) by Gauss-Legendre collocation (implicit
    Runge-Kutta of order 2n, exact for this linear system up to the collocation error), at mp.dps = 60.
  * The Kerr basis is the eigenbasis P of the lasso monodromy at k = 0 (eigenvalues -m, -1/m); then
    N = P^-1 (M_C - I) P = k X + k^2 Y + ..., M1 = P^-1 M_L P = D (I + k Xi + ...).
Fable's formula is then applied to (X, Y, Xi, m). Checks reported with it: M_C(0) = I; P^-1 M_L(0) P diagonal;
invariance under a relative rescaling of the basis; the k^3 coefficient of F computed DIRECTLY by truncated-series
matrix algebra from the same monodromy coefficients (no formula); c2 against the engine; and the two registered
drop-a-term controls. Two discretisations (n, pieces) are run; their difference is the error estimate.
    NVE_SPIN=9/10 C3_R0=1.26391 python -I -u scripts/fable_c3_formula.py      (appends to data/nve/fable_c3/formula.jsonl)
"""
import json
import os
import random
import sys
import time

import mpmath as mp

mp.mp.dps = 60
SPIN = os.environ["NVE_SPIN"]
A = mp.mpf(int(SPIN.split("/")[0])) / int(SPIN.split("/")[1])
R0 = mp.mpf(os.environ["C3_R0"])
E2 = mp.mpf(16) / 25
KAP = A * mp.mpf(3) / 5
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nve", "fable_c3", "formula.jsonl")

# ---------------- Laurent data: c0'' = c_K'' sqrt(1 - k phi), in x = a^2/z^2
JL = int(68 * mp.log(10) / (2 * mp.log(R0 / A))) + 40


def ps_mul(p, q):
    r = [mp.mpf(0)] * (JL + 1)
    for i, pi in enumerate(p):
        if pi == 0:
            continue
        for j in range(0, JL + 1 - i):
            r[i + j] += pi * q[j]
    return r


def ps_inv(p):
    r = [mp.mpf(0)] * (JL + 1)
    r[0] = 1 / p[0]
    for n in range(1, JL + 1):
        r[n] = -mp.fsum(p[i] * r[n - i] for i in range(1, min(n, len(p) - 1) + 1)) / p[0]
    return r


def pad(lst):
    return [mp.mpf(v) for v in lst] + [mp.mpf(0)] * (JL + 1 - len(lst))


opx = pad([1, 1])
E0 = ps_mul(pad([3, -1]), ps_inv(ps_mul(opx, ps_mul(opx, opx))))          # (3 - x)/(1 + x)^3
PHI = ps_mul(pad([21, -18, 1]), ps_inv([10 * v for v in ps_mul(pad([3, -1]), pad([3, -1]))]))
# sqrt(1 - k phi) = 1 - (1/2) k phi - (1/8) k^2 phi^2 + ...
EM = [E0, [-v / 2 for v in ps_mul(E0, PHI)], [-v / 8 for v in ps_mul(E0, ps_mul(PHI, PHI))]]
CO = [[e / ((2 * j + 3) * (2 * j + 2)) for j, e in enumerate(Em)] for Em in EM]
DO = [[e / (2 * j + 3) for j, e in enumerate(Em)] for Em in EM]


def horner(c, x):
    s = mp.mpc(0)
    for v in reversed(c):
        s = s * x + v
    return s


def cfun(m, z):
    """c_m(z), c_m'(z): coefficient of k^m in c0 (m = 0 gives the Laurent c_K)."""
    w = 1 / z
    x = A * A * w * w
    return -4 * A * w * w * horner(CO[m], x), 4 * A * w**3 * horner(DO[m], x)


# ---------------- truncated series in k (order 2)
def s_mul(a, b):
    return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[1] * b[1] + a[2] * b[0])


def s_inv(b):
    i0 = 1 / b[0]
    i1 = -b[1] * i0 * i0
    i2 = -(b[2] * i0 + b[1] * i1) * i0
    return (i0, i1, i2)


def s_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def s_sc(c, a):
    return (c * a[0], c * a[1], c * a[2])


def qser(z):
    """(q0, q1, q2) at z: exact k-Taylor coefficients of q from its definition."""
    Dp = z * z + A * A
    f0 = 1 - 2 * z / Dp
    df0 = 2 * (z * z - A * A) / Dp**2
    Dp2 = z * z + A * A
    cs = [(-2 * A / Dp2, 4 * A * z / Dp2**2)] + [cfun(m, z) for m in (1, 2)]      # c_K in closed form
    c = (cs[0][0], cs[1][0], cs[2][0])
    dc = (cs[0][1], cs[1][1], cs[2][1])
    F0 = (f0, mp.mpc(0), mp.mpc(0))
    G2 = s_add(s_mul(F0, F0), s_mul(c, c))
    dG2 = s_sc(2, s_add(s_mul(F0, (df0, 0, 0)), s_mul(c, dc)))
    G1 = s_add(s_sc(E2, G2), (-f0, 0, 0))
    dG1 = s_add(s_sc(E2, dG2), (-df0, 0, 0))
    lg = s_add(s_mul(dG1, s_inv(G1)), s_sc(-1, s_mul(dG2, s_inv(G2))))
    return s_sc(mp.mpf(3) / 16, s_mul(lg, lg))


# ---------------- Gauss-Legendre collocation tableau on [0, 1]
def tableau(n):
    with mp.workdps(90):
        xs = []
        for i in range(1, n + 1):
            x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
            for _ in range(100):
                dx = mp.legendre(n, x) / mp.diff(lambda t: mp.legendre(n, t), x)
                x -= dx
                if abs(dx) < mp.mpf(10)**-85:
                    break
            xs.append(x)
        c = sorted([(1 + x) / 2 for x in xs])
        V = mp.matrix(n, n)
        for m in range(n):
            for j in range(n):
                V[m, j] = c[j]**m
        b = mp.lu_solve(V, mp.matrix([mp.mpf(1) / (m + 1) for m in range(n)]))
        a = []
        for i in range(n):
            ai = mp.lu_solve(V, mp.matrix([c[i]**(m + 1) / (m + 1) for m in range(n)]))
            a.append([ai[j] for j in range(n)])
    return [+v for v in c], [[+v for v in row] for row in a], [b[j] for j in range(n)]


def m2(a, b):
    return [[a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]]


def m2add(*ms):
    return [[mp.fsum(m[i][j] for m in ms) for j in range(2)] for i in range(2)]


def transport(pieces, tab, orders):
    """pieces: list of (zfun(s), dzfun(s)) on s in [0, 1]. Returns [Y0, Y1, Y2][:orders] at the end, Y(start) = I."""
    c, a, b = tab
    n = len(c)
    I2 = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
    Z2 = [[mp.mpc(0), mp.mpc(0)], [mp.mpc(0), mp.mpc(0)]]
    Ys = [I2] + [Z2] * (orders - 1)
    for zf, dzf in pieces:
        zs = [zf(ci) for ci in c]
        dzs = [dzf(ci) for ci in c]
        qs = [qser(z) for z in zs]
        G = [[[0, d], [-q[0] * d, 0]] for q, d in zip(qs, dzs)]                 # dz/ds * A0
        H = [[[[0, 0], [-q[m] * d, 0]] for q, d in zip(qs, dzs)] for m in (1, 2)]  # dz/ds * A1, A2
        M = mp.matrix(2 * n, 2 * n)
        for i in range(n):
            for j in range(n):
                for r in range(2):
                    for s in range(2):
                        M[2 * i + r, 2 * j + s] = (1 if (i == j and r == s) else 0) - a[i][j] * G[j][r][s]
        with mp.workdps(mp.mp.dps + 10):
            LU, piv = mp.mp.LU_decomp(M)
        stages = []
        for o in range(orders):
            # source term at each node: sum_{m>=1} H_m Y_{o-m}
            if o == 0:
                src = [Z2] * n
            elif o == 1:
                src = [m2(H[0][j], stages[0][j]) for j in range(n)]
            else:
                src = [m2add(m2(H[0][j], stages[1][j]), m2(H[1][j], stages[0][j])) for j in range(n)]
            St = []
            cols = []
            for col in range(2):
                rhs = mp.matrix(2 * n, 1)
                for i in range(n):
                    for r in range(2):
                        rhs[2 * i + r] = Ys[o][r][col] + mp.fsum(a[i][j] * src[j][r][col] for j in range(n))
                with mp.workdps(mp.mp.dps + 10):
                    cols.append(mp.mp.U_solve(LU, mp.mp.L_solve(LU, rhs, piv)))
            for j in range(n):
                St.append([[cols[0][2 * j], cols[1][2 * j]], [cols[0][2 * j + 1], cols[1][2 * j + 1]]])
            stages.append(St)
            incr = m2add(*[[[b[j] * v for v in row] for row in m2add(m2(G[j], St[j]), src[j])] for j in range(n)])
            Ys[o] = m2add(Ys[o], incr)
    return Ys


# ---------------- geometry
def kerr_roots():
    rr = mp.polyroots([E2 - 1, -(4 * E2 - 2), E2 * (4 + A * A) - A * A])
    rr = sorted(rr, key=lambda x: -mp.re(x))
    return mp.mpc(rr[0]), mp.mpc(rr[1]), mp.mpc(2, A), mp.mpc(2, -A)


def circle_pieces(R, npc):
    out = []
    for i in range(npc):
        t0 = 2 * mp.pi * i / npc
        dt = 2 * mp.pi / npc
        out.append((lambda s, t0=t0, dt=dt: R * mp.expj(t0 + dt * s), lambda s, t0=t0, dt=dt: 1j * dt * R * mp.expj(t0 + dt * s)))
    return out


def line(z0, z1):
    return (lambda s: z0 + (z1 - z0) * s, lambda s: z1 - z0)


def arc(cen, rad, th0, th1):
    return (lambda s: cen + rad * mp.expj(th0 + (th1 - th0) * s), lambda s: 1j * (th1 - th0) * rad * mp.expj(th0 + (th1 - th0) * s))


def split(piece, k):
    zf, dzf = piece
    return [(lambda s, i=i: zf((i + s) / k), lambda s, i=i: dzf((i + s) / k) / k) for i in range(k)]


def lasso_pieces(rp, rm, pp, pm, fine):
    """Capsule of radius delta round [r+, p+], counter-clockwise; entered from b = R0 along the ray b -> r+."""
    clear = min(abs(pm - rp), abs(rm - rp))
    delta = min(mp.mpf("0.15"), mp.mpf("0.4") * clear)
    e = (pp - rp) / abs(pp - rp)
    th = mp.arg(e)
    b = mp.mpc(R0)
    ent_dir = mp.arg(b - rp)                       # entry point on the r+ end cap
    ent = rp + delta * mp.expj(ent_dir)
    pcs = []
    pcs += split(line(b, ent), max(4, int(fine * abs(ent - b) / delta * 3)))
    # r+ end cap spans angles th + pi/2 .. th + 3pi/2 (counter-clockwise); entry angle lies inside it
    a_end = th + 3 * mp.pi / 2
    a_ent = ent_dir
    while a_ent < th + mp.pi / 2:
        a_ent += 2 * mp.pi
    while a_ent > a_end:
        a_ent -= 2 * mp.pi
    assert th + mp.pi / 2 <= a_ent <= a_end
    nseg = lambda length: max(3, int(fine * length / delta * 3))
    pcs += split(arc(rp, delta, a_ent, a_end), nseg(delta * (a_end - a_ent)))
    lo0, lo1 = rp + delta * mp.expj(th - mp.pi / 2), pp + delta * mp.expj(th - mp.pi / 2)
    pcs += split(line(lo0, lo1), nseg(abs(lo1 - lo0)))
    pcs += split(arc(pp, delta, th - mp.pi / 2, th + mp.pi / 2), nseg(delta * mp.pi))
    up0, up1 = pp + delta * mp.expj(th + mp.pi / 2), rp + delta * mp.expj(th + mp.pi / 2)
    pcs += split(line(up0, up1), nseg(abs(up1 - up0)))
    pcs += split(arc(rp, delta, th + mp.pi / 2, a_ent), nseg(delta * (a_ent - th - mp.pi / 2) + mp.mpf("1e-30")))
    pcs += split(line(ent, b), max(4, int(fine * abs(ent - b) / delta * 3)))
    return pcs, delta


def winding(pieces, pt, per=24):
    tot = mp.mpf(0)
    for zf, _ in pieces:
        prev = zf(0)
        for i in range(1, per + 1):
            cur = zf(mp.mpf(i) / per)
            tot += mp.arg((cur - pt) / (prev - pt))
            prev = cur
    return int(mp.nint(tot / (2 * mp.pi)))


# ---------------- Fable's formula (part 1 §1.3)
def fable_c3(X, Y, Xi, m):
    sh2 = ((m - 1 / m) / 2)**2
    circ = -4 * sh2 * (X[0][1] * Y[1][0] + X[1][0] * Y[0][1])
    las = (2 * (m * m - 1) * X[0][0] * X[1][0] * Xi[0][1] + 2 * (1 - m**-2) * X[0][0] * X[0][1] * Xi[1][0]
           - 2 * (m * m - m**-2) * Xi[0][0] * X[0][1] * X[1][0])
    return circ, las, -4 * sh2 * X[0][1] * X[1][0]


def tomat(M):
    return mp.matrix([[M[0][0], M[0][1]], [M[1][0], M[1][1]]])


def frommat(M):
    return [[M[0, 0], M[0, 1]], [M[1, 0], M[1, 1]]]


def direct_c3(MC, ML):
    """k^3 coefficient of F = tr[M1, M0] - 2 by truncated-series algebra in the Y basis (no formula)."""
    # series of matrices to order 3: M0 = I + k C1 + k^2 C2 + k^3 C3 (C3 unknown, but it cancels: shown below)
    # F = tr(N^2) - tr(M1 N M1^-1 N), N = M0 - I = O(k): the k^3 term needs N1, N2 only, and M1 to order 1.
    N1, N2 = tomat(MC[1]), tomat(MC[2])
    L0, L1 = tomat(ML[0]), tomat(ML[1])
    L0i = L0**-1
    Li1 = -L0i * L1 * L0i
    tr = lambda M: M[0, 0] + M[1, 1]
    # tr N^2 at k^3: 2 tr(N1 N2)
    t1 = 2 * tr(N1 * N2)
    # M1 N M1^-1 N at k^3: L0 N1 L0i N2 + L0 N2 L0i N1 + (L1 N1 L0i + L0 N1 Li1) N1
    t2 = tr(L0 * N1 * L0i * N2 + L0 * N2 * L0i * N1 + (L1 * N1 * L0i + L0 * N1 * Li1) * N1)
    c2d = tr(N1 * N1) - tr(L0 * N1 * L0i * N1)
    return t1 - t2, c2d


def run(n, npc, fine):
    t0 = time.time()
    tab = tableau(n)
    rp, rm, pp, pm = kerr_roots()
    circ = circle_pieces(R0, npc)
    las, delta = lasso_pieces(rp, rm, pp, pm, fine)
    wind = [winding(las, p) for p in (rp, rm, pp, pm)]
    MC = transport(circ, tab, 3)
    ML = transport(las, tab, 2)
    I2 = mp.eye(2)
    circ_triv = mp.mnorm(tomat(MC[0]) - I2, 1)
    ev, P = mp.eig(tomat(ML[0]))
    Pi = P**-1
    Dm = Pi * tomat(ML[0]) * P
    offd = max(abs(Dm[0, 1]), abs(Dm[1, 0]))
    m = -Dm[0, 0]
    X = frommat(Pi * tomat(MC[1]) * P)
    Y = frommat(Pi * tomat(MC[2]) * P)
    Dinv = mp.diag([1 / Dm[0, 0], 1 / Dm[1, 1]])
    Xi = frommat(Dinv * Pi * tomat(ML[1]) * P)
    cc, cl, c2 = fable_c3(X, Y, Xi, m)
    # invariance under a relative rescaling of the eigenbasis (and the swap v+ <-> v-)
    random.seed(7)
    s = mp.mpc(random.uniform(0.3, 3), random.uniform(-2, 2))
    Ps = P * mp.diag([1, s])
    Pis = Ps**-1
    Xs, Ys = frommat(Pis * tomat(MC[1]) * Ps), frommat(Pis * tomat(MC[2]) * Ps)
    Xis = frommat(Dinv * Pis * tomat(ML[1]) * Ps)
    ccs, cls, _ = fable_c3(Xs, Ys, Xis, m)
    Psw = P * mp.matrix([[0, 1], [1, 0]])
    Pisw = Psw**-1
    Dsw = mp.diag([Dm[1, 1], Dm[0, 0]])
    Xw, Yw = frommat(Pisw * tomat(MC[1]) * Psw), frommat(Pisw * tomat(MC[2]) * Psw)
    Xiw = frommat(Dsw**-1 * Pisw * tomat(ML[1]) * Psw)
    ccw, clw, _ = fable_c3(Xw, Yw, Xiw, -Dsw[0, 0])
    d3, d2 = direct_c3(MC, ML)
    kom = mp.log(m)
    return dict(n=n, pieces_circle=npc, lasso_pieces=len(las), fine=fine, delta=mp.nstr(delta, 6), winding=wind,
                circle_trivial=mp.nstr(circ_triv, 3), lasso_offdiag=mp.nstr(offd, 3),
                kappa_omega=[mp.nstr(mp.re(kom), 20), mp.nstr(mp.im(kom), 20)],
                c2=c2, c3=cc + cl, c3_circle=cc, c3_lasso=cl,
                c3_rescaled=ccs + cls, c3_swapped=ccw + clw, c3_direct=d3, c2_direct=d2,
                X=X, Y=Y, Xi=Xi, time=round(time.time() - t0, 1))


def cs(z):
    return [mp.nstr(mp.re(z), 40), mp.nstr(mp.im(z), 40)]


if __name__ == "__main__":
    T0 = time.time()
    rows = []
    for (n, npc, fine) in ((16, 64, 1), (22, 96, 2)):
        r = run(n, npc, fine)
        rows.append(r)
        print(f"spin {SPIN} R0 {mp.nstr(R0, 6)} n={n} circle pieces {npc} lasso pieces {r['lasso_pieces']} "
              f"delta {r['delta']} winding (r+, r-, p+, p-) {r['winding']}: circle M(0)-I {r['circle_trivial']}, "
              f"lasso offdiag {r['lasso_offdiag']}, kappa*omega {r['kappa_omega']}  ({r['time']}s)", flush=True)
        print(f"  c2 {mp.nstr(r['c2'], 25)}   c2 direct {mp.nstr(r['c2_direct'], 25)}", flush=True)
        print(f"  c3 FORMULA {mp.nstr(r['c3'], 30)}\n  c3 direct  {mp.nstr(r['c3_direct'], 30)}\n"
              f"  rescaled {mp.nstr(r['c3_rescaled'], 30)}  swapped {mp.nstr(r['c3_swapped'], 30)}", flush=True)
        print(f"  controls: lasso term dropped {mp.nstr(r['c3_circle'], 15)}; circle Y dropped {mp.nstr(r['c3_lasso'], 15)}", flush=True)
    a_, b_ = rows
    disc = abs(a_["c3"] - b_["c3"]) / abs(b_["c3"])
    print(f"  discretisation difference |c3(n=16) - c3(n=22)| / |c3| = {mp.nstr(disc, 3)}", flush=True)
    rec = dict(spin=SPIN, R0=mp.nstr(R0, 10), dps=mp.mp.dps, laurent_terms=JL,
               c2=cs(b_["c2"]), c3=cs(b_["c3"]), c3_circle_only=cs(b_["c3_circle"]), c3_lasso_only=cs(b_["c3_lasso"]),
               c3_direct=cs(b_["c3_direct"]), c3_rescaled=cs(b_["c3_rescaled"]), c3_swapped=cs(b_["c3_swapped"]),
               c3_coarse=cs(a_["c3"]), disc_rel=mp.nstr(disc, 3),
               winding=b_["winding"], circle_trivial=b_["circle_trivial"], lasso_offdiag=b_["lasso_offdiag"],
               kappa_omega=b_["kappa_omega"],
               X=[[cs(v) for v in row] for row in b_["X"]], Y=[[cs(v) for v in row] for row in b_["Y"]],
               Xi=[[cs(v) for v in row] for row in b_["Xi"]], time=round(time.time() - T0, 1),
               stamp=time.strftime("%F %T"))
    with open(OUT, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(f"DONE {time.time() - T0:.0f}s", flush=True)
