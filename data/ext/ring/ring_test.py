#!/usr/bin/env python3
"""Black ring one-day test, as registered in RING_REGISTRATION.md (fe7ae8b, amendment A1 7be1fde). Builder, Ricci check, D1, group test, controls, plants.
    python data/ext/ring/ring_test.py OUT.json          (one core; stdout is the log)"""
import itertools, json, os, sys, time
import mpmath as mp
import sympy as sp
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
R = sp.Rational
x, y, X, c, rho = sp.symbols("x y X c rho")
REC = dict(checks=[], cases={})
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


def check(name, ok, note=""):
    say(("OK   " if ok else "FAIL ") + name, note)
    REC["checks"].append((name, bool(ok), note))
    return bool(ok)


# ------------------------------------------------------------------ metrics (rational; the coordinate list, then g)
def ring(nu, lam, C):
    F = lambda s: 1 + lam*s
    G = lambda s: (1 - s**2)*(1 + nu*s)
    om, pre = C*(1 + y)/F(y), F(x)/(x - y)**2
    g = sp.zeros(5)                                    # t, x, y, phi, psi
    g[0, 0] = -F(y)/F(x); g[0, 4] = g[4, 0] = F(y)/F(x)*om
    g[4, 4] = -F(y)/F(x)*om**2 - pre*G(y)/F(y)
    g[1, 1], g[2, 2], g[3, 3] = pre/G(x), -pre/G(y), pre*G(x)/F(x)
    return g, (x, y)


def myers_perry(m, a):
    """5D, one spin; X = r^2, c = cos(theta)"""
    Sg, s2 = X + a**2*c**2, 1 - c**2
    g = sp.zeros(5)                                    # t, X, c, phi, psi
    g[0, 0] = -1 + m/Sg; g[0, 3] = g[3, 0] = -m*a*s2/Sg
    g[3, 3] = (X + a**2)*s2 + m*a**2*s2**2/Sg; g[4, 4] = X*c**2
    g[1, 1], g[2, 2] = Sg/(X + a**2 - m)/(4*X), Sg/s2
    return g, (X, c)


def ricci_at(g, co, point):
    """exact Ricci tensor at a rational point: metric depends on co only, at matrix positions 1 and 2"""
    sub = dict(zip(co, point))
    ev = lambda M: M.applyfunc(lambda e: sp.Rational(sp.cancel(e).subs(sub)) if e != 0 else sp.Integer(0))
    n, pos = 5, {1: co[0], 2: co[1]}
    G0 = ev(g)
    D = {i: ev(g.diff(v)) for i, v in pos.items()}
    DD = {(i, j): ev(g.diff(v, w)) for i, v in pos.items() for j, w in pos.items()}
    Z = sp.zeros(n)
    d = lambda i: D.get(i, Z)
    dd = lambda i, j: DD.get((i, j), Z)
    Gi = G0.inv()
    dGi = {i: -Gi*d(i)*Gi for i in range(n)}
    low = lambda k, i, j: (d(i)[k, j] + d(j)[k, i] - d(k)[i, j])/2
    dlow = lambda l, k, i, j: (dd(l, i)[k, j] + dd(l, j)[k, i] - dd(l, k)[i, j])/2
    L = [[[low(k, i, j) for j in range(n)] for i in range(n)] for k in range(n)]
    Gam = [[[sum(Gi[k, s]*L[s][i][j] for s in range(n)) for j in range(n)] for i in range(n)] for k in range(n)]

    def dGam(l, k, i, j):
        if l not in pos:
            return 0
        return sum(dGi[l][k, s]*L[s][i][j] + Gi[k, s]*dlow(l, s, i, j) for s in range(n))
    out = []
    for i in range(n):
        for j in range(i, n):
            r = sum(dGam(k, k, i, j) for k in range(n)) - sum(dGam(j, k, i, k) for k in range(n))
            r += sum(Gam[k][k][s]*Gam[s][i][j] - Gam[k][j][s]*Gam[s][i][k] for k in range(n) for s in range(n))
            out.append(sp.nsimplify(r))
    return out


# ------------------------------------------------------------------ the builder (registration section 2)
def build(g, co, along, sub, E, pph, pps):
    """along: 0 or 1 (which of co is the plane coordinate); sub: the other one as a function of rho. Returns p, q, and the regular pieces."""
    var, per = co[along], co[1 - along]
    gi = g.inv().applyfunc(sp.cancel)
    Aal, Ape = gi[1 + along, 1 + along], gi[2 - along, 2 - along]
    Wf = sp.together(gi[0, 0]*E**2 - 2*gi[0, 3]*E*pph - 2*gi[0, 4]*E*pps + gi[3, 3]*pph**2 + 2*gi[3, 4]*pph*pps + gi[4, 4]*pps**2)
    A = sp.cancel(Aal.subs(per, sub)); W = sp.cancel(Wf.subs(per, sub)); B = sp.cancel(Ape.subs(per, sub)/sp.diff(sub, rho)**2)
    ser = lambda e, k: sp.cancel(sp.diff(e, rho, k).subs(rho, 0)/sp.factorial(k))
    for e, nm in ((A, "A"), (B, "B"), (W, "W")):
        if sp.cancel(ser(e, 1)) != 0:
            raise RuntimeError("odd term in " + nm)
    b, a0, a1, w0, w1 = ser(B, 0), ser(A, 0), ser(A, 2), ser(W, 0), ser(W, 2)
    Pi = sp.cancel(-1 - w0)
    cc = sp.cancel(a1/a0*Pi + w1)
    s2 = sp.cancel(a0*Pi/b**2)
    p = sp.cancel(sp.diff(s2, var)/s2/2)
    q = sp.cancel(cc*b/(a0*Pi))
    return dict(p=p, q=q, var=var, A=A, B=B, W=W, Pi=Pi)


# ------------------------------------------------------------------ monodromy of v'' + Q v = 0, Q = q - p'/2 - p^2/4
def polyc(e, var):
    return [mp.mpf(int(t.p))/mp.mpf(int(t.q)) for t in sp.Poly(e, var).all_coeffs()[::-1]]


class Eq:
    def __init__(self, Q, var, K, frac):
        n, d = sp.fraction(sp.cancel(Q))
        self.N, self.D, self.K, self.frac = polyc(n, var), polyc(d, var), K, frac
        sq = sp.Poly(sp.prod(f for f, _ in sp.factor_list(d, var)[1]), var)
        cs = [mp.mpf(int(t.p))/mp.mpf(int(t.q)) for t in sq.all_coeffs()]
        self.sing = [mp.mpc(r) for r in mp.polyroots(cs, maxsteps=500, extraprec=400)]

    def shift(self, P, w):
        out = list(map(mp.mpc, P)); n = len(out)
        for i in range(n):
            for j in range(n - 2, i - 1, -1):
                out[j] += w*out[j + 1]
        return out

    def qser(self, w):
        N, D, K = self.shift(self.N, w), self.shift(self.D, w), self.K
        o = []
        for k in range(K + 1):
            s = N[k] if k < len(N) else mp.mpc(0)
            for j in range(1, min(k, len(D) - 1) + 1):
                s -= D[j]*o[k - j]
            o.append(s/D[0])
        return o

    def walk(self, path, Y=None):
        Y = Y or [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
        for A, B in zip(path[:-1], path[1:]):
            w = mp.mpc(A)
            while abs(B - w) > mp.mpf(10)**(-mp.mp.dps + 5):
                hm = self.frac*min(abs(w - s) for s in self.sing)
                seg = B - w
                h = seg if abs(seg) <= hm else seg/abs(seg)*hm
                r = self.qser(w); K = self.K; Yn = [[0, 0], [0, 0]]
                for col in range(2):
                    v = [Y[0][col], Y[1][col]]
                    for k in range(K - 1):
                        v.append(-mp.fsum(r[j]*v[k - j] for j in range(k + 1))/((k + 1)*(k + 2)))
                    Yn[0][col] = mp.fsum(v[k]*h**k for k in range(K + 1))
                    Yn[1][col] = mp.fsum(k*v[k]*h**(k - 1) for k in range(1, K + 1))
                Y, w = Yn, w + h
        return Y


mul = lambda A, B: [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                    [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]
inv = lambda A: [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]                # det 1
tr = lambda A: A[0][0] + A[1][1]
det = lambda A: A[0][0]*A[1][1] - A[0][1]*A[1][0]
dist = lambda A, B: mp.sqrt(sum(abs(A[i][j] - B[i][j])**2 for i in range(2) for j in range(2)))
ID = [[mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]]
comm = lambda A, B: mul(mul(A, B), mul(inv(A), inv(B)))


def monodromies(Q, var, dps, K, frac, base, oldkey=False):
    mp.mp.dps = dps
    eq = Eq(Q, var, K, frac)
    b = mp.mpc(base)
    S = sorted(eq.sing, key=lambda s: float(mp.arg((s - b)/mp.mpc(0, 1 if oldkey else -1))))     # A1: argument seen from b, cut pointing UP (old key: down)
    Ms, clear = [], mp.inf
    for s in S:
        r = min(abs(s - o) for o in S if o is not s)/4
        u = (b - s)/abs(b - s); e = s + r*u
        for o in S:
            if o is not s:
                t = max(0, min(1, float(mp.re((o - b)*mp.conj(e - b))/abs(e - b)**2)))
                clear = min(clear, abs(b + t*(e - b) - o))
        circ = [s + r*u*mp.expjpi(mp.mpf(j)/12) for j in range(25)]
        Ms.append(eq.walk([b, e] + circ[1:] + [b]))
    Rb = 3*max(abs(s) for s in S) + 3
    top = mp.mpc(0, 1)*Rb
    big = eq.walk([b, top] + [top*mp.expjpi(mp.mpf(j)/24) for j in range(1, 49)] + [b])
    prod = ID
    for M in Ms:                                                              # time order = order of argument
        prod = mul(M, prod)
    return dict(S=S, M=Ms, big=big, closure=dist(prod, big)/(1 + dist(big, [[0, 0], [0, 0]])), det=max(abs(det(M) - 1) for M in Ms), clear=clear)


def group_test(name, Q, var, base=1j):
    a = monodromies(Q, var, 50, 130, mp.mpf("0.4"), base)
    b = monodromies(Q, var, 70, 150, mp.mpf("0.3"), base)
    agree = max(dist(A, B)/(1 + dist(B, [[0, 0], [0, 0]])) for A, B in zip(a["M"], b["M"]))
    mp.mp.dps = 50
    Ms = a["M"]
    gates = dict(closure=float(a["closure"]), det=float(a["det"]), agree=float(agree), clearance=float(a["clear"]))
    gates_ok = a["closure"] < mp.mpf("1e-30") and a["det"] < mp.mpf("1e-40") and agree < mp.mpf("1e-30")
    fin = [2, -2, 1, -1, 0, mp.sqrt(2), -mp.sqrt(2), (1 + mp.sqrt(5))/2, -(1 + mp.sqrt(5))/2, (mp.sqrt(5) - 1)/2, -(mp.sqrt(5) - 1)/2]
    ev = {(i, j): mul(Ms[i], Ms[j]) for i, j in itertools.combinations(range(len(Ms)), 2)}
    e5 = mp.mpf("1e-10")
    sl2, wit, worst = False, None, mp.mpf(0)
    for (k1, A), (k2, B) in itertools.combinations(ev.items(), 2):
        worst = max(worst, dist(comm(A, B), ID))
        Fv = tr(comm(A, B)) - 2
        for P, Qm, kp, kq in ((A, B, k1, k2), (B, A, k2, k1)):
            if abs(Fv) > e5 and abs(tr(P)) > e5 and min(abs(tr(Qm) - f) for f in fin) > e5 and not sl2:
                sl2, wit = True, (kp, kq, mp.nstr(Fv, 12), mp.nstr(tr(P), 12), mp.nstr(tr(Qm), 12))
    if len(ev) == 1:
        worst = mp.mpf(0)
    verdict = "INDETERMINATE" if not gates_ok else ("SL2" if sl2 else ("ABELIAN" if worst < mp.mpf("1e-25") else "INDETERMINATE"))
    say(f"group {name}: {len(a['S'])} finite points {[mp.nstr(s, 6) for s in a['S']]}; traces {[mp.nstr(tr(M), 6) for M in Ms]}; gates {gates} "
        f"{'PASS' if gates_ok else 'FAIL'}; worst even commutator {mp.nstr(worst, 5)}; witness {wit} -> {verdict}")
    REC["cases"][name] = dict(points=[mp.nstr(s, 30) for s in a["S"]], traces=[mp.nstr(tr(M), 30) for M in Ms], M=[[[mp.nstr(e, 30) for e in row] for row in M] for M in Ms], gates=gates, gates_ok=bool(gates_ok),
                              worst=mp.nstr(worst, 10), witness=wit, verdict=verdict)
    return verdict, Ms, a


def nform(p, q, var):
    return sp.cancel(q - sp.diff(p, var)/2 - p**2/4)


# ------------------------------------------------------------------ D1: nonlinear Hamilton equations against the normal equation
def gbs(f, t0, t1, Y0, nseg, kmax=12):
    """Gragg-Bulirsch-Stoer on nseg equal steps, kmax extrapolation columns"""
    Y, H = list(Y0), (t1 - t0)/nseg
    err = mp.mpf(0)
    for s in range(nseg):
        t = t0 + s*H; T = []
        for k in range(1, kmax + 1):
            n = 2*k; h = H/n
            z0 = Y; z1 = [a + h*b for a, b in zip(Y, f(t, Y))]
            for m in range(1, n):
                z0, z1 = z1, [a + 2*h*b for a, b in zip(z0, f(t + m*h, z1))]
            S = [(a + b + h*d)/2 for a, b, d in zip(z1, z0, f(t + H, z1))]
            row = [S]
            for j in range(1, k):
                fac = (mp.mpf(k)/(k - j))**2 - 1
                row.append([u + (u - v)/fac for u, v in zip(row[j - 1], T[k - 2][j - 1])])
            T.append(row)
        err = max([err] + [abs(u - v) for u, v in zip(T[-1][-1], T[-2][-1])])
        Y = T[-1][-1]
    return Y, err


def d1(bld, q_used, label, rho0=mp.mpf("1e-8")):
    mp.mp.dps = 40
    v = bld["var"]
    A, B, W = bld["A"], bld["B"], bld["W"]
    lam = lambda e: sp.lambdify((v, rho), e, "mpmath")
    fn = {n: lam(e) for n, e in dict(A=A, B=B, W=W, Ar=sp.diff(A, rho), Br=sp.diff(B, rho), Wr=sp.diff(W, rho)).items()}
    fp, fq = sp.lambdify(v, bld["p"], "mpmath"), sp.lambdify(v, q_used, "mpmath")

    def full(s, Y):
        r, pr = Y
        a, bb, w = fn["A"](s, r), fn["B"](s, r), fn["W"](s, r)
        p2 = (-1 - w - bb*pr**2)/a                                     # from H = -1/2
        px = mp.sqrt(p2); sdot = a*px
        return [bb*pr/sdot, -(fn["Ar"](s, r)*p2 + fn["Br"](s, r)*pr**2 + fn["Wr"](s, r))/2/sdot]
    worst, werr = mp.mpf(0), mp.mpf(0)
    s0, s1 = mp.mpf(-1)/2, mp.mpf(1)/2
    for r0, pr0 in ((rho0, mp.mpf(0)), (rho0, rho0), (rho0, -2*rho0)):
        d0 = full(s0, [r0, pr0])[0]
        Yf, e1 = gbs(full, s0, s1, [r0, pr0], 24)
        Yl, e2 = gbs(lambda s, Y: [Y[1], -fp(s)*Y[1] - fq(s)*Y[0]], s0, s1, [mp.mpf(1), d0/r0], 24)
        worst = max(worst, abs(Yf[0]/r0 - Yl[0])/max(1, abs(Yl[0]))); werr = max(werr, e1/rho0, e2)
    say(f"D1 {label}: worst relative difference {mp.nstr(worst, 5)} (integration error {mp.nstr(werr, 3)})")
    return worst, werr


def main():
    ok = True
    P0 = dict(nu=R(1, 3), lam=R(3, 5), C=R(4, 5))
    # ---- Ricci check
    pts = [(R(1, 2), R(-3, 2)), (R(-1, 3), R(-5, 4)), (R(2, 7), R(-7, 3)), (R(-3, 4), R(-11, 10))]
    g, co = ring(**P0)
    ok &= check("Ricci-flat, balanced (1/3, 3/5, 4/5), 15 components at 4 rational points", all(r == 0 for pt in pts for r in ricci_at(g, co, pt)))
    for nu, la, C in ((R(1, 6), R(1, 3), R(1, 3)), (R(1, 3), R(1, 2), R(1, 2))):
        assert C**2 == la*(la - nu)*(1 + la)/(1 - la)
        gu, cu = ring(nu, la, C)
        ok &= check(f"Ricci-flat, unbalanced ({nu}, {la}, {C}), 2 points", all(r == 0 for pt in pts[:2] for r in ricci_at(gu, cu, pt)))
    gp, cp = ring(P0["nu"], P0["lam"], 2*P0["C"])
    bad = [r for r in ricci_at(gp, cp, pts[0]) if r != 0]
    ok &= check("PLANT 1 (2C in the metric) is refused by the Ricci check", len(bad) > 0, f"{len(bad)} nonzero components")
    gm, cm = myers_perry(R(5, 2), R(3, 4))
    ok &= check("Myers-Perry (m = 5/2, a = 3/4) Ricci-flat, 2 points", all(r == 0 for pt in ((R(7, 2), R(1, 3)), (R(5), R(3, 4))) for r in ricci_at(gm, cm, pt)))
    if not ok:
        return finish(False)

    # ---- orbits
    nu, la, C = P0["nu"], P0["lam"], P0["C"]
    F = lambda s: 1 + la*s
    y_sub, x_sub = -1 - rho**2, 1 - rho**2
    V = {}
    blds = {}
    for E in (R(5, 4), R(4, 5)):
        for nm, pph in (("O1", 0), ("O2", R(1, 2))):
            b = build(g, co, 0, y_sub, E, pph, 0)
            L = E**2*F(x)/(1 - la) - 1
            N = (1 - x)*(1 + nu*x)*L - (x + 1)*pph**2
            qh = (1 - nu)/(2*(1 + x)*N)*(2*L/(x + 1) - E**2*la*F(x)/(1 - la)**2 + (x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x)))
            ok &= check(f"{nm} E = {E}: the builder's q equals the registered formula", sp.cancel(b["q"] - qh) == 0)
            blds[(nm, E)] = b
        blds[("O3", E)] = build(g, co, 1, x_sub, E, 0, 0)
    # D1
    for nm in ("O1", "O2"):
        w, e = d1(blds[(nm, R(5, 4))], blds[(nm, R(5, 4))]["q"], f"{nm} E = 5/4")
        ok &= check(f"D1 {nm}: relative difference < 1e-12", w < mp.mpf("1e-12") and e < mp.mpf("1e-14"), mp.nstr(w, 4))
    E = R(5, 4); L = E**2*F(x)/(1 - la) - 1
    extra = (1 - nu)/(2*(1 + x)*(1 - x)*(1 + nu*x)*L)*(x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x))     # one more C^2 term: 2C^2 in q
    q2 = sp.cancel(blds[("O1", E)]["q"] + extra)
    w, e = d1(blds[("O1", E)], q2, "PLANT 2 (2 C^2 in q)")
    ok &= check("PLANT 2 is refused by D1 (difference > 1e-3)", w > mp.mpf("1e-3"), mp.nstr(w, 4))
    # group tests
    for (nm, E_), b in blds.items():
        V[(nm, E_)] = group_test(f"{nm} E = {E_}", nform(b["p"], b["q"], b["var"]), b["var"])[0]
    v2 = group_test("PLANT 2 in the group test (expected not to notice)", nform(blds[("O1", E)]["p"], q2, x), x)[0]
    REC["plant2_group"] = v2
    say(f"plant 2 in the group test: {v2} (registered: expected not to notice, i.e. SL2)")
    # A1: revert controls on O1, E = 5/4; each must FAIL its own gate
    Q1 = nform(blds[("O1", E)]["p"], blds[("O1", E)]["q"], x)
    r1 = monodromies(Q1, x, 50, 130, mp.mpf("0.4"), 1j, oldkey=True)
    ok &= check("R1 (old order key) fails the closure gate", r1["closure"] > mp.mpf("1e-30"), mp.nstr(r1["closure"], 4))
    r2 = monodromies(Q1, x, 50, 80, mp.mpf("0.4"), 1j)
    ok &= check("R2 (order 80) fails the det gate", r2["det"] > mp.mpf("1e-40"), mp.nstr(r2["det"], 4))
    # flat
    gf, cf = ring(R(0), R(0), R(0))
    bf = build(gf, cf, 0, y_sub, R(5, 4), 0, 0)
    mp.mp.dps = 50
    eqf = Eq(nform(bf["p"], bf["q"], x), x, 130, mp.mpf("0.4"))
    Y = eqf.walk([mp.mpc(0), mp.mpc(0.5)])
    # v = rho * exp(int p/2); p = -1/(1-x^2): exp(int_0^x p/2) = ((1-x)/(1+x))^(1/4)
    h = lambda t: ((1 - t)/(1 + t))**(mp.mpf(1)/4)
    f1, f2 = (lambda t: (1 + t)*h(t)), (lambda t: mp.sqrt(1 - t*t)*h(t))
    d = lambda f, t: mp.diff(f, t)
    t = mp.mpf("0.5")
    with mp.workdps(90):
        d1_, d2_ = [(f(mp.mpf(0)), mp.diff(f, mp.mpf(0)), f(t), mp.diff(f, t)) for f in (f1, f2)]
    err = max(abs(Y[0][0]*k[0] + Y[0][1]*k[1] - k[2]) + abs(Y[1][0]*k[0] + Y[1][1]*k[1] - k[3]) for k in (d1_, d2_))
    ok &= check("flat: the two closed-form solutions reproduced to 1e-40", err < mp.mpf("1e-40"), mp.nstr(err, 3))
    vf = group_test("flat", nform(bf["p"], bf["q"], x), x)[0]
    ok &= check("flat ABELIAN", vf == "ABELIAN", vf)
    # Myers-Perry
    for nm, sub, pph, pps in (("MP theta = pi/2, p_phi = 0", rho, 0, 0), ("MP theta = pi/2, p_phi = 1/2", rho, R(1, 2), 0),
                              ("MP theta = 0, p_psi = 0", 1 - rho**2, 0, 0), ("MP theta = 0, p_psi = 1/2", 1 - rho**2, 0, R(1, 2))):
        b = build(gm, cm, 0, sub, R(5, 4), pph, pps)
        v = group_test(nm, nform(b["p"], b["q"], X), X)[0]
        ok &= check(nm + " ABELIAN", v == "ABELIAN", v)
    # RESULTS 158, through this engine, with 158's derived-subgroup test
    import _nve_monodromy as M158
    z = M158.z
    for nm, f0, E_, want in (("K", M158.CASES[0][1], R(4, 5), "SOLVABLE"), ("Z", M158.CASES[1][1], R(4, 5), "SOLVABLE"),
                             ("A3", M158.CASES[4][1], R(7, 10), "NON-SOLVABLE"), ("B3", M158.CASES[5][1], R(3, 5), "NON-SOLVABLE")):
        Pz = sp.cancel(E_**2 - f0)
        Q = sp.cancel(R(3, 16)*(sp.diff(Pz, z)/Pz)**2)
        r = monodromies(Q, z, 50, 130, mp.mpf("0.4"), mp.mpc("2.3", "3.1"))
        an = M158.analyse(r["M"])
        say(f"RESULTS 158 {nm}: {len(r['S'])} points, closure {mp.nstr(r['closure'], 3)}, worst second commutator {an['worst_comm']:.3e} -> {an['verdict']} (recorded: {want})")
        REC["cases"]["158 " + nm] = dict(verdict=an["verdict"], worst=an["worst_comm"], closure=float(r["closure"]))
        ok &= check(f"RESULTS 158 {nm} reproduced", an["verdict"] == want, an["verdict"])
    ok &= check("plant 2 in the group test: SL2, as registered (the group test cannot see it)", v2 == "SL2", v2)
    # verdict
    main_ok = all(V[("O1", e)] == "SL2" and V[("O2", e)] == "SL2" and V[("O3", e)] == "ABELIAN" for e in (R(5, 4), R(4, 5)))
    anti = any(V[(o, e)] == "ABELIAN" for o in ("O1", "O2") for e in (R(5, 4), R(4, 5)))
    REC["orbits"] = {f"{k[0]} E = {k[1]}": v for k, v in V.items()}
    return finish(ok, main_ok, anti)


def finish(ok, main_ok=False, anti=False):
    if not ok:
        verdict = "INDETERMINATE or FAIL: see the failed checks"
        failed = [n for n, o, _ in REC["checks"] if not o]
        if any(n.startswith(("Ricci-flat", "D1 O")) for n in failed):
            verdict = "FAIL (metric or equation)"
        else:
            verdict = "INDETERMINATE (a control or a gate failed)"
    else:
        verdict = "PASS" if main_ok else ("FAIL (O1 or O2 ABELIAN)" if anti else "INDETERMINATE")
    REC["verdict"] = verdict
    say("VERDICT", verdict)
    json.dump(REC, open(sys.argv[1], "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
