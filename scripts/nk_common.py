#!/usr/bin/env python3
"""Common-mode and junction checks near Kerr (H10; NEARKERR_COMMON_REGISTRATION.md): the second program at ONE recorded
end node per spin (0.9: k = 1/80, 0.3: k = 1/320), on the PUBLISHED segment's loops. Certifies nothing; data only (P-b is
not read). Arms J (junction), D (deformed lasso), B (moved base), W (winding at the actual k), I (det = 1), L (local loop
trace 0 and M^2 = -I); controls that must fail. Exit 0 all PASS and controls as stated; 2 FAIL (a hold); 3 UNRESOLVED or
NO POWER; 4 a control or twin misbehaved (no reading); 5 read-back mismatch.
    NVE_SPIN R1_R0 R1_KC=<published k_c> R1_HALF R1_CODE=x NODES=<new segment's node file> FLOATS=<published floats>
    OUTJ=/dev/null K=<k as a fraction> NODEKEY=<suffix, e.g. |node0> REPORT=<json> <.venv python> -I -u scripts/nk_common.py run
    ... scripts/nk_common.py selftest      (pure geometry and comparator tests; no engine)"""
import cmath
import json
import math
import os
import sys
import time
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
NAMES = ("F", "T0", "T1")
RES = []


def wind(poly, c):
    """Winding number of a closed polygon about c, as a float (0 or 1 up to rounding)."""
    t = 0.0
    for a, b in zip(poly[:-1], poly[1:]):
        t += cmath.phase((b - c) / (a - c))
    return t / (2 * math.pi)


def winds(poly, pts):
    p = [complex(z) for z in poly]
    return [round(wind(p, complex(c)), 6) for c in pts]


def is_expected(w, want):
    return all(abs(a - b) < 1e-6 for a, b in zip(w, want)) and len(w) == len(want)


def cap_lasso(mp, seg_dist, r, p, others, b, mult=1, npts=24, dmax="0.15"):
    """KC.capsule_lasso with the clearance radius times `mult` and `npts` points per cap (mult 1, npts 24 = the original)."""
    clear = min(seg_dist(c, r, p) for c in others)
    delta = mp.mpf(mult) * min(mp.mpf(dmax), mp.mpf("0.4") * clear)
    e = (p - r) / abs(p - r)
    th = mp.arg(e)
    cap = [p + delta * mp.expj(th - mp.pi / 2 + mp.pi * j / npts) for j in range(npts + 1)]
    cap += [r + delta * mp.expj(th + mp.pi / 2 + mp.pi * j / npts) for j in range(npts + 1)]
    i0 = min(range(len(cap)), key=lambda i: abs(cap[i] - b))
    ring = cap[i0:] + cap[:i0] + [cap[i0]]
    return [mp.mpc(b)] + ring + [mp.mpc(b)]


def local_loop(mp, c, others, b, n=64):
    """A based simple loop about c alone: straight tail to the nearest point of a circle of radius 0.4 x the distance to
    the nearest other singular point (at most 0.15), once counter-clockwise, and back."""
    d = min(abs(c - o) for o in others)
    R = min(mp.mpf("0.15"), mp.mpf("0.4") * d)
    th = mp.arg(b - c)
    ring = [c + R * mp.expj(th + 2 * mp.pi * j / n) for j in range(n + 1)]
    return [mp.mpc(b)] + ring + [mp.mpc(b)]


def check(nm, ok, note=""):
    RES.append((nm, bool(ok)))
    print(f"   {nm}: {'PASS' if ok else 'FAIL'}  ({note})", flush=True)
    return bool(ok)


class Run:
    """One engine set-up at (setting, k, R0): LauD, the walked singular points, the Walker, with nk_gate's patches."""

    def __init__(self, N, name, k, R0=None, K=None, qscale=None):
        import mpmath as mp
        self.N, self.mp, self.name = N, mp, name
        K_, st, D, dps = N.SET[name]
        self.K, self.st, self.D, self.dps = (K_ if K is None else K), st, D, dps
        self.k, self.R0, self.qscale = k, R0 or N.G.R0S, qscale

    def __enter__(self):
        N, mp = self.N, self.mp
        mp.mp.dps = self.dps
        for x in N.SEEN.values():
            x.clear()
        K, q = self.K, self.qscale
        rs = N.r_series_rec if q is None else (lambda pr, z0, KK: [(1 + mp.mpf(q)) * v for v in N.r_series_rec(pr, z0, KK)])
        N.L.step = lambda pr, z0, h, Y, K_=None: N._STEP(pr, z0, h, Y, K=K)
        N.L.r_series, N.L.Walker = rs, N.WalkerRec
        lau = N.LauD(mp.mpf(self.R0))
        lau.D = self.D
        kk = mp.mpc(mp.mpf(self.k.numerator) / self.k.denominator, 0)
        cur = N.S.kerr_points()
        for jj in range(1, 9):
            pr, outer, extras = lau.state(kk * jj / 8, cur)
            cur = outer
        for x in N.SEEN.values():
            x.clear()
        self.lau, self.pr, self.kk = lau, pr, kk
        self.outer, self.extras = [x for x, _ in outer], [e for e, _ in extras]
        self.pts = dict(zip(("rp", "rm", "pp", "pm"), self.outer))
        self.W = N.L.Walker(pr, self.outer + self.extras, self.st)
        return self

    def __exit__(self, *a):
        self.N.L.step, self.N.L.r_series, self.N.L.Walker = self.N._STEP, self.N._RSER, self.N._WALKER
        return False

    def readback(self):
        N, mp = self.N, self.mp
        rb = dict(K=sorted(N.SEEN["K"]), dps=sorted(N.SEEN["dps"]), step=sorted({mp.nstr(s, 6) for s in N.SEEN["step"]}),
                  NW=int(self.pr.NW), NW_expected=int(N.need_nw(mp.mpf(self.R0), self.kk, self.D)), D=self.lau.D)
        return rb, dict(K=[self.K], dps=[self.dps], step=[mp.nstr(mp.mpf(self.st), 6)], D=self.D)

    def mats(self, lasso):
        I2 = self.N.KC.I2
        return self.W.walk(self.lau.M0, I2()), self.W.walk(lasso, I2())

    def values(self, M0, M1):
        import mpmath as mp
        S = self.N.S
        return dict(F=S.tr(S.comm(M1, M0)) - 2, T0=S.tr(M0), T1=S.tr(M1))


def det(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def evaluate(N, k, mk_lasso, R0=None, K=None, qscale=None, settings=("T2", "T3")):
    """-> (dict setting -> values, dict setting -> (M0, M1), run info). mk_lasso(run) gives the lasso."""
    vals, mats, info = {}, {}, {}
    for s in settings:
        with Run(N, s, k, R0, K, qscale) as r:
            t0 = time.time()
            lasso = mk_lasso(r)
            M0, M1 = r.mats(lasso)
            vals[s], mats[s] = r.values(M0, M1), (M0, M1)
            rb, rq = r.readback()
            if K is None and qscale is None and not N.readback_ok(rb, rq):
                print(f"  READBACK REFUSED: {rb} against {rq}", flush=True)
                sys.exit(5)
            info[s] = dict(sec=round(time.time() - t0, 1), outer=r.outer, extras=r.extras, lasso=lasso)
    return vals, mats, info


def change(N, a, b, names):
    return max(abs(N.qf(getattr_(N, a[x], i)) - N.qf(getattr_(N, b[x], i))) for x in names for i in (0, 1))


def getattr_(N, v, i):
    import mpmath as mp
    return mp.re(v) if i == 0 else mp.im(v)


def run():
    for s in ("NKG_LOW", "NKG_SABOTAGE"):
        assert s not in os.environ, f"REFUSE: battery switch {s} is set"
    import mpmath as mp
    import nk_gate as N
    S, KC, G = N.S, N.KC, N.G
    rep = os.environ["REPORT"]
    assert not os.path.exists(rep), f"REFUSE: {rep} exists"
    k = Q(os.environ["K"])
    rec = [r for r in map(json.loads, open(os.environ["NODES"])) if r["key"].endswith(os.environ["NODEKEY"])]
    assert len(rec) == 1, "node record"
    rec = rec[0]
    lo, hi = N.ball_q(rec["k"][0])
    assert lo <= k <= hi and N.ball_q(rec["k"][1])[0] == 0, "the node's k is not the k asked for"
    hw = min(min(N.halfwidths(rec[x])) for x in NAMES)
    lim = hw / 100
    flo = json.load(open(G.FLOATS))[G.KCS]
    assert flo["spin"] == os.environ["NVE_SPIN"] and Q(str(flo["R0"])) == Q(G.R0S) and flo["geometry_ok"], "floats entry"
    pub = [mp.mpc(mp.mpf(p[0]), mp.mpf(p[1])) for p in flo["lasso"]]
    print(f"== common-mode == spin {S.SPIN}, R0 {G.R0S}, k {k}, published loops k_c {G.KCS}; node {rec['key']}; smallest "
          f"half-width {float(hw):.3e}", flush=True)
    report = dict(spin=str(S.SPIN), k=str(k), node=rec["key"], code=rec.get("code"), min_halfwidth=float(hw), arms={}, plants={})
    inside = lambda v: {x: N.inside_exact(v[x], rec[x]) for x in NAMES}   # noqa: E731

    def judge(nm, mk, R0=None):
        v, m, info = evaluate(N, k, mk, R0)
        ch = change(N, v["T3"], v["T2"], NAMES)
        res = ch * 100 <= hw
        ins = inside(v["T3"])
        st = "UNRESOLVED" if not res else "PASS" if all(ins.values()) else "FAIL"
        print(f"  arm {nm}: {st}; |T3 - T2| {float(ch):.3e} against half-width {float(hw):.3e}; inside {ins}; "
              f"T2 {info['T2']['sec']} s, T3 {info['T3']['sec']} s", flush=True)
        report["arms"][nm] = dict(status=st, change=float(ch), inside=ins, sec=[info["T2"]["sec"], info["T3"]["sec"]],
                                  T3={x: [mp.nstr(mp.re(v["T3"][x]), 45), mp.nstr(mp.im(v["T3"][x]), 45)] for x in NAMES})
        return st, v, m, info

    # ---- J, then the geometry at the actual k
    sj, vj, mj, ij = judge("J", lambda r: pub)
    out, ext = ij["T3"]["outer"], ij["T3"]["extras"]
    R0v = mp.mpf(G.R0S)
    circ = all(abs(x) < R0v for x in ext) and all(abs(x) > R0v for x in out)

    def mk_def(r):
        return cap_lasso(mp, KC.seg_dist, r.pts["rp"], r.pts["pp"], [r.pts["rm"], r.pts["pm"]] + r.extras, r.lau.R0, "0.6", 40)

    def mk_base(r):
        return cap_lasso(mp, KC.seg_dist, r.pts["rp"], r.pts["pp"], [r.pts["rm"], r.pts["pm"]] + r.extras, r.lau.R0)
    sd, vd, md, idd = judge("D", mk_def)
    R1 = R0v + mp.mpf("0.02")
    between = [x for x in out + ext if R0v <= abs(x) <= R1]
    if between:
        print(f"  arm B: UNRESOLVED; singular points between the circles: {between}", flush=True)
        sb, ib = "UNRESOLVED", None
        report["arms"]["B"] = dict(status="UNRESOLVED", reason=str(between))
    else:
        sb, vb, mb, ib = judge("B", mk_base, R0=mp.nstr(R1, 12))
    W = {}
    for nm, inf in (("J", ij), ("D", idd), ("B", ib)):
        if inf is not None:
            W[nm] = winds(inf["T3"]["lasso"], inf["T3"]["outer"]) + winds(inf["T3"]["lasso"], inf["T3"]["extras"])
    want = [1, 0, 1, 0]
    okW = circ and all(is_expected(w, want + [0] * len(ext)) for w in W.values()) and len(W) == 3
    print(f"  arm W: {'PASS' if okW else 'FAIL'}; circle holds the extras and no outer point: {circ}; lasso windings {W}", flush=True)
    report["arms"]["W"] = dict(status="PASS" if okW else "FAIL" if len(W) == 3 else "UNRESOLVED", circle=circ, windings=W, extras=len(ext))
    # ---- I (all the T3 matrices of J and D; B's too)
    dets = {}
    for nm, m in (("J", mj), ("D", md)) + ((("B", mb),) if ib else ()):
        for w, Mx in zip(("M0", "M1"), m["T3"]):
            dets[f"{nm}:{w}"] = float(abs(det(Mx) - 1))
    sI = "PASS" if all(mp.mpf(v) <= mp.mpf(lim.numerator) / lim.denominator for v in dets.values()) else "FAIL"
    print(f"  arm I: {sI}; |det - 1| {dets}; limit {float(lim):.3e}", flush=True)
    report["arms"]["I"] = dict(status=sI, dets=dets, limit=float(lim))
    # ---- L: local loops about r+ and p+
    limf = mp.mpf(lim.numerator) / lim.denominator
    Ltot, Lrep = [], {}

    def loc(which, qscale=None, settings=("T2", "T3")):
        o = {}
        for s in settings:
            with Run(N, s, k, None, None, qscale) as r:
                c = r.pts[which]
                others = [x for x in r.outer + r.extras if abs(x - c) > mp.mpf("1e-20")]
                lp = local_loop(mp, c, others, r.lau.R0)
                M = r.W.walk(lp, KC.I2())
                rb, rq = r.readback()
                if qscale is None and not N.readback_ok(rb, rq):
                    print(f"  READBACK REFUSED: {rb}", flush=True)
                    sys.exit(5)
                w = winds(lp, r.outer + r.extras)
                o[s] = dict(M=M, w=w, ok_w=is_expected(w, [1 if x == which else 0 for x in ("rp", "rm", "pp", "pm")] + [0] * len(r.extras)))
        return o

    def resid(M):
        t = M[0][0] + M[1][1]
        M2 = [[M[i][0] * M[0][j] + M[i][1] * M[1][j] for j in range(2)] for i in range(2)]
        return abs(t), max(abs(M2[i][j] + (1 if i == j else 0)) for i in range(2) for j in range(2)), t
    for which in ("rp", "pp"):
        o = loc(which)
        (a3, b3, t3), (a2, b2, t2) = resid(o["T3"]["M"]), resid(o["T2"]["M"])
        ch = abs(t3 - t2)
        st = "UNRESOLVED" if ch * 100 > limf * 100 else ("PASS" if a3 <= limf and b3 <= limf and o["T3"]["ok_w"] else "FAIL")
        Ltot.append(st)
        Lrep[which] = dict(status=st, trace=float(a3), M2_plus_I=float(b3), change=float(ch), winding=o["T3"]["w"])
        print(f"  arm L {which}: {st}; |trace| {float(a3):.2e}, |M^2 + I| {float(b3):.2e}, limit {float(limf):.2e}; winding {o['T3']['w']}", flush=True)
    sL = "FAIL" if "FAIL" in Ltot else "UNRESOLVED" if "UNRESOLVED" in Ltot else "PASS"
    report["arms"]["L"] = dict(status=sL, loops=Lrep)
    # ---- controls (T3 only)
    print("  controls:", flush=True)

    def mk_wrong(r):
        return cap_lasso(mp, KC.seg_dist, r.pts["rp"], r.pts["pm"], [r.pts["rm"], r.pts["pp"]] + r.extras, r.lau.R0)
    vw, mw, iw = evaluate(N, k, mk_wrong, settings=("T3",))
    ww = winds(iw["T3"]["lasso"], iw["T3"]["outer"])
    c1 = check("wrong lasso (r+, p-) is outside the ball", not all(inside(vw["T3"]).values()), f"winding {ww}; inside {inside(vw['T3'])}")
    c1b = check("that lasso is the planted one (winding 1, 0, 0, 1), and fails arm W", is_expected(ww, [1, 0, 0, 1]) and not is_expected(ww, want))
    kp = k + Q(1, 10 ** 6)
    vk, _, _ = evaluate(N, kp, lambda r: pub, settings=("T3",))
    ink = inside(vk["T3"])
    fired = {x: not ink[x] for x in NAMES}
    nopower = [x for x in NAMES if not fired[x]]
    print(f"   k plant (k + 1e-6): leaves the ball for {fired}; no power for {nopower or 'none'}", flush=True)
    c2 = any(fired.values())
    _, mK, _ = evaluate(N, k, lambda r: pub, K=12, settings=("T3",))
    dk = max(float(abs(det(m) - 1)) for m in mK["T3"])
    c3 = check("Taylor order 12 at T3 exceeds arm I's limit", dk > float(lim), f"|det - 1| {dk:.2e}")
    oq = loc("rp", qscale="1e-6", settings=("T3",))
    aq = resid(oq["T3"]["M"])[0]
    c4 = check("q scaled by (1 + 1e-6) exceeds arm L's limit", aq > limf, f"|trace| {float(aq):.2e}")
    c5 = check("the published (right) lasso is not flagged (twin of the wrong lasso)", sj == "PASS" or sj == "UNRESOLVED", sj)
    report["plants"] = dict(wrong_lasso=c1, wrong_lasso_winding=c1b, k_plant_fired=fired, k_plant_no_power=nopower,
                            k_plant_any=c2, integration=c3, wrong_q=c4, twin=c5)
    st = {a: report["arms"][a]["status"] for a in report["arms"]}
    report["status"] = st
    json.dump(report, open(rep, "w"), indent=1, default=str)
    print(f"  ARMS {st}", flush=True)
    if any(v == "FAIL" for v in st.values()):
        return 2
    if not all((c1, c1b, c3, c4, c5)):
        return 4
    if not c2 or nopower:
        print(f"  J NO POWER for {nopower}" if nopower else "  J NO POWER", flush=True)
    if any(v == "UNRESOLVED" for v in st.values()) or nopower:
        return 3
    return 0


def selftest():
    import mpmath as mp
    mp.mp.dps = 30

    def sd(c, a, b):
        t = max(mp.mpf(0), min(mp.mpf(1), mp.re((c - a) * mp.conj(b - a)) / abs(b - a) ** 2))
        return abs(a + t * (b - a) - c)
    rp, rm, pp, pm = mp.mpc(3), mp.mpc(-3), mp.mpc(2, 1), mp.mpc(2, -1)
    ex = [mp.mpc("0.3", "0.2")]
    ok = []
    for mult, n in ((1, 24), ("0.6", 40)):
        L = cap_lasso(mp, sd, rp, pp, [rm, pm] + ex, mp.mpf("1.25"), mult, n)
        ok.append((f"capsule (mult {mult}) winds (1,0,1,0) and 0 about the extra", is_expected(winds(L, [rp, rm, pp, pm] + ex), [1, 0, 1, 0, 0])))
    L = cap_lasso(mp, sd, rp, pm, [rm, pp] + ex, mp.mpf("1.25"))
    ok.append(("planted capsule (r+, p-) winds (1,0,0,1)", is_expected(winds(L, [rp, rm, pp, pm]), [1, 0, 0, 1])))
    ok.append(("and is not (1,0,1,0)", not is_expected(winds(L, [rp, rm, pp, pm]), [1, 0, 1, 0])))
    for nm, c, want in (("r+", rp, [1, 0, 0, 0]), ("p+", pp, [0, 0, 1, 0])):
        L = local_loop(mp, c, [x for x in (rp, rm, pp, pm) if x != c] + ex, mp.mpf("1.25"))
        ok.append((f"local loop about {nm} alone", is_expected(winds(L, [rp, rm, pp, pm]), want)))
    # exact monodromy of v'' = -(3/16) v / z^2 around 0: exponents 1/4, 3/4 -> trace 0, M^2 = -I (a check of the claim)
    e1, e2 = mp.expj(mp.pi / 2), mp.expj(3 * mp.pi / 2)
    ok.append(("exponents 1/4, 3/4 give trace 0", abs(e1 + e2) < mp.mpf(10) ** -25))
    eps = mp.mpf("1e-6")
    r = lambda q: mp.mpf(1) / 2 - mp.sqrt(mp.mpf(1) / 4 - mp.mpf(3) / 16 * q)   # noqa: E731
    d = abs(mp.expj(2 * mp.pi * r(1 + eps)) + mp.expj(2 * mp.pi * (1 - r(1 + eps))))
    ok.append(("q (1 + 1e-6) shifts the trace by about 4.7e-6", abs(d - mp.mpf("4.7124e-6")) < mp.mpf("1e-9")))
    for nm, g in ok:
        print(f"  {'PASS' if g else 'FAIL'}: {nm}")
    return 0 if all(g for _, g in ok) else 1


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["selftest"] else run())
