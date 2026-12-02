#!/usr/bin/env python3
"""Held-out check on P-b (H8; NEARKERR_H8_REGISTRATION.md): the second program at the 11 points of a segment that the
gate does not read (three held-out t, 8 ellipse points), against the ball program's recorded balls (arm A) and against
the proved M (arm B, ellipse points). Data only: reads committed records, writes one jsonl per evaluation and one
report json. It certifies nothing. The engine steps and read-back checks are nk_gate's.
  selftest                                   pure comparator tests, no engine, no records (instant)
  run <tag>                                  NVE_SPIN R1_R0 R1_KC R1_HALF R1_CODE NODES FLOATS VJSON HELDLOG OUTJ REPORT
Exit 0: every reading PASS and every control as stated. 2: FAIL of A or B (H8). 3: UNRESOLVED points or NO POWER.
4: a control that should fire did not (arm A's plants) or twin that should pass did not: no reading. 5: read-back."""
import json
import os
import re
import sys
import time
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
NAMES = ("F", "T0", "T1")


def setup():
    """Import nk_gate (its environment must be set); used by run() only. nk_gate reads its battery switches at import."""
    for k in ("NKG_LOW", "NKG_SABOTAGE"):
        assert k not in os.environ, f"REFUSE: battery switch {k} is set"
    import nk_gate as N
    return N


# ---- exact comparators (Fractions; shared by run and selftest)
def parse(N, s):
    return N.ball_q(s)


def val_q(N, v):
    """mpf pair -> exact (re, im) Fractions; raises on non-finite."""
    import mpmath as mp
    return N.qf(mp.re(v)), N.qf(mp.im(v))


def contained(N, v, enc):
    (rl, rh), (il, ih) = N.ball_q(enc[0]), N.ball_q(enc[1])
    r, i = val_q(N, v)
    return rl <= r <= rh and il <= i <= ih


def centre_shift(N, enc, frac):
    """The value centre + frac * half-width (real part), centre (imaginary part), as exact Fractions."""
    (rl, rh), (il, ih) = N.ball_q(enc[0]), N.ball_q(enc[1])
    c, h = (rl + rh) / 2, (rh - rl) / 2
    return c + frac * h, (il + ih) / 2


def contained_q(N, re_, im_, enc):
    (rl, rh), (il, ih) = N.ball_q(enc[0]), N.ball_q(enc[1])
    return rl <= re_ <= rh and il <= im_ <= ih


def halfmin(N, rec):
    return min(min(N.halfwidths(rec[x])) for x in NAMES)


def abs2(re_, im_):
    return re_ * re_ + im_ * im_


def below(v_re, v_im, M, k=None):
    """|v| <= M exactly; with k (re, im Fractions): |v / k^2| <= M."""
    lhs = abs2(v_re, v_im)
    if k is not None:
        k2 = abs2(*k) ** 2                 # |k|^4
        return lhs <= M * M * k2
    return lhs <= M * M


def slack(v_re, v_im, M, k=None):
    """M / |v| (or M |k|^2 / |v|) as a float, printed only."""
    n = abs2(v_re, v_im)
    if k is not None:
        n = n / (abs2(*k) ** 2)
    return float(M) / (float(n) ** 0.5) if n else float("inf")


def arm_a(N, pts, T3):
    """-> dict key -> True/False per name, over resolved and unresolved alike."""
    return {p: {x: contained(N, T3[p][x], pts[p]["rec"][x]) for x in NAMES} for p in pts}


def arm_b(pts, T3q, M, shrink=None):
    """-> dict name -> worst-case pass at ellipse points. shrink: {name: factor}."""
    out = {}
    for x, m in zip(NAMES, M):
        mm = m / Q(str(shrink[x])) if shrink and x in shrink else m
        out[x] = all(below(*T3q[p][x], mm, k=pts[p]["k"] if x == "F" else None) for p in pts if pts[p]["kind"] == "ellipse")
    return out


# ---- engine at a given k (nk_gate.engine with k given; same steps, same read-back)
def engine_at(N, name, k):
    import mpmath as mp
    K, st, D, dps = N.SET[name]
    mp.mp.dps = dps
    for x in N.SEEN.values():
        x.clear()
    N.L.step = lambda pr, z0, h, Y, K_=None: N._STEP(pr, z0, h, Y, K=K)
    N.L.r_series, N.L.Walker = N.r_series_rec, N.WalkerRec
    try:
        lasso = [mp.mpc(mp.mpf(p[0]), mp.mpf(p[1])) for p in json.load(open(N.G.FLOATS))[N.G.KCS]["lasso"]]
        lau = N.LauD(mp.mpf(N.G.R0S))
        lau.D = D
        kk = mp.mpc(mp.mpf(k[0].numerator) / k[0].denominator, mp.mpf(k[1].numerator) / k[1].denominator)
        cur = N.S.kerr_points()
        for jj in range(1, 9):
            pr, outer, extras = lau.state(kk * jj / 8, cur)
            cur = outer
        for x in N.SEEN.values():
            x.clear()
        val = lau.evaluate(pr, outer, extras, lasso, step=st)
        rb = dict(K=sorted(N.SEEN["K"]), dps=sorted(N.SEEN["dps"]), step=sorted({mp.nstr(s, 6) for s in N.SEEN["step"]}),
                  NW=int(pr.NW), NW_expected=int(N.need_nw(mp.mpf(N.G.R0S), kk, D)), D=lau.D)
    finally:
        N.L.step, N.L.r_series, N.L.Walker = N._STEP, N._RSER, N._WALKER
    return val, rb, dict(K=[K], dps=[dps], step=[mp.nstr(mp.mpf(st), 6)], D=D)


def load_points(N, nodes):
    """The 3 held-out and 8 ellipse records of the (single) segment, with k as an exact Fraction pair (ball centres)."""
    pts, seen = {}, set()
    for ln in open(nodes):
        if not ln.strip():
            continue
        r = json.loads(ln)
        tail = r["key"].split("|")[-1]
        kind = "held" if tail.startswith("held t=") else "ellipse" if tail.startswith("ellipse") else None
        if kind is None:
            continue
        assert tail not in seen, f"duplicate record {tail}"
        seen.add(tail)
        k = []
        for s in r["k"][:2]:
            lo, hi = N.ball_q(s)
            k.append((lo + hi) / 2)
        if kind == "held":
            assert k[1] == 0, f"held-out point off the real axis: {tail}"
        pts[tail] = dict(kind=kind, rec=r, k=tuple(k))
    held = sorted(p for p in pts if pts[p]["kind"] == "held")
    ell = sorted(p for p in pts if pts[p]["kind"] == "ellipse")
    assert len(held) == 3 and {p.split("=")[1] for p in held} == {"-5/8", "1/8", "3/4"}, held
    assert len(ell) == 8, ell
    return pts


def to_q(N, vals):
    return {x: val_q(N, vals[x]) for x in NAMES}


def controls(N, pts, T3, T3q, M):
    """-> (plants dict name -> bool as stated). All on this run's own values; no extra engine evaluation."""
    h18 = next(p for p in pts if p.endswith("t=1/8"))
    h34 = next(p for p in pts if p.endswith("t=3/4"))
    out = {}
    for x in ("F", "T1"):
        enc = pts[h18]["rec"][x]
        out[f"value plant {x} +1.5 hw flagged"] = not contained_q(N, *centre_shift(N, enc, Q(3, 2)), enc)
        out[f"value plant {x} +0.5 hw not flagged"] = contained_q(N, *centre_shift(N, enc, Q(1, 2)), enc)
    out["point plant t=1/8 against t=3/4 flagged"] = not all(contained(N, T3[h18][x], pts[h34]["rec"][x]) for x in NAMES)
    out["point plant own record not flagged"] = all(contained(N, T3[h18][x], pts[h18]["rec"][x]) for x in NAMES)
    unshr = arm_b(pts, T3q, M)
    out["M unshrunk not flagged (T0, T1)"] = unshr["T0"] and unshr["T1"]
    plants = {"T0/100": ("T0", 100), "T1/100": ("T1", 100), "T0/1.5": ("T0", 1.5)}
    fires = {}
    for nm, (x, f) in plants.items():
        fires[nm] = not arm_b(pts, T3q, M, {x: f})[x]
    return out, fires


def run(tag):
    import mpmath as mp
    N = setup()
    nodes, outj, rep = os.environ["NODES"], os.environ["OUTJ"], os.environ["REPORT"]
    for p in (outj, rep):
        assert not os.path.exists(p), f"REFUSE: {p} exists; a check never reuses or deletes a record"
    V = json.load(open(os.environ["VJSON"]))
    assert V["n_held"] == 3 and V["n_ellipse"] == 8, "full-controls records needed"
    pts = load_points(N, nodes)
    code = os.environ["R1_CODE"]
    assert all(pts[p]["rec"]["code"] == code for p in pts), "node records from other code"
    assert V["code"] == code, "verdict file from other code"
    M = tuple(Q(str(m)) for m in V["M"])
    print(f"== held-out check {tag} == {V['seg']}; outcome {V['outcome']}; {len(pts)} points; M {V['M']}", flush=True)
    T3, T2, T3q, res = {}, {}, {}, {}
    for p in sorted(pts, key=lambda s: (pts[s]["kind"] != "held", s)):
        t0 = time.time()
        v2, rb2, rq2 = engine_at(N, "T2", pts[p]["k"])
        v3, rb3, rq3 = engine_at(N, "T3", pts[p]["k"])
        if not (N.readback_ok(rb2, rq2) and N.readback_ok(rb3, rq3)):
            print(f"  READBACK REFUSED at {p}: {rb2} {rb3}", flush=True)
            return 5
        try:
            q2, q3 = to_q(N, v2), to_q(N, v3)
        except N.NonFinite as e:
            q3, why = None, str(e)
        if q3 is None:
            res[p] = dict(cls="UNRESOLVED", reason=f"non-finite: {why}")
            continue
        change = max(abs(a - b) for x in NAMES for a, b in zip(q3[x], q2[x]))
        hw = halfmin(N, pts[p]["rec"])
        T3[p], T2[p], T3q[p] = v3, v2, q3
        inside = {x: contained(N, v3[x], pts[p]["rec"][x]) for x in NAMES}
        resolved = change * 100 <= hw
        cls = "UNRESOLVED" if not resolved else "INSIDE" if all(inside.values()) else "OUTSIDE"
        res[p] = dict(cls=cls, inside=inside, change=float(change), min_halfwidth=float(hw), sec=round(time.time() - t0, 1),
                      halfwidths={x: float(min(N.halfwidths(pts[p]["rec"][x]))) for x in NAMES})
        with open(outj, "a") as fh:
            fh.write(json.dumps(dict(key=p, code=code, **{k: v for k, v in res[p].items()},
                                     T3={x: [mp.nstr(mp.re(v3[x]), 60), mp.nstr(mp.im(v3[x]), 60)] for x in NAMES})) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        print(f"  {p}: {cls}; |T3 - T2| {float(change):.3e}; min half-width {float(hw):.3e}; inside {inside}; "
              f"{res[p]['sec']} s", flush=True)
    complete = len(T3) == len(pts)
    if not complete:
        print(f"  {len(pts) - len(T3)} points non-finite: arms cannot be read", flush=True)
        json.dump(dict(tag=tag, points=res, verdict="UNRESOLVED"), open(rep, "w"), indent=1)
        return 3
    ctl, fires = controls(N, pts, T3, T3q, M)
    bvals = arm_b(pts, T3q, M)
    slacks = {}
    for x, m in zip(NAMES, M):
        e = [slack(*T3q[p][x], m, k=pts[p]["k"] if x == "F" else None) for p in pts if pts[p]["kind"] == "ellipse"]
        slacks[x] = min(e)
    cls = [res[p]["cls"] for p in pts]
    a = "FAIL" if "OUTSIDE" in cls else "UNRESOLVED" if "UNRESOLVED" in cls else "PASS"
    ctl_ok = all(ctl.values())
    nopower = [nm for nm, f in fires.items() if not f]
    b = "FAIL" if not all(bvals.values()) else ("NO POWER" if nopower else "PASS")
    # one line, no reading: the factor by which the proved F/k^2 bound could shrink and the ball program's own held-out
    # comparison (upper end, ball radii included; last three lines of its log) would still pass
    ds = re.findall(r"held-out t = \S+: \|p - f\| in \[[^,]+, ([0-9.e+-]+)\] \(F", open(os.environ["HELDLOG"]).read())[-3:]
    worst = max(map(float, ds)) if len(ds) == 3 else None
    shr = (f"F: proved bound {V['err'][0]} / largest recorded upper distance {worst:.1e} = {float(V['err'][0]) / worst:.1e}"
           if worst else "no held-out lines found in HELDLOG")
    report = dict(tag=tag, seg=V["seg"], outcome=V["outcome"], code=code, points=res, arm_a=a, arm_b=b, arm_b_values=bvals,
                  M=V["M"], slack_M_over_max_T3=slacks, controls=ctl, m_plants_fired=fires, no_power=nopower, err=V["err"],
                  shrink_note=shr)
    json.dump(report, open(rep, "w"), indent=1, default=str)
    print(f"  arm A {a}; arm B {b} {bvals}; slack of M over the sampled max {({x: f'{s:.2e}' for x, s in slacks.items()})}", flush=True)
    print(f"  controls {ctl}; M plants fired {fires}", flush=True)
    print(f"  (no reading) {shr}", flush=True)
    if a == "FAIL" or b == "FAIL":
        return 2
    if not ctl_ok:
        return 4
    if a == "UNRESOLVED" or b == "NO POWER":
        return 3
    return 0


def selftest():
    """Pure comparator tests on hand-made balls (no engine, no nk_gate environment)."""
    class NN:
        @staticmethod
        def ball_q(s):
            m, r = re.match(r"\[(.*) \+/- (.*)\]", s).groups()
            return Q(m) - Q(r), Q(m) + Q(r)

        @staticmethod
        def halfwidths(e):
            (a, b), (c, d) = NN.ball_q(e[0]), NN.ball_q(e[1])
            return (b - a) / 2, (d - c) / 2

        @staticmethod
        def qf(x):
            return Q(x)
    enc = ["[1.0 +/- 0.01]", "[0 +/- 0.01]"]
    ok = []
    ok.append(("shift 1.5 outside", not contained_q(NN, *centre_shift(NN, enc, Q(3, 2)), enc)))
    ok.append(("shift 0.5 inside", contained_q(NN, *centre_shift(NN, enc, Q(1, 2)), enc)))
    ok.append(("edge is inside (closed)", contained_q(NN, Q("1.01"), Q(0), enc)))
    ok.append(("just outside", not contained_q(NN, Q("1.010001"), Q(0), enc)))
    ok.append(("|v| <= M", below(Q(3), Q(4), Q(5))))
    ok.append(("|v| > M", not below(Q(3), Q(4), Q("4.999"))))
    ok.append(("|v/k^2| <= M", below(Q(3), Q(4), Q(20), k=(Q(1, 2), Q(0)))))
    ok.append(("|v/k^2| > M", not below(Q(3), Q(4), Q("19.99"), k=(Q(1, 2), Q(0)))))
    for nm, r in ok:
        print(f"  {'PASS' if r else 'FAIL'}: {nm}")
    bad = [nm for nm, r in ok if not r]
    # mutation check on this selftest: a comparator that always passes must be caught
    g = globals()
    old = g["contained_q"]
    g["contained_q"] = lambda *a, **k: True
    caught = not (not contained_q(NN, *centre_shift(NN, enc, Q(3, 2)), enc))
    g["contained_q"] = old
    print(f"  {'PASS' if caught else 'FAIL'}: an always-inside comparator is visible to the first test")
    return 1 if bad or not caught else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        sys.exit(selftest())
    assert len(sys.argv) == 3 and sys.argv[1] == "run", __doc__
    sys.exit(run(sys.argv[2]))
