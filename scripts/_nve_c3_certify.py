#!/usr/bin/env python3
"""The k^3 certificate near Kerr (plan data/nve/fable_c3/CERT_PLAN.md, revision 1 + Amendment A1, commits b7836d3,
0d70c57). For one spin (NVE_SPIN), E = 4/5, it certifies in Arb ball arithmetic (python-flint) a radius r such that
for every complex k with 0 < |k| <= r:  (Z1) F = tr[M1, M0] - 2 != 0,  (Z2) tr M0 != 0 and tr M1 != 0,
(Z3) tr M1 not in [-2, 2]; M0 the circle |z| = R0, M1 the registered capsule lasso (k = 0, fixed).

Mathematics (CERT_PLAN §2): F = c2 k^2 + c3 k^3 + O(k^4) with c3 Fable's formula (part 1 §1.3, graded blind:
data/nve/fable_c3/GRADING.md), and Fable's order-4 remainder bound E_C + E_L (part 2 §3), with the cold read's
requirements [CR1]-[CR5] and A1's exact k-jets to order 8 with a Cauchy tail beyond.
Provenance of the mathematics: Fable 5.2 (personal session 2026-12-02, answering fable_briefs/2026-12-02_ansatz.md);
the implementation, the checks and every enclosure here are this project's.

Structure:
  jets      exact k-Taylor coefficients (orders 0..KJ) of q, as z-series at a centre, by truncated-series arithmetic
            from c0 = c_K + sum k^m c_m, c_m'' = c_K'' binom(1/2, m) (-phi)^m (values at the centre from the Laurent
            series at infinity with its Cauchy tail, as _nve_route1_segment_v2.c0_at);
  centres   every box is a disc |z - zc| <= r about an exact point zc; a quantity is enclosed on it by Horner on the
            ball + a Cauchy z-tail from a crude sup on the disc of radius ROUTF * r (ROUTF = 4);
  frame     sqrt(ND) and U = int_0^z dz/sqrt(ND) continued centre to centre (branch decided by containment);
  walk      the variational equations (orders 0..2) by v2's Taylor step with the jets, in Arb, for X, Y, Xi, m;
  bound     E_C + E_L assembled in balls; (Z1)-(Z3) checked at t, which covers 0 < |k| <= t (§2.5).
Loops: the jets walk runs on v2's 96-gon (vertices on |z| = R0) and the box sums on the true circle |z| = R0; the two
are homotopic with the base point fixed, and the strip between them (at most R0 (1 - cos(pi/96)), about 7e-4 wide) is
covered by the circle's outer boxes, on which N, D != 0 and q is holomorphic for |k| <= R_k are certified, so the jets
(X, Y) are the Taylor coefficients of the same monodromy the bound integrates (independent code read, item d).
Environment: NVE_SPIN, C3_R0, C3_U0, C3_PLANT (controls), C3_REVERT (revert tests only; refused in a main run),
C3_RUNDIR (where a run reads its run-specific inputs and the K2 zero), C3_MODE (jetcheck | run | selftest_npb | selftest_ivconv | selftest_a3 | modhash).
"""
import hashlib
import json
import math
import os
import resource
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SPIN = os.environ["NVE_SPIN"]
R0S = os.environ["C3_R0"]
PLANT = os.environ.get("C3_PLANT", "")
REVERT = os.environ.get("C3_REVERT", "")                    # revert tests only: disable ONE named check
# A3 item 5: the environment is pinned. EPS_* and C2_* steer the imported certifiers; none may be inherited.
REGISTERED = {"9/10": ("1.2639", "-0.4"), "3/10": ("1.1492", "0.7"), "227/250": ("1.3", "-0.4"), "3/5": ("1.35", "0")}
_STRAY = sorted(k_ for k_ in os.environ if k_.startswith(("EPS_", "C2_")))
if REVERT != "envpin":
    if _STRAY:
        raise SystemExit(f"REFUSE: environment variables set: {_STRAY}")
    if SPIN not in REGISTERED or (R0S, os.environ.get("C3_U0", "0")) != REGISTERED[SPIN]:
        raise SystemExit(f"REFUSE: (C3_R0, C3_U0) is not the registered pair of spin {SPIN}")
    os.environ["EPS_R0"] = R0S
if PLANT in ("epsbranch", "epsbranch0"):                    # the existing certifier's own branch plants (plan K5)
    os.environ["EPS_PLANT"] = PLANT[3:]
os.environ["R1_R0"] = R0S                                   # read by the v2 module at import (only R0S, LIMZ use it)
import _nve_route1_segment_v2 as V2                         # noqa: E402  (Arb point evaluator; imported, unedited)
from flint import acb, acb_series, arb, ctx                 # noqa: E402
from mpmath import iv as _IV                                # noqa: E402

P = V2.P
ctx.prec = 256
A = V2.A
E2 = V2.E2
KAP = A * 3 / 5
W = -2 * KAP
U0 = arb(Fraction(os.environ.get("C3_U0", "0")).numerator) / Fraction(os.environ.get("C3_U0", "0")).denominator
KJ = 8                                                      # k-jet order (A1)
NZ = int(os.environ.get("C3_NZ", "32"))                     # z-series order at a centre
UNIT = V2.UNIT
ROOT = os.path.dirname(HERE)
OUTD = os.path.join(ROOT, "data", "nve", "fable_c3")
TAG = SPIN.replace("/", "_")
RUNDIR = os.environ.get("C3_RUNDIR") or OUTD
N2, N1 = E2 - 1, 2 - 4 * E2
N0 = E2 * (4 + A * A) - A * A


def log(*a):
    print(*a, flush=True)


class CertFail(Exception):
    """A certification step could not be completed: the run reports NO r (or ALARM for a control)."""


# ------------------------------------------------------------------------------- outward helpers (Amendment A3)
def up_float(x):
    """A double >= every point of the real ball x (A3 item 2). Raises on a non-finite ball."""
    x = arb(x)
    if not x.is_finite():
        raise CertFail("non-finite value where an upper bound is needed")
    if REVERT == "upfloat":
        return float(x.upper())
    return math.nextafter(float(x.upper()), math.inf)


def target_float(fr):
    """The double nearest fr if it is >= fr, else the next double above."""
    f = float(fr)
    return f if Fraction(f) >= fr else math.nextafter(f, math.inf)


def fin_max(xs):
    """The largest of the upper ends of real balls; raises on a non-finite one (A3 item 3: no NaN swallowing)."""
    xs = list(xs)
    if REVERT == "finite":
        return max(xs)
    if not xs or not all(arb(x).is_finite() for x in xs):
        raise CertFail("non-finite value in a maximum")
    return V2.amax([arb(x).upper() for x in xs])


def fin_min(xs):
    """The smallest of the lower ends of real balls; raises on a non-finite one."""
    return -fin_max([-arb(x) for x in xs]) if REVERT != "finite" else min(xs)


def closes(x):
    """A ratio ball that must be +1 and cannot be -1 (A3 item 7)."""
    if REVERT == "closure_sign":
        return bool((x - 1).contains(0))
    return bool((x - 1).contains(0)) and not bool((x + 1).contains(0))


def one_sign(a, b):
    """Exactly one of the two sign choices overlaps (A3 item 7)."""
    return (a or b) if REVERT == "closure_sign" else (a != b)


def winding_ok(wind):
    """The interval winding numbers about (r+, r-, p+, p-) lie within 1/2 of (1, 0, 1, 0) (A3 item 6)."""
    if REVERT == "winding":
        return True
    half = _IV.mpf(1) / 2
    return all(bool((_IV.mpf(w) - half).b < tgt) and bool((_IV.mpf(w) + half).a > tgt)
               for w, tgt in zip(wind, (1, 0, 1, 0)))


def strip_ok(n, rout):
    """The strip between the 96-gon (walk) and the circle lies in the outer boxes of n arcs (A3 item 8)."""
    if REVERT == "strip":
        return True
    r0 = arb(float(Fraction(R0S)))
    return bool(r0 * (1 - (arb.pi() / 96).cos()) + r0 * arb.pi() / n + arb("1e-12") < arb(rout))


def harden_iv():
    """A3 item 1: mpmath.iv's exp, log, atan2 replaced by enclosures from Arb at the interval's corners; cos, sin widened
    by 2^-120 (a margin, not a proof; they feed only checks). Installed before the certifiers are imported."""
    from mpmath.libmp import from_man_exp, round_ceiling, round_floor
    raw = {f_: getattr(_IV, f_) for f_ in ("exp", "log", "atan2", "cos", "sin")}
    if REVERT == "iv_harden":
        return raw

    def pts(x):
        out = []
        for s_, man, ex, _bc in _IV.mpf(x)._mpi_:
            if man == 0 and ex != 0:
                raise ValueError("iv: non-finite endpoint")
            out.append(arb((-int(man) if s_ else int(man), int(ex))))
        return out

    def hull(vals):
        if not all(v.is_finite() for v in vals):
            raise ValueError("iv: non-finite value")
        lo = -V2.amax([-(v.lower()) for v in vals])
        hi = V2.amax([v.upper() for v in vals])
        (ml, el), (mh, eh) = lo.man_exp(), hi.man_exp()
        return _IV.make_mpf((from_man_exp(int(ml), int(el), _IV.prec, round_floor),
                             from_man_exp(int(mh), int(eh), _IV.prec, round_ceiling)))

    def h_exp(x):
        a_, b_ = pts(x)
        return hull([a_.exp(), b_.exp()])

    def h_log(x):
        a_, b_ = pts(x)
        if not a_ > 0:
            raise ValueError("iv.log of an interval that is not positive")
        return hull([a_.log(), b_.log()])

    def h_atan2(y, x):
        (ya, yb), (xa, xb) = pts(y), pts(x)
        if not xa > 0:
            raise ValueError("iv.atan2 outside Re > 0")
        return hull([(t / u).atan() for t in (ya, yb) for u in (xa, xb)])
    pad = _IV.mpf([-_IV.mpf(2) ** -120, _IV.mpf(2) ** -120])
    _IV.exp, _IV.log, _IV.atan2 = h_exp, h_log, h_atan2
    _IV.cos, _IV.sin = (lambda x: raw["cos"](x) + pad), (lambda x: raw["sin"](x) + pad)
    return raw


IV_RAW = harden_iv()


def module_hashes():
    """sha256 of this script and of every imported module of this directory (A3 item 5)."""
    files = {os.path.abspath(__file__)}
    for m_ in list(sys.modules.values()):
        f_ = getattr(m_, "__file__", None)
        if f_ and os.path.dirname(os.path.abspath(f_)) == HERE:
            files.add(os.path.abspath(f_))
    return {os.path.basename(f_): hashlib.sha256(open(f_, "rb").read()).hexdigest() for f_ in sorted(files)}


# ------------------------------------------------------------------------------------------ binomial and plants
def binoms():
    """binom(1/2, m), m = 0..KJ, exact. Plant 'binom': binom(1/2, 2) = -1/8 replaced by -1/6 (A1 item 6)."""
    b = [arb(1)]
    for m in range(1, KJ + 1):
        b.append(b[-1] * (arb(1) / 2 - (m - 1)) / m)
    if PLANT == "binom":
        b[2] = arb(-1) / 6
    return b


BIN = binoms()


def twist_coeff(m):
    """c_m'' = c_K'' * TW[m] * phi^m (TW[m] = binom(1/2, j)(-1)^j for the true twist m = j).
    Plant 'even' (K1): the twist k -> k^2, so only even m carry binom(1/2, m/2)(-1)^(m/2) phi^(m/2)."""
    if PLANT == "even":
        if m % 2:
            return None
        j = m // 2
        return (BIN[j] * (-1) ** j, j)
    return (BIN[m] * (-1) ** m, m)


# ------------------------------------------------------------------------------------------ Laurent data of c_m
_LAU = {}


def laurent_m(m):
    """(d, M, rw) for g_m(omega) = c_K'' * TW * phi^j (omega = 1/z): series coefficients d_n and a Cauchy bound M of g_m
    on |omega| = 0.9/a by 400 arcs, in the form v2.c0_at consumes. g_m is holomorphic on |omega| <= 0.9/a (its only
    singular points are at |omega| = 1/a and sqrt3/a)."""
    if m in _LAU:
        return _LAU[m]
    tw = twist_coeff(m)
    if tw is None:
        _LAU[m] = None
        return None
    coef, j = tw
    NW = NWC
    ctx.cap = NW + 2
    w = acb_series([0, 1])
    a2w2 = w * w * (A * A)
    cK2 = w * w * w * w * (-4 * A) * (3 - a2w2) / ((1 + a2w2) * (1 + a2w2) * (1 + a2w2))
    phi = (21 - 18 * a2w2 + a2w2 * a2w2) / (10 * (3 - a2w2) * (3 - a2w2))
    g = cK2 * coef
    for _ in range(j):
        g = g * phi
    d = g.coeffs()
    d = d + [acb(0)] * (NW + 2 - len(d))
    rw = arb("0.9") / A
    NA = 400
    vals = []
    for i in range(NA):
        th = arb.pi() * (2 * i + 1) / NA + V2.I01 * arb.pi() / NA
        ww = acb(0, th).exp() * rw
        x = ww * ww * (A * A)
        ph = (21 - 18 * x + x * x) / (10 * (3 - x) * (3 - x))
        val = ww * ww * ww * ww * (-4 * A) * (3 - x) / ((1 + x) * (1 + x) * (1 + x)) * coef * ph ** j
        if not val.is_finite():
            raise RuntimeError("Laurent bound: non-finite")
        vals.append(val.abs_upper())
    _LAU[m] = (d, V2.amax(vals), rw)
    return _LAU[m]


NWC = int(os.environ.get("C3_NW", "420"))                  # Laurent order for the c_m (v2 uses 190)


def c_at(z, lau):
    """(c_m, c_m') on the ball z from lau = laurent_m(m): v2.c0_at's construction (same tail bound), at order NWC."""
    d, M, rw = lau
    w = 1 / z
    c0 = P.horner([d[n] / ((n - 1) * (n - 2)) for n in range(4, NWC + 1)], w) * w * w
    c0p = -P.horner([d[n] / (n - 1) for n in range(4, NWC + 1)], w) * w * w * w
    wm = w.abs_upper()
    th = (wm / rw).upper()
    if not th < arb("0.95"):
        raise RuntimeError("point too close to the Laurent circle")
    tl = M * th ** (NWC + 1) / (1 - th)
    return c0 + (tl / (wm * wm)).upper() * UNIT, c0p + (tl / wm).upper() * UNIT


# ------------------------------------------------------------------------------------------ k-jet algebra
ZERO = None


def zs(cap):
    ctx.cap = cap
    return acb_series([0])


def jadd(a, b):
    return [x + y for x, y in zip(a, b)]


def jsub(a, b):
    return [x - y for x, y in zip(a, b)]


def jsc(c, a):
    return [x * c for x in a]


def jmul(a, b):
    out = []
    for m in range(len(a)):
        s = None
        for i in range(m + 1):
            if a[i] is None or b[m - i] is None:
                continue
            t = a[i] * b[m - i]
            s = t if s is None else s + t
        out.append(s)
    return out


def jinv(a):
    r0 = 1 / a[0]
    r = [r0]
    for m in range(1, len(a)):
        s = None
        for i in range(1, m + 1):
            if a[i] is None:
                continue
            t = a[i] * r[m - i]
            s = t if s is None else s + t
        r.append(None if s is None else -(s * r0))
    return r


def fill(j, cap):
    z = zs(cap)
    return [z if x is None else x for x in j]


def const_jet(vals, cap):
    """a k-jet of constants (acb) as z-series of length 1."""
    ctx.cap = cap
    return [acb_series([v]) for v in vals]


# ------------------------------------------------------------------------------------------ q jets at a centre
def q_jets(zc, cap, kord=KJ):
    """k-jets (orders 0..KJ) of q, as z-series of length cap about the exact point (or ball) zc.
    cap = 1 gives a crude enclosure of the values on the ball zc. Returns (q, aux) with aux = Kerr series."""
    ctx.cap = cap
    t = acb_series([zc, 1]) if cap > 1 else acb_series([zc])
    z2 = t * t
    Dp = z2 + A * A
    f0 = (z2 - 2 * t + A * A) / Dp
    cK = (-2 * A) / Dp
    f0p = 2 * (z2 - A * A) / (Dp * Dp)                      # exact rational forms: every coefficient up to cap is exact
    cKp = 4 * A * t / (Dp * Dp)
    c, dc = [cK], [cKp]
    KO = kord
    u2 = z2 / (A * A)
    cK2 = (3 * u2 - 1) * (-4) / ((u2 + 1) * (u2 + 1) * (u2 + 1) * (A * A * A))
    phi = (21 * u2 * u2 - 18 * u2 + 1) / (10 * (3 * u2 - 1) * (3 * u2 - 1))
    for m in range(1, KO + 1):
        tw = twist_coeff(m)
        if tw is None:
            c.append(None)
            dc.append(None)
            continue
        coef, j = tw
        lau = laurent_m(m)
        if cap > 1:
            g = cK2 * coef
            for _ in range(j):
                g = g * phi
            cv, cpv = c_at(zc, lau)
            cp = g.integral() + cpv
            cm = cp.integral() + cv
            ctx.cap = cap
            c.append(acb_series(cm.coeffs()[:cap]))
            dc.append(acb_series(cp.coeffs()[:cap]))
        else:
            cv, cpv = c_at(zc, lau)
            c.append(acb_series([cv]))
            dc.append(acb_series([cpv]))
    ctx.cap = cap
    Z = acb_series([0])
    F0 = [f0] + [None] * KO
    dF0 = [f0p] + [None] * KO
    G2 = jadd(fill(jmul(F0, F0), cap), fill(jmul(c, c), cap))
    dG2 = jsc(2, jadd(fill(jmul(F0, dF0), cap), fill(jmul(c, dc), cap)))
    G1 = jsub(jsc(E2, G2), fill(F0, cap))
    dG1 = jsub(jsc(E2, dG2), fill(dF0, cap))
    lg = jsub(fill(jmul(dG1, jinv(G1)), cap), fill(jmul(dG2, jinv(G2)), cap))
    q = jsc(arb(3) / 16, fill(jmul(lg, lg), cap))
    return q, dict(f0=f0, Dp=Dp, t=t)


# ------------------------------------------------------------------------------------------ the jets check (A1 item 6)
def fable_q123(z):
    """Fable's q1, q2, q3 at the point z (part 3 code, qorders), transcribed into Arb; c_m from this file's Laurent."""
    n2, n1, n0 = N2, N1, N0
    N = n2 * z * z + n1 * z + n0
    dN = 2 * n2 * z + n1
    D = (z - 2) ** 2 + A * A
    dD = 2 * (z - 2)
    Dp = z * z + A * A
    L = dN / N - dD / D
    cs = [c_at(z, laurent_m(m)) for m in (1, 2, 3)]
    (c1, d1), (c2, d2), (c3, d3) = cs
    S1 = -4 * A * c1
    S1p = -4 * A * d1
    S2 = -4 * A * c2 + Dp * c1 * c1
    S2p = -4 * A * d2 + 2 * z * c1 * c1 + 2 * Dp * c1 * d1
    S3 = -4 * A * c3 + 2 * Dp * c1 * c2
    S3p = -4 * A * d3 + 4 * z * c1 * c2 + 2 * Dp * (d1 * c2 + c1 * d2)
    R1 = E2 / N - 1 / D
    R1p = -E2 * dN / N ** 2 + dD / D ** 2
    R2 = E2 ** 2 / N ** 2 - 1 / D ** 2
    R2p = -2 * E2 ** 2 * dN / N ** 3 + 2 * dD / D ** 3
    R3 = E2 ** 3 / N ** 3 - 1 / D ** 3
    R3p = -3 * E2 ** 3 * dN / N ** 4 + 3 * dD / D ** 4
    l1 = R1p * S1 + R1 * S1p
    l2 = R1p * S2 + R1 * S2p - (R2p * S1 * S1 + 2 * R2 * S1 * S1p) / 2
    l3 = R1p * S3 + R1 * S3p - (R2p * S1 * S2 + R2 * (S1p * S2 + S1 * S2p)) + (R3p * S1 ** 3 + 3 * R3 * S1 * S1 * S1p) / 3
    return [L * l1 * 3 / 8, L * l2 * 3 / 8 + l1 * l1 * 3 / 16, L * l3 * 3 / 8 + l1 * l2 * 3 / 8]


def engine_cauchy(zs_, rho="1/100", npts=32):
    """Cauchy means in k of the 50-digit engine's q(z; k) (_nve_lower_kc.ProblemC, its own Laurent c0), orders 1..KJ.
    Alias: c_{m+npts} rho^npts. Returns a list per point of [q_1..q_KJ] (mpmath complex)."""
    import mpmath as mp
    import sympy as sp
    import _nve_lower_kc as KC          # the engine's c0 (sets mp.dps = 50; spin from NVE_SPIN)
    mp.mp.dps = 50
    rr = mp.mpf(Fraction(rho).numerator) / Fraction(rho).denominator
    ks = [rr * mp.expj(2 * mp.pi * j / npts) for j in range(npts)]
    prs = [KC.ProblemC(KC.FK, k, sp.Rational(16, 25)) for k in ks]
    out = []
    for z in zs_:
        zz = mp.mpc(z.real, z.imag)
        qs = []
        for pr in prs:
            G1, dG1, G2, dG2 = pr.G(zz)
            qs.append(mp.mpf(3) / 16 * (dG1 / G1 - dG2 / G2) ** 2)
        out.append([mp.fsum(qv / k ** m for qv, k in zip(qs, ks)) / npts for m in range(1, KJ + 1)])
    return out, float(rr) ** npts


def jetcheck(points):
    """A1 item 6: series jets (orders 1..3) vs Fable's formulas; orders 1..KJ vs the engine's Cauchy means."""
    eng, alias = engine_cauchy(points)
    rows, worst_f, worst_fm, worst_e = [], 0.0, 0.0, [0.0] * KJ
    for z, e in zip(points, eng):
        zc = acb(z.real, z.imag)
        q, _ = q_jets(zc, 2)
        sj = [q[m].coeffs()[0] for m in range(1, KJ + 1)]
        fb = fable_q123(zc)
        rf = [float(abs(sj[i] - fb[i]).upper() / abs(fb[i]).lower()) for i in range(3)]          # radii included
        rfm = [abs(complex(sj[i].real.mid(), sj[i].imag.mid()) - complex(fb[i].real.mid(), fb[i].imag.mid()))
               / abs(complex(fb[i].real.mid(), fb[i].imag.mid())) for i in range(3)]
        worst_fm = max(worst_fm, max(rfm))
        re_ = [abs(complex(sj[i].real.mid(), sj[i].imag.mid()) - complex(e[i])) / abs(complex(e[i])) for i in range(KJ)]
        worst_f = max(worst_f, max(rf))
        worst_e = [max(a, b) for a, b in zip(worst_e, re_)]
        rows.append(dict(z=[z.real, z.imag], vs_fable=rf, vs_engine=re_))
    return dict(points=len(points), worst_vs_fable_orders_1_3=worst_f, worst_vs_fable_midpoints=worst_fm, worst_vs_engine_by_order=worst_e,
                engine_alias_scale=alias, rows=rows)



# ================================================================================ Kerr data, frame, boxes (Arb)
def kerr_roots():
    dsc = (N1 * N1 - 4 * N2 * N0).sqrt()
    return [acb((-N1 - dsc) / (2 * N2)), acb((-N1 + dsc) / (2 * N2)), acb(2, A), acb(2, -A)]


ROOTS = kerr_roots()
RP, RM, PP, PM = ROOTS
C0 = (N0 * (4 + A * A)).sqrt()


def ND_of(x):
    N = N2 * x * x + N1 * x + N0
    D = (x - 2) * (x - 2) + A * A
    return N, D


def ND_centred(zc, rad):
    """N and D on the box zc + rad*UNIT in centred (exact Taylor) form: no dependency wrapping."""
    u = arb(rad) * UNIT
    N = (N2 * zc * zc + N1 * zc + N0) + (2 * N2 * zc + N1) * u + N2 * u * u
    D = ((zc - 2) * (zc - 2) + A * A) + 2 * (zc - 2) * u + u * u
    return N, D


def qK_ball(x, zc=None, rad=None):
    """q_K = (3/16)(N'/N - D'/D)^2 on a ball (P_K = N/D exactly); centred evaluation when (zc, rad) are given."""
    if zc is not None:
        N, D = ND_centred(zc, rad)
        x = box(zc, rad)
    else:
        N, D = ND_of(x)
    if N.contains(0) or D.contains(0):
        raise CertFail("q_K: N or D may vanish on the ball")
    L = (2 * N2 * x + N1) / N - 2 * (x - 2) / D
    return L * L * 3 / 16


def box(zc, r):
    return zc + arb(r) * UNIT


def tail_factor(ratio, n):
    """sum_{j >= n} ratio^j = ratio^n / (1 - ratio), ratio < 1 (an upper bound, arb)."""
    ratio = arb(ratio).upper()
    if not ratio < 1:
        raise CertFail("tail ratio >= 1")
    return (ratio ** n / (1 - ratio)).upper()


def disc_sup(coeffs, rad, mout, rout):
    """Upper bound of |s| on |u| <= rad (box rad*UNIT, corner rad*sqrt2) for s = sum c_n u^n whose coefficients beyond
    the given ones obey |c_n| <= mout rout^-n (Cauchy on a disc of radius rout)."""
    coeffs = coeffs or [acb(0)]
    val = P.horner(coeffs, arb(rad) * UNIT)
    tl = arb(mout) * tail_factor(arb(rad) * arb(2).sqrt() / arb(rout), len(coeffs))
    return (val.abs_upper() + tl).upper()


def disc_ball(coeffs, rad, mout, rout):
    """Enclosure (acb) of s on the box rad*UNIT (same tail rule as disc_sup)."""
    coeffs = coeffs or [acb(0)]
    val = P.horner(coeffs, arb(rad) * UNIT)
    tl = (arb(mout) * tail_factor(arb(rad) * arb(2).sqrt() / arb(rout), len(coeffs))).upper()
    return val + tl * UNIT


class Frame:
    """sqrt(ND) and U = int_0^z dz/sqrt(ND) as z-series at a centre, continued from a predicted value (CR4)."""

    def __init__(self, zc, sq_pred, Uc, rout, cap=None):
        cap = cap or NZ
        self.zc, self.rout, self.cap = zc, rout, cap
        ctx.cap = cap
        t_ = acb_series([zc, 1])
        N, D = ND_of(t_)
        s = (N * D).sqrt()
        s0 = s.coeffs()[0]
        same, opp = (sq_pred - s0).contains(0), (sq_pred + s0).contains(0)
        if same and not opp:
            sg = 1
        elif opp and not same:
            sg = -1
        else:
            raise CertFail(f"branch of sqrt(ND) undecided at {zc}")
        if PLANT == "branchflip" and getattr(Frame, "_flip_next", False):
            sg, Frame._flip_next = -sg, False
        self.sq = s * sg
        self.isq = 1 / self.sq
        self.U = self.isq.integral() + Uc
        ctx.cap = cap
        self.U = acb_series(self.U.coeffs()[:cap])
        No, Do = ND_centred(zc, rout)
        if No.contains(0) or Do.contains(0):
            raise CertFail(f"ND may vanish on the outer box at {zc}")
        self.Msq = (No.abs_upper() * Do.abs_upper()).sqrt()
        self.Misq = 1 / (No.abs_lower() * Do.abs_lower()).sqrt()
        self.ep = (self.U * (2 * KAP)).exp()
        self.em = (self.U * (-2 * KAP)).exp()

    def predict(self, z1):
        """(sqrt(ND)(z1), U(z1)) by the series, with Cauchy tails (|z1 - zc| < rout required)."""
        h = z1 - self.zc
        hr = (h.abs_upper() / arb(self.rout)).upper()
        if not hr < arb("0.7"):
            raise CertFail("prediction step too long for the outer box")
        c = self.sq.coeffs()
        sqv = P.horner(c, h) + (self.Msq * tail_factor(hr, len(c))).upper() * UNIT
        cu = self.U.coeffs()
        uv = P.horner(cu, h) + (h.abs_upper() * self.Misq * tail_factor(hr, len(cu) - 1)).upper() * UNIT
        return sqv, uv

    def psi_sup(self, rad):
        """sup over the box rad*UNIT of psi = |sqrt(ND)| cosh(2 kappa (Re U - u0)) / kappa."""
        sq = disc_sup(self.sq.coeffs(), rad, self.Msq, self.rout)
        ub = disc_ball(self.U.coeffs(), rad, self.Misq * arb(self.rout), self.rout)   # |U_n| <= rout Misq rout^-n
        x = (ub.real - U0) * (2 * KAP)
        xm = fin_max([abs(x.upper()), abs(x.lower())])
        return (sq * arb(xm).cosh() / KAP).upper()


def chain_to_b():
    """U(b) and sqrt(ND)(b) by continuation from z = 0 (sqrt(ND)(0) = C0 > 0, U(0) = 0) along [0, b]."""
    b = acb(float(Fraction(R0S)))                         # the exact binary point R0F of _nve_eps_certify
    n = 64
    sq, U = acb(C0), acb(0)
    for j in range(n):
        zc = acb(float(Fraction(R0S)) * j / n)
        fr = Frame(zc, sq, U, rout=0.08, cap=40)
        z1 = acb(float(Fraction(R0S)) * (j + 1) / n) if j + 1 < n else b
        sq, U = fr.predict(z1)
    return b, sq, U


def circle_centres(n):
    """(zc, r, arclen) for n arcs of |z| = R0 (R0 = the exact binary point of R0S), the arc midpoints as centres."""
    R0 = arb(float(Fraction(R0S)))
    out = []
    for i in range(n):
        th = 2 * math.pi * (i + 0.5) / n
        zc = acb(float(R0) * math.cos(th), float(R0) * math.sin(th))
        tha = arb.pi() * 2 * i / n
        za = acb(R0 * tha.cos(), R0 * tha.sin())
        r = ((zc - za).abs_upper() + R0 * arb.pi() / n).upper() * arb("1.000001")
        out.append((zc, up_float(r) * 1.0000001, R0 * arb.pi() * 2 / n))
    return out


def lasso_pieces(hmax):
    """The registered capsule polygon (_nve_eps_certify.capsule_polygon, imported), cut into pieces of length <= hmax.
    -> list of (z0, z1) exact binary points, consecutive pieces sharing their vertices; and delta."""
    import _nve_eps_certify as EC
    poly, delta = EC.capsule_polygon()
    pieces = []
    for P0, P1 in zip(poly[:-1], poly[1:]):
        n = max(1, int(math.ceil(abs(P1 - P0) / hmax)))
        pts = [P0] + [P0 + (P1 - P0) * i / n for i in range(1, n)] + [P1]
        pieces += [(pts[i], pts[i + 1]) for i in range(n)]
    return pieces, delta, poly



RK = arb(1) / 5                                             # R_k (plan §3(c), A1): Cauchy circle in k
RS = arb(1) / 10                                            # R_S (plan §3(e))
ROUTF = 4                                                   # outer box radius / box radius (z-tail ratio sqrt2/4)


_EC = None


def EC():
    global _EC
    if _EC is None:
        import _nve_eps_certify as m                    # the present Statement A certifier (imported, unedited)
        _EC = m
        b_ = complex(float(Fraction(R0S)), 0.0)
        if REVERT != "envpin":
            poly_, _ = m.capsule_polygon()
            verts = V2.circle_vertices(96)
            if not (m.R0F == b_.real and poly_[0] == poly_[-1] == b_ and verts[0] == verts[-1] == b_):
                raise SystemExit("REFUSE: the loops do not share the registered base point")
    return _EC


def iv_box(zb):
    """the acb box zb as the certifier's mpmath.iv complex box (outward: endpoints rounded away)."""
    E = EC()
    iv = E.iv
    x, y = zb.real, zb.imag
    lo = lambda a: math.nextafter(float(a.lower()), -math.inf)
    hi = lambda a: math.nextafter(float(a.upper()), math.inf)
    return E.C(iv.mpf([lo(x), hi(x)]), iv.mpf([lo(y), hi(y)]))


def crude_dq(zb):
    """An upper bound of sup |Delta q(z; k)| over z in the box zb and every |k| <= R_k, from the present certifier's
    box_bounds (binomial majorants of the twist along the radial ray). It RAISES (NotRHP) if G1, G2 or P could vanish:
    a returned value also certifies holomorphy in k on the closed disc (plan §3(i)). Plant 'even' (K1): the twist is
    taken at k^2, so |k| <= R_k becomes |k'| <= R_k^2."""
    rk = up_float(RK * RK) if PLANT == "even" else up_float(RK)
    try:
        _dq, alpha, _beta, _ = EC().box_bounds(iv_box(zb), rk)
    except Exception as e:                              # NotRHP and friends: holomorphy not certified
        raise CertFail(f"holomorphy / majorant refused on a box: {e}")
    return arb(alpha)


def circle_integrals(n):
    """Box sums on the circle: l1 = sum len sup|q1| psi, Q[m] = sum len sup|q_m| psi (m = 1..KJ), and the crude
    integral sum len sup_{z in outer box, k in kbs} |Delta q| psi; also the U and branch closure at b."""
    b, sqb, Ub = chain_to_b()
    cs = circle_centres(n)
    Q = [arb(0)] * (KJ + 1)
    crude = arb(0)
    sq, U = sqb, Ub
    prev = Frame(b, sqb, Ub, rout=4 * cs[0][1])
    sq, U = prev.predict(cs[0][0])
    for idx, (zc, r, ln) in enumerate(cs):
        rout = ROUTF * r
        if not strip_ok(n, rout):
            raise CertFail("the 96-gon/circle strip is not covered by the outer boxes")
        fr = Frame(zc, sq, U, rout)
        ps = fr.psi_sup(r)
        q, _ = q_jets(zc, NZ)
        zO = box(zc, rout)
        mc = crude_dq(zO)
        for m in range(1, KJ + 1):
            sup = disc_sup(q[m].coeffs(), r, mc / RK ** m, rout)
            Q[m] = Q[m] + ln * sup * ps
        crude = crude + ln * mc * ps
        nxt = cs[idx + 1][0] if idx + 1 < len(cs) else b
        sq, U = fr.predict(nxt)
    closure = dict(dU=(U - Ub), sq_ratio=(sq / sqb))
    return dict(Q=Q, crude=crude, closure=closure, b=b, sqb=sqb, Ub=Ub)



# ================================================================================ the affine matching (plan §3(f))
def matching_constants():
    """rho1, rho2, pi1, pi2 as exact rationals: the grade's floats (bound_<spin>.json, Newton + Cauchy) rounded to
    denominators <= 1e16. Any values are valid (the bound holds for every analytic alpha, beta with the identity at 0);
    these only make it tight."""
    rd = os.path.join(RUNDIR, f"bound_{TAG}.json")
    src = os.environ.get("C3_MATCH") or (rd if os.path.exists(rd) else os.path.join(OUTD, f"bound_{TAG}.json"))
    rec = json.load(open(src))["roots"]
    def q_(v):
        fr = Fraction(v).limit_denominator(10 ** 16)
        return arb(fr.numerator) / fr.denominator
    return {k_: acb(q_(v[0]), q_(v[1])) for k_, v in rec.items()}


def alpha_beta_jets(mc, t_target=None):
    """k-jets (orders 0..KJ, acb) of alpha(k) = (p+ - r+)/(P_J(k) - R_J(k)) and beta(k) = r+ - alpha R_J(k), J = 2.
    Plant 'bigbeta' (K5): beta + (1/5)(k / t_target), which moves L by more than its distance to the singular set."""
    d0 = PP - RP
    a1 = (mc["pi1"] - mc["rho1"]) / d0
    a2 = (mc["pi2"] - mc["rho2"]) / d0
    den = [acb(1), a1, a2] + [acb(0)] * (KJ - 2)
    al = jinv(den)
    RJ = [RP, mc["rho1"], mc["rho2"]] + [acb(0)] * (KJ - 2)
    aR = jmul(al, RJ)
    be = [RP - aR[0]] + [-x for x in aR[1:]]
    if PLANT == "bigbeta":
        be[1] = be[1] + acb(1) / (5 * t_target)
    return al, be


def alpha_eta_ball(mc, kb, t_target=None):
    """alpha(k) and the shift eta(z, k) = (alpha - 1) z + beta on the k-box kb, in the cancellation-free form
    eta(z) = (alpha - 1)(z - r+) - alpha (rho1 k + rho2 k^2),  alpha - 1 = -(k (pi1 - rho1) + k^2 (pi2 - rho2))/den.
    Returns (alpha, a function of a z-ball giving eta)."""
    d0 = PP - RP
    dk = kb * (mc["pi1"] - mc["rho1"]) + kb * kb * (mc["pi2"] - mc["rho2"])
    den = d0 + dk
    if den.contains(0):
        raise CertFail("P_J - R_J may vanish on the k-disc")
    al = d0 / den
    am1 = -dk / den
    shift = al * (kb * mc["rho1"] + kb * kb * mc["rho2"])
    plant = kb / (5 * t_target) if PLANT == "bigbeta" else acb(0)

    def eta(zb):
        return am1 * (zb - RP) - shift + plant
    return al, eta


def kdisc(R):
    """an acb box containing the closed disc |k| <= R."""
    return acb(arb(0, R), arb(0, R))


# ================================================================================ composition s(z + eta(k))
def deriv_over_fact(s, i):
    c = s.coeffs()
    out = []
    for n in range(len(c) - i):
        out.append(c[n + i] * math.comb(n + i, i))
    ctx.cap = len(c)
    return acb_series(out if out else [0])


def compose(s, eta, cap):
    """k-jet of s(z + eta(z, k)) as z-series (coefficients valid below cap - KJ), eta a k-jet with eta[0] = None."""
    res = [s] + [None] * KJ
    pw = [None] * (KJ + 1)
    pw = list(eta)                                          # eta^1
    for i in range(1, KJ + 1):
        Di = deriv_over_fact(s, i)
        ctx.cap = cap
        for m in range(i, KJ + 1):
            if pw[m] is None:
                continue
            term = Di * pw[m]
            res[m] = term if res[m] is None else res[m] + term
        if i < KJ:
            pw = jmul(pw, eta)
    return res


def eta_series(al, be, zc, cap):
    ctx.cap = cap
    tz = acb_series([zc, 1])
    return [None] + [tz * al[m] + be[m] for m in range(1, KJ + 1)]


# ================================================================================ the lasso (tamed, plan §3(b), A1)
def lasso_integrals(hmax, al, be, mc, fr_b, b, t_target=None):
    """Box sums on the lasso of ||G_m|| (scaled Frobenius), m = 1..KJ, G(z, k) = f(z, k) V(z + eta)/W, the crude sum,
    Xihat = int_L G_1 dz (scaled basis), and the frame closure (U increment, branch)."""
    pieces, delta, poly = lasso_pieces(hmax)
    T01, T10 = (U0 * 2 * KAP).exp(), (U0 * (-2 * KAP)).exp()
    nt = NZ - KJ
    Gs = [arb(0)] * (KJ + 1)
    crude = arb(0)
    Xh = [[acb(0), acb(0)], [acb(0), acb(0)]]
    kD = kdisc(RK)
    alD, etaD = alpha_eta_ball(mc, kD, t_target)
    sq, U = fr_b.predict((acb(pieces[0][0]) + acb(pieces[0][1])) / 2)
    for idx, (z0, z1) in enumerate(pieces):
        zc = (acb(z0) + acb(z1)) / 2
        h = acb(z1) - acb(z0)
        ln = h.abs_upper()
        r = up_float(ln / 2) * 1.0000001
        rout = ROUTF * r
        if PLANT == "branchflip" and idx == len(pieces) // 2:
            Frame._flip_next = True
        fr = Frame(zc, sq, U, rout)
        q, _ = q_jets(zc, NZ)
        eta = eta_series(al, be, zc, NZ)
        qKc = compose(q[0], eta, NZ)
        ctx.cap = NZ
        alj = [acb_series([x]) for x in al]
        f = jsub(fill(jmul(jinv(alj), q), NZ), fill(jmul(alj, fill(qKc, NZ)), NZ))
        sqc = fill(compose(fr.sq, eta, NZ), NZ)
        epc = fill(compose(fr.ep, eta, NZ), NZ)
        emc = fill(compose(fr.em, eta, NZ), NZ)
        fs = jmul(f, sqc)
        e00 = jsc(1 / W, fs)
        e01 = jsc(T01 / W, jmul(fs, emc))
        e10 = jsc(-T10 / W, jmul(fs, epc))
        e11 = jsc(-1 / W, fs)
        # crude sup of ||G|| over the outer box x |k| <= R_k (also certifies holomorphy there)
        zO = box(zc, rout)
        dqc = crude_dq(zO)
        fq = (qK_ball(None, zc, rout).abs_upper() + dqc).upper()
        zeta = zO + etaD(zO)
        rz = up_float((zeta - zc).abs_upper()) * 1.0000001          # zeta lies in the box zc + rz*UNIT
        qz = qK_ball(None, zc, rz).abs_upper()
        fabs = ((1 / alD).abs_upper() * fq + alD.abs_upper() * qz).upper()
        Nb, Db = ND_centred(zc, rz)
        if Nb.contains(0) or Db.contains(0):
            raise CertFail("ND may vanish on the box round the shift")
        Uz = fr.U.coeffs()[0] + (arb(rz) * arb(2).sqrt() / (Nb.abs_lower() * Db.abs_lower()).sqrt()).upper() * UNIT
        x = (Uz.real - U0) * (2 * KAP)
        Vn = ((Nb.abs_upper() * Db.abs_upper()).sqrt() * arb(fin_max([abs(x.upper()), abs(x.lower())])).cosh() / KAP).upper()
        MG = (fabs * Vn).upper()
        for m in range(1, KJ + 1):
            mo = MG / RK ** m
            sups = [disc_sup(e[m].coeffs()[:nt], r, mo, rout) for e in (e00, e01, e10, e11)]
            fro = (sum(s_ * s_ for s_ in sups)).sqrt().upper()
            Gs[m] = Gs[m] + ln * fro
        crude = crude + ln * MG
        # Xihat: int over the piece of G_1 (scaled basis), series integrated from -h/2 to h/2, plus the tail
        for (i, j), e in (((0, 0), e00), ((0, 1), e01), ((1, 0), e10), ((1, 1), e11)):
            c = e[1].coeffs()[:nt]
            if len(c) != nt:
                raise CertFail(f"Xihat series has {len(c)} of {nt} coefficients")
            hh = h / 2
            val = acb(0)
            for n_, cn in enumerate(c):
                val += cn * (hh ** (n_ + 1) - (-hh) ** (n_ + 1)) / (n_ + 1)
            tl = (MG / RK * tail_factor(arb(r) * arb(2).sqrt() / arb(rout), nt) * ln).upper()
            Xh[i][j] = Xh[i][j] + val + tl * UNIT
        nxt = (acb(pieces[idx + 1][0]) + acb(pieces[idx + 1][1])) / 2 if idx + 1 < len(pieces) else b
        sq, U = fr.predict(nxt)
    return dict(G=Gs, crude=crude, Xihat=Xh, sq_end=sq, U_end=U, delta=delta, poly=poly, pieces=len(pieces))



# ================================================================================ S(k) (plan §3(e), A1)
def jm_mat(Aa, Bb):
    """product of 2x2 matrices of k-jets (lists of acb)."""
    out = [[None, None], [None, None]]
    for i in range(2):
        for j in range(2):
            out[i][j] = jadd(jmul(Aa[i][0], Bb[0][j]), jmul(Aa[i][1], Bb[1][j]))
    return out


def jconst(x):
    return [x] + [acb(0)] * KJ


def s_jets(fr_b, b, al, be):
    """k-jets of the u0-scaled S = T^-1 Phi_K(zeta_b)^-1 diag(1, 1/alpha) Phi_K(b) T and of D^-1 S^-1 D (the latter
    returned without D: the caller conjugates), with Phi^-1 = adj(Phi)/W (det Phi_K = W): no inversion. det S = 1/alpha
    [CR5]: S^-1 is computed as Phi_b^-1 diag(1, alpha) Phi_K(zeta_b), never as adj(S)."""
    cap = NZ
    ctx.cap = cap
    s4 = fr_b.sq.sqrt()                                    # (ND)^(1/4), principal at b (sqrt(ND)(b) > 0)
    if not (s4.coeffs()[0].real.lower() > 0):
        raise CertFail("(ND)^(1/4) at b is not on the positive branch")
    vp = s4 * (fr_b.U * KAP).exp()
    vm = s4 * (fr_b.U * (-KAP)).exp()
    ctx.cap = cap
    dvp = acb_series(vp.derivative().coeffs())
    dvm = acb_series(vm.derivative().coeffs())
    eta_b = [None] + [al[m] * b + be[m] for m in range(1, KJ + 1)]
    ctx.cap = cap
    eta_s = [None] + [acb_series([x]) for x in eta_b[1:]]
    comp = [[compose(vp, eta_s, cap), compose(vm, eta_s, cap)], [compose(dvp, eta_s, cap - 1), compose(dvm, eta_s, cap - 1)]]
    Phz = [[[(x.coeffs()[0] if x is not None and x.coeffs() else acb(0)) for x in e] for e in row] for row in comp]
    Phb = [[jconst(Phz[i][j][0]) for j in range(2)] for i in range(2)]
    eT = (KAP * U0).exp()                                  # T = diag(e^-kappa u0, e^kappa u0)
    Tm = [[jconst(1 / eT), jconst(acb(0))], [jconst(acb(0)), jconst(eT)]]
    Ti = [[jconst(eT), jconst(acb(0))], [jconst(acb(0)), jconst(1 / eT)]]
    adj = lambda M: [[M[1][1], [-x for x in M[0][1]]], [[-x for x in M[1][0]], M[0][0]]]
    ainv = jinv(list(al))
    dS = [[jconst(acb(1)), jconst(acb(0))], [jconst(acb(0)), ainv]]
    dA = [[jconst(acb(1)), jconst(acb(0))], [jconst(acb(0)), list(al)]]
    Wi = 1 / W
    S = jm_mat(jm_mat(jm_mat(Ti, adj(Phz)), dS), jm_mat(Phb, Tm))
    S = [[[x * Wi for x in S[i][j]] for j in range(2)] for i in range(2)]
    Si = jm_mat(jm_mat(jm_mat(Ti, adj(Phb)), dA), jm_mat(Phz, Tm))
    Si = [[[x * Wi for x in Si[i][j]] for j in range(2)] for i in range(2)]
    return S, Si, Phb


def s_crude(fr_b, b, mc, Dm, t_target=None):
    """upper bounds of sup ||S|| and sup ||D^-1 S^-1 D|| over |k| <= R_S (scaled Frobenius), by moduli; certifies
    alpha != 0 and zeta_b off the singular set there."""
    kD = kdisc(RS)
    al, eta = alpha_eta_ball(mc, kD, t_target)
    if al.contains(0):
        raise CertFail("alpha may vanish on |k| <= R_S")
    rz = up_float(eta(b).abs_upper()) * 1.0000001
    N, D = ND_centred(b, rz)
    if N.contains(0) or D.contains(0):
        raise CertFail("zeta_b may reach the singular set")
    ND_up, ND_lo = N.abs_upper() * D.abs_upper(), N.abs_lower() * D.abs_lower()
    dND = ((2 * N2 * box(b, rz) + N1) * D + N * 2 * (box(b, rz) - 2)).abs_upper()
    Uz = fr_b.U.coeffs()[0] + (arb(rz) * arb(2).sqrt() / ND_lo.sqrt()).upper() * UNIT
    x = (Uz.real - U0) * KAP
    ex = arb(fin_max([abs(x.upper()), abs(x.lower())])).exp()
    v = ND_up.sqrt().sqrt() * ex                           # |v+- e^-+kappa u0| <= |ND|^(1/4) e^(|kappa (Re U - u0)|)
    dv = v * (dND / (4 * ND_lo) + KAP / ND_lo.sqrt())
    nPz = (2 * v * v + 2 * dv * dv).sqrt()
    return al, nPz


def jet_norm(M, m):
    return sum((M[i][j][m].abs_upper() ** 2 for i in range(2) for j in range(2)), arb(0)).sqrt().upper()



# ================================================================================ the jets walk (plan §3(a))
NT = V2.NT


def walk_K(rows, mu):
    """max over j of (max over m of rows[j][m]) / mu^j, from upper ends only (A3 item 4)."""
    if REVERT == "walkK":
        return V2.amax(max(r_, key=float) / mu ** j for j, r_ in enumerate(rows))
    return V2.amax([(fin_max(r_) / mu ** j).upper() for j, r_ in enumerate(rows)])


def step_jets(zc, hvec, rho, kord):
    """One Taylor step of the variational system (k-orders 0..kord) from the exact point zc to zc + hvec, at k = 0.
    v_m'' = -sum_l q_l v_{m-l}; the z-Taylor recurrence of v2.step for the vector (v_0..v_kord). Tail: v2's majorant
    with Q = sup over the box of half-side rho of sum_l |q_l| (the block lower-triangular row sum): |V_j| <= K mu^j for
    all j once Q rho^2 <= 0.9 * 2 NT (NT + 1) (same induction, sup norm over the jet components: |q_{l,i}| <= sup|q_l|
    rho^-i, so sum_{l,i} |q_{l,i}| |V_{m-l,j-i}| <= Q K mu^j sum_i 2^-i <= 2 Q K mu^j, and mu^2 = 4/rho^2 gives the step for
    j >= NT - 1; K is the maximum over j <= NT. The factor 0.9 is slack, not needed by the induction).
    -> list over m of the 2x2 transfer blocks T_m, or None (the caller halves rho)."""
    rb = arb(rho)
    try:
        qb, _ = q_jets(zc + rb * UNIT, 1, kord)
    except Exception:
        return None
    Q = arb(0)
    for x in qb:
        v = (x.coeffs() or [acb(0)])[0]                    # an identically zero jet (K1's odd orders) has no coefficients
        if not v.is_finite():
            return None
        Q = Q + v.abs_upper()
    if not Q * rb * rb < arb(2 * NT * (NT + 1) * 9) / 10:
        return None
    q, _ = q_jets(zc, NT + 3, kord)
    qc = [x.coeffs() + [acb(0)] * (NT + 3 - len(x.coeffs())) for x in q]
    mu = 2 / rb
    hm = hvec.abs_upper()
    x = (mu * hm).upper()
    if not x < arb(51) / 100:
        return None
    cols = []
    for e in ((acb(1), acb(0)), (acb(0), acb(1))):
        V = [[e[0], e[1]]] + [[acb(0), acb(0)] for _ in range(kord)]
        for j in range(NT - 1):
            for m in range(kord + 1):
                s = acb(0)
                for l in range(m + 1):
                    ql, vv = qc[l], V[m - l]
                    for i in range(j + 1):
                        s += ql[i] * vv[j - i]
                V[m].append(-s / ((j + 1) * (j + 2)))
        Kc = walk_K([[V[m][j].abs_upper() for m in range(kord + 1)] for j in range(NT + 1)], mu)
        tail = (Kc * x ** (NT + 1) / (1 - x)).upper()
        dtail = (Kc * mu * (NT + 1) * x ** NT / ((1 - x) * (1 - x))).upper()
        vals = [P.horner(V[m], hvec) + tail * UNIT for m in range(kord + 1)]
        ders = [P.horner([V[m][j] * j for j in range(1, NT + 1)], hvec) + dtail * UNIT for m in range(kord + 1)]
        cols.append((vals, ders))
    Ts = [[[cols[0][0][m], cols[1][0][m]], [cols[0][1][m], cols[1][1][m]]] for m in range(kord + 1)]
    if not all(e.is_finite() for T_ in Ts for r_ in T_ for e in r_):
        return None
    return Ts


def mat_mul(X, Y):
    return [[X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
            [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]]]


def mat_add(X, Y):
    return [[X[i][j] + Y[i][j] for j in range(2)] for i in range(2)]


def walk_jets(vertices, kord):
    """Transport of the jets of the fundamental matrix (Y(b) = I) round the closed polygon; v2.walk's step control
    (rho = half the distance to the singular set, steps rho/4, halving on refusal), with every step ending on an exact
    point and every edge exactly on its vertex. Returns the jets [M_0..M_kord] of the monodromy (Y basis)."""
    assert vertices[0] == vertices[-1]
    sing = [complex(float(x.real.mid()), float(x.imag.mid())) for x in ROOTS]
    Z = acb(0)
    M = [[[acb(1), Z], [Z, acb(1)]]] + [[[Z, Z], [Z, Z]] for _ in range(kord)]
    nst = 0
    for P0, P1 in zip(vertices[:-1], vertices[1:]):
        pos = P0
        while pos != P1:
            dist = min([abs(pos - s_) for s_ in sing] + [abs(pos) - V2.LIMZ])
            if not dist > 0:                                # A3 item 9
                raise CertFail(f"the walk is not away from the singular set or the Laurent circle at {pos}")
            rho = 0.5 * dist
            rem = abs(P1 - pos)
            while True:
                nxt = P1 if rem <= rho / 4 else pos + (P1 - pos) * ((rho / 4) / rem)
                zc = acb(pos.real, pos.imag)
                zn = acb(nxt.real, nxt.imag)
                Ts = step_jets(zc, zn - zc, rho, kord)
                if Ts is not None:
                    break
                rho /= 2
                if rho < 1e-4:
                    raise CertFail(f"no admissible disc at {pos}")
            newM = []
            for m in range(kord + 1):
                acc = None
                for l in range(m + 1):
                    pr = mat_mul(Ts[l], M[m - l])
                    acc = pr if acc is None else mat_add(acc, pr)
                newM.append(acc)
            M = newM
            pos, nst = nxt, nst + 1
    return M, nst



def npb_norm(Phb):
    """||Phi_K(b) T||_F, T = diag(e^-kappa u0, e^kappa u0), from the k = 0 jets of Phi_K(b) (unscaled vp, vm).
    FIX after the independent code read (item a): the sigma, sigma_A tails need the u0-SCALED basis. C3_REVERT=nPb_unscaled
    restores the old line (revert test only)."""
    if REVERT == "nPb_unscaled":
        return fro([[Phb[i][j][0] for j in range(2)] for i in range(2)])
    eTb = (KAP * U0).exp()
    return fro([[Phb[i][0][0] / eTb, Phb[i][1][0] * eTb] for i in range(2)])


def selftest_npb():
    """The test for the fix: npb_norm(Phb) must equal ||Phs||_F, Phs = Phi_b T the scaled Kerr basis built independently
    by kerr_basis(); FAIL under C3_REVERT=nPb_unscaled (ratio about 1.1 at 9/10)."""
    b, sqb, Ub = chain_to_b()
    frb = Frame(b, sqb, Ub, rout=ROUTF * 0.001)
    mc = matching_constants()
    al, be = alpha_beta_jets(mc, 1 / 80)
    _, _, Phb = s_jets(frb, b, al, be)
    Phs, _ = kerr_basis(frb, b)
    a_, ref = npb_norm(Phb), sum((abs(Phs[i][j]) ** 2 for i in range(2) for j in range(2)), arb(0)).sqrt()
    ok = bool(abs(a_ - ref).upper() < arb("1e-20") * ref.upper())
    return dict(spin=SPIN, revert=REVERT or None, npb=float(a_), ref_scaled=float(ref.mid()), ratio=float(a_ / ref.mid()),
                PASS=ok)


def selftest_a3():
    """A3's tests; each PASSES on the new code and FAILS under its revert (C3_REVERT = the test's name)."""
    import random
    from mpmath.libmp import from_man_exp, round_nearest
    EC()                                                    # imports the certifiers; sets iv.dps = 40
    rows = {}
    rng = random.Random(20261203)
    bad = 0
    old = ctx.prec
    for i in range(3000):
        man, e1 = rng.getrandbits(_IV.prec) | 1, -_IV.prec - rng.randint(-3, 3)
        man2, e2 = rng.getrandbits(_IV.prec) | 1, -_IV.prec - rng.randint(-3, 3)
        sg = rng.choice((1, -1))
        raw1, raw2 = from_man_exp(sg * man, e1, _IV.prec, round_nearest), from_man_exp(man2, e2, _IV.prec, round_nearest)
        x, y = _IV.make_mpf((raw1, raw1)), _IV.make_mpf((raw2, raw2))
        ax, ay = arb((sg * man, e1)), arb((man2, e2))
        ctx.prec = 640
        truth = (ax.exp(), ay.log(), (ax / ay).atan())
        tr = [_arb_frac(t) for t in truth]
        ctx.prec = old
        for v, (lo, hi) in zip((_IV.exp(x), _IV.log(y), _IV.atan2(x, y)), tr):
            a_, b_ = _iv_frac(v)
            bad += not (a_ <= lo and hi <= b_)
    rows["iv_harden"] = bad == 0
    bad = 0
    for i in range(2000):
        x = arb((rng.getrandbits(200) | 1, -200 - rng.randint(-6, 6)))
        bad += Fraction(up_float(x)) < _arb_frac(x)[1]
    rows["upfloat"] = bad == 0
    z_ = arb(0)
    tie = [[arb(1), arb(1) + arb((1, -60))], [z_, z_]]
    rows["walkK"] = bool(walk_K(tie, arb(1)) >= arb(1) + arb((1, -60)))
    rows["closure_sign"] = (not closes(acb(arb(0, 2)))) and closes(acb(arb(1, "1e-9"))) and (not one_sign(True, True)) \
        and one_sign(True, False)
    try:
        fin_max([arb(1), arb("nan")])
        rows["finite"] = False
    except CertFail:
        rows["finite"] = True
    rc = {}
    for nm, extra in (("EPS_DELTA", "wide"), ("EPS_R0", "1.30"), ("C2_PLANT", "holo")):
        env = {k_: v_ for k_, v_ in os.environ.items() if not k_.startswith(("EPS_", "C2_"))}
        env.update({nm: extra, "C3_MODE": "modhash"})
        pr_ = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], env=env, capture_output=True)
        rc[nm] = [pr_.returncode, "REFUSE: environment variables set" in pr_.stderr.decode()]
    env = {k_: v_ for k_, v_ in os.environ.items() if not k_.startswith(("EPS_", "C2_"))}
    env["C3_MODE"] = "modhash"
    clean = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], env=env, capture_output=True).returncode
    rows["envpin"] = all(v_[0] != 0 and v_[1] for v_ in rc.values()) and clean == 0
    def rout_of(n):
        return ROUTF * circle_centres(n)[0][1]
    rows["strip"] = strip_ok(4000, rout_of(4000)) and not strip_ok(60000, rout_of(60000))
    f_ = lambda v: _IV.mpf([v - 1e-9, v + 1e-9])
    rows["winding"] = winding_ok([f_(1), f_(0), f_(1), f_(0)]) and not winding_ok([f_(-1), f_(0), f_(-1), f_(0)]) \
        and not winding_ok([f_(1), f_(1), f_(0), f_(0)])
    return dict(spin=SPIN, revert=REVERT or None, tests=rows, env_rc=rc, PASS=all(rows.values()))


# ================================================================================ assembly (plan §2, §4)
def kerr_basis(fr_b, b):
    """Phi_b T (the u0-scaled Kerr basis at b) and its inverse via det = W."""
    sq = fr_b.sq.coeffs()[0]
    s4 = sq.sqrt()
    Ub = fr_b.U.coeffs()[0]
    vp, vm = s4 * (Ub * KAP).exp(), s4 * (Ub * (-KAP)).exp()
    Nb, Db = ND_of(b)
    dl = ((2 * N2 * b + N1) * Db + Nb * 2 * (b - 2)) / (4 * Nb * Db)
    eT = (KAP * U0).exp()
    Phs = [[vp / eT, vm * eT], [vp * (dl + KAP / sq) / eT, vm * (dl - KAP / sq) * eT]]
    det = Phs[0][0] * Phs[1][1] - Phs[0][1] * Phs[1][0]
    if not (det - W).contains(0):
        raise CertFail("det of the Kerr basis is not W")
    Pi = [[Phs[1][1] / W, -Phs[0][1] / W], [-Phs[1][0] / W, Phs[0][0] / W]]
    return Phs, Pi


def fro(Mx):
    """upper bound of the Frobenius norm (entry moduli rounded up first: sqrt of a ball round 0 would be nan)."""
    return sum((Mx[i][j].abs_upper() ** 2 for i in range(2) for j in range(2)), arb(0)).sqrt().upper()


def poly_bound(coefs, t, lo, crude, R):
    """sum_{m=lo..KJ} t^m coefs[m] + (crude + sum_{m=0..KJ} R^m coefs[m]) (t/R)^(KJ+1) / (1 - t/R)  (all upper)."""
    s = arb(0)
    for m in range(lo, KJ + 1):
        s = s + t ** m * coefs[m]
    tot = crude
    for m in range(0, KJ + 1):
        tot = tot + R ** m * coefs[m]
    return (s + tot * tail_factor(t / R, KJ + 1)).upper()


def assemble(C_, t):
    """E_C, E_L, the (Z1) margin and the (Z2), (Z3) checks at t (a point arb). Every input is an enclosure; every
    t-dependent bound is nondecreasing in t (plan §2.5), so the check at t covers 0 < |k| <= t."""
    t = arb(t)
    Q, G = C_["Q"], C_["G"]
    l1, lh1 = Q[1], G[1]
    e2 = poly_bound(Q, t, 2, C_["crudeC"], RK)
    e3 = poly_bound(Q, t, 3, C_["crudeC"], RK)
    eh2 = poly_bound(G, t, 2, C_["crudeL"], RK)
    sg = poly_bound(C_["Sn"], t, 2, C_["crudeS"], RS)
    sA = poly_bound(C_["SAn"], t, 2, C_["crudeSA"], RS)
    ell = t * l1 + e2
    nu = (e3 + t * l1 * e2 + e2 * e2 / 2 + ell ** 3 * ell.exp() / 6).upper()
    nY, nX, nXi, nXh, nS1, nS1D = C_["nY"], C_["nX"], C_["nXi"], C_["nXh"], C_["nS1"], C_["nS1D"]
    x12, x21, y12, y21 = C_["ax12"], C_["ax21"], C_["ay12"], C_["ay21"]
    n2 = (t * t * nY + nu).upper()
    n = (t * nX + n2).upper()
    EC_ = (4 * C_["sh2"] * (t ** 4 * y12 * y21 + (t * x12 + t * t * y12) * nu + (t * x21 + t * t * y21) * nu
                            + nu * nu / 2)).upper()
    lh = t * lh1 + eh2
    rZ = (eh2 + lh * lh * lh.exp() / 2).upper()
    a_ = t * nS1D + sA
    b_ = t * nXh + rZ
    c_ = t * nS1 + sg
    zeta = (sA + rZ + sg + a_ * b_ + a_ * c_ + b_ * c_ + a_ * b_ * c_).upper()
    EL = (C_["mu2"] * (2 * t * nXi * n2 * n + 2 * t * t * nXi * nX * n2 + ((t * nXi + zeta) ** 2 + 2 * zeta) * n * n)).upper()
    lhs = (C_["c2lo"] * t * t).lower()
    rhs = (C_["c3up"] * t ** 3 + EC_ + EL).upper()
    Z1 = bool(lhs > rhs)
    Z2 = bool((arb(2).sqrt() * (t * nX + t * t * nY + nu)).upper() < 2)
    Z3 = bool((t * C_["tau1"] + C_["nD"] * rZ).upper() < C_["imtr"])
    return dict(t=float(t.mid()), Z1=Z1, Z2=Z2, Z3=Z3, ok=Z1 and Z2 and Z3, margin=float((lhs / rhs).lower()),
                E_C=float(EC_), E_L=float(EL), bound=float((EC_ + EL).upper()), eps2=float(e2), eps3=float(e3),
                epshat2=float(eh2), sigma=float(sg), sigma_A=float(sA), nu_t3=float(nu / t ** 3), zeta_t2=float(zeta / t ** 2),
                rho_Z=float(rZ))



def has_overlap_omega(kw):
    """kappa * (U increment round L) must contain +w or -w of the present certifier's omega certificate."""
    import _nve_eps_certify as EC_
    w = iv_to_acb(EC_.omega_certificate())
    return one_sign(ovl(kw, w), ovl(kw, -w))


def homotopy_check(mc, t, t_target, hl):
    """[CR1] at radius t: sup over L x |k| <= t of |eta(z, k)| < dist(L, {r+-, p+-}) (straight-line homotopy off the
    singular set; at z = b it also covers the base path b -> zeta_b). Plant 'homplant' adds k/(5 t_target) here only."""
    kT = kdisc(arb(t))
    _, etaT0 = alpha_eta_ball(mc, kT, t_target)
    etaT = (lambda zb: etaT0(zb) + kT / (5 * t_target)) if PLANT == "homplant" else etaT0
    pieces, _, _ = lasso_pieces(hl)
    sups, dists = [], []
    for (z0, z1) in pieces:
        zc = (acb(z0) + acb(z1)) / 2
        r = (acb(z1) - acb(z0)).abs_upper() / 2
        sups.append(etaT(box(zc, up_float(r) * 1.0000001)).abs_upper())
        dists += [((zc - x).abs_lower() - r).lower() for x in ROOTS]
    eta_sup, dist_lo = fin_max(sups), fin_min(dists)
    return dict(t=t, ok=bool(eta_sup < dist_lo), eta_sup=float(eta_sup.upper()), dist_lo=float(dist_lo.lower()),
                eta_sup_arb=eta_sup, dist_lo_arb=dist_lo)


# ================================================================================ the run
def ovl(a, b):
    """True if the acb balls a and b may hold the same value (their difference contains 0)."""
    return bool((a - b).contains(0))


def _arb_of_iv(x):
    """Arb ball containing the mpmath.iv interval x: the hull of its exact dyadic endpoints (_mpi_)."""
    ends = []
    for s_, man, ex, _bc in x._mpi_:
        if man == 0 and ex != 0:                            # mpmath's inf / nan have a zero mantissa and a nonzero exponent
            raise CertFail("iv_to_acb: non-finite endpoint")
        ends.append(arb((-int(man) if s_ else int(man), int(ex))))
    return ends[0].union(ends[1])


def iv_to_acb(z):
    """An acb ball containing the mpmath.iv complex box z. FIX (CERT_PLAN Amendment A2): outward, from the exact dyadic
    endpoints; used only in the omega gate and K4's overlaps. C3_REVERT=iv_to_acb restores the old line (test only)."""
    re, im = z.re, z.im
    if REVERT == "iv_to_acb":
        mid = lambda x: (float(x.a) + float(x.b)) / 2
        rad = lambda x: (float(x.b) - float(x.a)) / 2 * (1 + 1e-12) + 1e-300
        return acb(arb(mid(re), rad(re)), arb(mid(im), rad(im)))
    return acb(_arb_of_iv(re), _arb_of_iv(im))


def _arb_frac(x):
    """(lower, upper) of the arb x as exact Fractions (mid - rad, mid + rad)."""
    def fr(y):
        man, ex = y.man_exp()
        return Fraction(int(man)) * Fraction(2) ** int(ex)
    return fr(x.mid()) - fr(x.rad()), fr(x.mid()) + fr(x.rad())


def _iv_frac(x):
    def fr(t):
        s_, man, ex, _bc = t
        return Fraction(-int(man) if s_ else int(man)) * Fraction(2) ** int(ex)
    return fr(x._mpi_[0]), fr(x._mpi_[1])


def selftest_ivconv():
    """A2's test: the ball must contain the interval, exactly (Fractions). Cases: the omega certificate, the first-order
    certificate's three integrals, and planted intervals. FAIL under C3_REVERT=iv_to_acb."""
    E = EC()
    iv, C = E.iv, E.C
    Ip, Im, I0, _ = E.first_order_certificate()
    cases = [("omega", E.omega_certificate()), ("Iplus", Ip), ("Iminus", Im), ("I0", I0)]
    thin = iv.mpf(1) / 10
    neg = -(iv.mpf(1) / 3) * iv.pi
    zero = iv.mpf([-iv.mpf(1) / 7, iv.mpf(1) / 9])
    wide = iv.mpf([iv.mpf(1) / 10, iv.mpf(7) / 3])
    cases += [("thin_neg", C(thin, neg)), ("zero_wide", C(zero, wide)), ("point", C(iv.mpf(2), iv.mpf(-3)))]
    rows = {}
    for nm, z in cases:
        b = iv_to_acb(z)
        ok = True
        for x, y in ((z.re, b.real), (z.im, b.imag)):
            lo, hi = _iv_frac(x)
            bl, bh = _arb_frac(y)
            ok = ok and bl <= lo and hi <= bh
        rows[nm] = ok
    return dict(spin=SPIN, revert=REVERT or None, contains=rows, PASS=all(rows.values()))


def build(t_target, nc, hl):
    """Every enclosure the bound needs, the geometry certificates and the two-route overlaps (K4)."""
    t0 = time.time()
    rec = dict(spin=SPIN, R0=R0S, u0=float(U0.mid()), plant=PLANT, KJ=KJ, NZ=NZ, NWC=NWC, RK=float(RK.mid()),
               RS=float(RS.mid()), circle_boxes=nc, lasso_piece=hl)
    b, sqb, Ub = chain_to_b()
    if not (sqb.real.lower() > 0):
        raise CertFail("sqrt(ND)(b) not pinned positive")
    # [CR4] Kerr's frame single-valued round C: no zero of N or D in |z| <= R0
    R0a = arb(float(Fraction(R0S)))
    if not all(x.abs_lower() > R0a for x in ROOTS):
        raise CertFail("a zero of N or D lies in |z| <= R0")
    mc = matching_constants()
    al, be = alpha_beta_jets(mc, t_target)
    # A3 item 6: the winding of L about (r+, r-, p+, p-), with the existing certifier's own branch test and pin
    E = EC()
    try:
        _bx, _dl, _du, wind, _np = E.lasso_boxes()
    except (E.BranchFail, E.NotRHP) as e:
        raise CertFail(f"lasso_boxes, branch or winding: {e}")
    if not winding_ok(wind):
        raise CertFail("the winding of L is not (1, 0, 1, 0)")
    rec["winding"] = [[float(_IV.mpf(w_).a), float(_IV.mpf(w_).b)] for w_ in wind]
    # circle
    Cc = circle_integrals(nc)
    if REVERT != "closure" and not (Cc["closure"]["dU"].contains(0) and closes(Cc["closure"]["sq_ratio"])):
        raise CertFail("the frame does not close round C")
    log(f"  circle: {nc} boxes, l1 {Cc['Q'][1].str(6)}, Q2 {Cc['Q'][2].str(6)}, Q3 {Cc['Q'][3].str(6)}, crude {Cc['crude'].str(4)}"
        f"  [{time.time() - t0:.0f} s]")
    # lasso
    frb = Frame(b, sqb, Ub, rout=ROUTF * hl / 2)
    Ll = lasso_integrals(hl, al, be, mc, frb, b, t_target)
    if REVERT != "closure" and not closes(Ll["sq_end"] / sqb):
        raise CertFail("sqrt(ND) does not return to itself round L (branch)")
    kw = (Ll["U_end"] - Ub) * KAP
    if REVERT != "closure" and not has_overlap_omega(kw):
        raise CertFail("the U increment round L is not +-kappa omega of the omega certificate")
    log(f"  lasso: {Ll['pieces']} pieces, l1hat {Ll['G'][1].str(6)}, G2 {Ll['G'][2].str(6)}, crude {Ll['crude'].str(4)}, "
        f"kappa dU {kw.str(10)}  [{time.time() - t0:.0f} s]")
    # walk
    MC, nC = walk_jets(V2.circle_vertices(96), 2)
    import _nve_eps_certify as EC_
    poly, _ = EC_.capsule_polygon()
    ML, nL = walk_jets(poly, 1)
    Phs, Pi = kerr_basis(frb, b)
    conj = lambda Mx: mat_mul(mat_mul(Pi, Mx), Phs)
    M0I = [[MC[0][i][j] - (1 if i == j else 0) for j in range(2)] for i in range(2)]
    if not all(x.contains(0) for r_ in M0I for x in r_):
        raise CertFail("M0(0) != I")
    D0 = conj(ML[0])
    if not (D0[0][1].contains(0) and D0[1][0].contains(0)):
        raise CertFail("the Kerr basis does not diagonalise M1(0)")
    X, Y = conj(MC[1]), conj(MC[2])
    Xi1 = conj(ML[1])
    Xi = [[Xi1[0][0] / D0[0][0], Xi1[0][1] / D0[0][0]], [Xi1[1][0] / D0[1][1], Xi1[1][1] / D0[1][1]]]
    m = -D0[0][0]
    sh = (m - 1 / m) / 2
    sh2 = sh * sh
    c2 = -4 * sh2 * X[0][1] * X[1][0]
    c3c = -4 * sh2 * (X[0][1] * Y[1][0] + X[1][0] * Y[0][1])
    c3l = (2 * (m * m - 1) * X[0][0] * X[1][0] * Xi[0][1] + 2 * (1 - 1 / (m * m)) * X[0][0] * X[0][1] * Xi[1][0]
           - 2 * (m * m - 1 / (m * m)) * Xi[0][0] * X[0][1] * X[1][0])
    c3 = c3c + c3l
    log(f"  walk: {nC} + {nL} steps; c2 {c2.str(15)}; c3 {c3.str(15)}  [{time.time() - t0:.0f} s]")
    # S
    S, Si, Phb = s_jets(frb, b, al, be)
    Dm = [[-m, acb(0)], [acb(0), -1 / m]]
    SA = [[[x * (Dm[j][j] / Dm[i][i]) for x in Si[i][j]] for j in range(2)] for i in range(2)]   # D^-1 S^-1 D
    S1 = [[S[i][j][1] for j in range(2)] for i in range(2)]
    S1D = [[S1[i][j] * (Dm[j][j] / Dm[i][i]) for j in range(2)] for i in range(2)]
    alS, nPz = s_crude(frb, b, mc, Dm, t_target)
    nPb = npb_norm(Phb)
    eTb = (KAP * U0).exp()
    rec_nPb = dict(used=float(nPb), scaled=float(fro([[Phb[i][0][0] / eTb, Phb[i][1][0] * eTb] for i in range(2)])),
                   unscaled=float(fro([[Phb[i][j][0] for j in range(2)] for i in range(2)])))
    mu2 = fin_max([(m.abs_upper()) ** 2, (1 / m).abs_upper() ** 2])
    crudeS = (nPz * fin_max([arb(1), (1 / alS).abs_upper()]) * nPb / (2 * KAP)).upper()
    crudeSA = (mu2 * nPb * fin_max([arb(1), alS.abs_upper()]) * nPz / (2 * KAP)).upper()
    # [CR1] homotopy: sup over L x |k| <= t of |eta| < dist(L, singular set), at the target (and again in run() at
    # every grid radius it reports)
    hc = homotopy_check(mc, t_target, t_target, hl)
    eta_sup, dist_lo = hc["eta_sup_arb"], hc["dist_lo_arb"]
    homotopy = bool(eta_sup < dist_lo) or REVERT == "homotopy"
    # K4: two routes
    Ip, Im, I0, _err = EC_.first_order_certificate()
    w = EC_.omega_certificate()
    e2u = (U0 * 2 * KAP).exp()
    X_alt = [[-iv_to_acb(I0) / (2 * KAP), -iv_to_acb(Im) / (2 * KAP) * e2u], [iv_to_acb(Ip) / (2 * KAP) / e2u, iv_to_acb(I0) / (2 * KAP)]]
    ok_X = all(ovl(X[i][j], X_alt[i][j]) for i in range(2) for j in range(2))
    wa = iv_to_acb(w)
    ok_m = ovl(m, wa.exp()) or ovl(m, (-wa).exp())
    S1use = [[-x for x in row] for row in S1] if PLANT == "s1flip" else S1
    S1Duse = [[S1use[i][j] * (Dm[j][j] / Dm[i][i]) for j in range(2)] for i in range(2)]
    Xh = Ll["Xihat"]
    Xi_alt = [[Xh[i][j] + S1use[i][j] - S1Duse[i][j] for j in range(2)] for i in range(2)]
    ok_Xi = all(ovl(Xi[i][j], Xi_alt[i][j]) for i in range(2) for j in range(2))
    # S1 against Fable's closed form -Phi_b^-1 [[0, eta(b)], [-eta(b) q_K(b), alpha1]] Phi_b (scaled), diagnostic
    eb = al[1] * b + be[1]
    qb = qK_ball(b)
    Mf = [[acb(0), eb], [-eb * qb, al[1]]]
    S1F = [[-x for x in row] for row in mat_mul(mat_mul(kerr_basis(frb, b)[1], Mf), Phs)]
    ok_S1F = all(ovl(S1[i][j], S1F[i][j]) for i in range(2) for j in range(2))
    tau1 = ((m - 1 / m) * Xi[0][0]).abs_upper()
    trM1 = -(m + 1 / m)
    C_ = dict(Q=Cc["Q"], G=Ll["G"], crudeC=Cc["crude"], crudeL=Ll["crude"],
              Sn=[jet_norm(S, mm) for mm in range(KJ + 1)], SAn=[jet_norm(SA, mm) for mm in range(KJ + 1)],
              crudeS=crudeS, crudeSA=crudeSA, nX=fro(X), nY=fro(Y), nXi=fro(Xi), nXh=fro(Xh), nS1=fro(S1), nS1D=fro(S1D),
              ax12=X[0][1].abs_upper(), ax21=X[1][0].abs_upper(), ay12=Y[0][1].abs_upper(), ay21=Y[1][0].abs_upper(),
              sh2=sh2.abs_upper(), mu2=mu2, c2lo=c2.abs_lower(), c3up=c3.abs_upper(), tau1=tau1,
              nD=((m.abs_upper()) ** 2 + (1 / m).abs_upper() ** 2).sqrt(), imtr=abs(trM1.imag).lower())
    rec.update(nPb=rec_nPb, revert=REVERT or None, c2_contains_0=bool(c2.contains(0)), c3_contains_0=bool(c3.contains(0)), c2=c2.str(20), c3=c3.str(20), c3_circle=c3c.str(12), c3_lasso=c3l.str(12), m=m.str(15),
               kappa_dU_lasso=kw.str(15), omega_cert=str(w.re) + " + i " + str(w.im),
               norms=dict(X=float(C_["nX"]), Y=float(C_["nY"]), Xi=float(C_["nXi"]), Xihat=float(C_["nXh"]),
                          S1=float(C_["nS1"]), D_S1_D=float(C_["nS1D"]), l1=float(Cc["Q"][1].upper()),
                          l1hat=float(Ll["G"][1].upper()), mu2=float(mu2), sinh2=float(C_["sh2"])),
               Q=[float(x.upper()) for x in Cc["Q"]], G=[float(x.upper()) for x in Ll["G"]],
               crude=dict(C=float(Cc["crude"].upper()), L=float(Ll["crude"].upper()), S=float(crudeS), SA=float(crudeSA)),
               Sn=[float(x) for x in C_["Sn"]], SAn=[float(x) for x in C_["SAn"]],
               homotopy=dict(ok=homotopy, eta_sup=float(eta_sup.upper()), dist_lo=float(dist_lo.lower())),
               K4=dict(X=ok_X, m=ok_m, Xi=ok_Xi, S1_vs_fable_closed_form=ok_S1F),
               closure=dict(circle_dU=Cc["closure"]["dU"].str(10), circle_ratio=Cc["closure"]["sq_ratio"].str(30),
                            lasso_ratio=(Ll["sq_end"] / sqb).str(30)),
               steps=dict(circle=nC, lasso=nL), build_time=round(time.time() - t0, 1))
    return C_, rec



def truth_rows(radii):
    """K3: |F - c2 k^2 - c3 k^3| at the grade's engine points (50 digits; c2, c3 from formula.jsonl)."""
    import mpmath as mp
    mp.mp.dps = 50
    fr = [json.loads(l) for l in open(os.path.join(OUTD, "formula.jsonl")) if json.loads(l)["spin"] == SPIN][-1]
    c2, c3 = mp.mpc(*fr["c2"]), mp.mpc(*fr["c3"])
    eng = [json.loads(l) for l in open(os.path.join(OUTD, f"engine_{TAG}.jsonl"))]
    out = {}
    for r in eng:
        if r["kind"] != "point":
            continue
        k, F = mp.mpc(*r["k"]), mp.mpc(*r["F"])
        out.setdefault(r["rho"], []).append(float(abs(F - c2 * k ** 2 - c3 * k ** 3)))
    return out


KNOWN_PLANTS = ("", "even", "binom", "bigbeta", "s1flip", "homplant", "branchflip", "epsbranch", "epsbranch0")
REG_TARGET = {"9/10": Fraction(1, 80), "3/10": Fraction(1, 320), "227/250": Fraction(1, 80)}


def pin_run(t_target, nc, hl):
    """A4 item 4: a registered run (C3_REG=1) takes nothing but the registered inputs."""
    if REVERT == "envpin":
        return
    if PLANT not in KNOWN_PLANTS:
        raise SystemExit(f"REFUSE: unknown plant {PLANT!r}")
    if os.environ.get("C3_REG") == "1":
        stray = [k_ for k_ in ("C3_TLOW", "C3_NZ", "C3_NW", "C3_MATCH") if k_ in os.environ]
        inside = os.path.realpath(RUNDIR).startswith(os.path.realpath(OUTD))
        if stray or t_target != REG_TARGET.get(SPIN) or (nc, hl) != (4000, 0.002) or not inside:
            raise SystemExit(f"REFUSE: a registered run takes the registered inputs only (stray {stray}, target {t_target}, "
                             f"boxes {nc}, {hl}, run directory inside fable_c3: {inside})")


def input_hashes():
    """sha256 of the data files this run reads (A4 item 4)."""
    rd = os.path.join(RUNDIR, f"bound_{TAG}.json")
    fs = [os.environ.get("C3_MATCH") or (rd if os.path.exists(rd) else os.path.join(OUTD, f"bound_{TAG}.json")),
          os.path.join(OUTD, "formula.jsonl"), os.path.join(OUTD, f"engine_{TAG}.jsonl")]
    if SPIN == "227/250":
        fs.append(os.path.join(RUNDIR, "zero_227_250.json"))
    return {os.path.relpath(f_, ROOT): hashlib.sha256(open(f_, "rb").read()).hexdigest() for f_ in fs if os.path.exists(f_)}


def versions():
    import flint
    import mpmath
    return dict(python=sys.version.split()[0], python_flint=flint.__version__, mpmath=mpmath.__version__)


def run():
    t_target = Fraction(os.environ.get("C3_TARGET", "1/80" if SPIN == "9/10" else "1/320"))
    tT = target_float(t_target)
    nc = int(os.environ.get("C3_NC", "4000"))
    hl = float(os.environ.get("C3_HL", "0.002"))
    tlow = float(Fraction(os.environ.get("C3_TLOW", "1/100000")))
    log(f"c3 certificate: spin {SPIN}, R0 {R0S}, u0 {float(U0.mid())}, target {t_target}, plant '{PLANT or 'none'}', "
        f"revert '{REVERT or 'none'}'")
    pin_run(t_target, nc, hl)
    EC()
    out = dict(kind="c3_certificate", spin=SPIN, plant=PLANT, revert=REVERT or None, modules=module_hashes(),
               inputs=input_hashes(), versions=versions())
    if REVERT and os.environ.get("C3_MAIN") == "1":
        raise SystemExit("REFUSE: C3_REVERT is set in a main run")
    if os.environ.get("C3_MAIN") == "1" and (NZ, NWC, nc, hl) != (32, 420, 4000, 0.002) or \
            (os.environ.get("C3_MAIN") == "1" and os.environ.get("C3_MATCH")):
        raise SystemExit("REFUSE: a main run uses the registered NZ, NW, boxes and matching")
    try:
        out = run_inner(out, t_target, tT, nc, hl, tlow)
    except (CertFail, ValueError, ZeroDivisionError) as e:    # A3 item 7, A4 item 5: every step, with its own reason
        out.update(verdict="NO_R", why=(str(e) if isinstance(e, CertFail) else f"{type(e).__name__}: {e}"))
        log(f"VERDICT spin {SPIN}: NO r ({e})")
    if module_hashes() != out["modules"]:
        raise SystemExit("REFUSE: a module changed on disk, or was imported late, during the run")
    return out


def run_inner(out, t_target, tT, nc, hl, tlow):
    C_, rec = build(tT, nc, hl)
    out.update(rec)
    geo_ok = rec["homotopy"]["ok"]
    k4 = rec["K4"]
    log(f"  homotopy [CR1] {geo_ok} (sup|eta| {rec['homotopy']['eta_sup']:.4g} < dist {rec['homotopy']['dist_lo']:.4g}); "
        f"K4 overlaps X {k4['X']}, m {k4['m']}, Xi {k4['Xi']}; S1 vs Fable's closed form {k4['S1_vs_fable_closed_form']}")
    rows = []
    at = assemble(C_, arb(tT))
    rows.append(at)
    r_cert = None
    if at["ok"] and geo_ok:
        r_cert = tT
        tt = tT
        while True:
            tt *= 21 / 20
            if tt >= float(RS.mid()) * 0.9:
                break
            # [CR1] again at every reported radius (independent code read, item e)
            a2 = assemble(C_, arb(tt))
            hc = homotopy_check(matching_constants(), tt, tT, hl)
            a2["homotopy_ok"], a2["homotopy_eta_sup"], a2["homotopy_dist_lo"] = hc["ok"], hc["eta_sup"], hc["dist_lo"]
            rows.append(a2)
            if not (a2["ok"] and (hc["ok"] or REVERT == "homotopy")):
                break
            r_cert = tt
    else:
        tt = tT
        while tt > tlow:
            tt *= 19 / 20
            a2 = assemble(C_, arb(tt))
            hc = homotopy_check(matching_constants(), tt, tT, hl)
            a2["homotopy_ok"] = hc["ok"]
            rows.append(a2)
            if a2["ok"] and (hc["ok"] or REVERT == "homotopy"):
                r_cert = tt
                break
    out["grid"] = rows
    out["r_certified_on_grid"] = r_cert
    out["target_passed"] = bool(at["ok"] and geo_ok)
    for rw in rows[:3] + rows[-1:]:
        log(f"  t = {rw['t']:.6g}: Z1 {rw['Z1']} (margin {rw['margin']:.3f}), Z2 {rw['Z2']}, Z3 {rw['Z3']}; E_C {rw['E_C']:.3e}, "
            f"E_L {rw['E_L']:.3e}; nu/t^3 {rw['nu_t3']:.3f}, zeta/t^2 {rw['zeta_t2']:.3f}")
    # K3: the bound against the truth (radii below R_S only)
    try:
        tr = truth_rows(None)
        k3 = []
        for rs, vals in sorted(tr.items(), key=lambda kv: float(kv[0])):
            tt = float(rs)
            if tt >= float(RS.mid()) * 0.9:
                k3.append(dict(t=tt, evaluable=False, why="t >= R_S"))
                continue
            bnd = assemble(C_, arb(tt))["bound"]
            k3.append(dict(t=tt, evaluable=True, bound=bnd, truth_max=max(vals), holds=bnd >= max(vals),
                           power=(bnd / 1e4) < max(vals), slack=bnd / max(vals)))
        out["K3"] = k3
    except FileNotFoundError:
        out["K3"] = "no engine records for this spin"
    if SPIN == "227/250":                                   # K2: a true zero inside
        z = json.load(open(os.path.join(RUNDIR, "zero_227_250.json")))
        az = float(z["abs_zero"])
        out["K2"] = dict(abs_zero=az, target_refused=not out["target_passed"],
                         r_below_zero=(r_cert is None or r_cert < az),
                         behaves=(not out["target_passed"]) and (r_cert is None or r_cert < az))
    ok_ctrl = geo_ok and (REVERT == "k4" or (k4["X"] and k4["m"] and k4["Xi"]))
    out["verdict"] = ("CERTIFIED r = %s" % r_cert) if (r_cert is not None and ok_ctrl) else "NO_R"
    log(f"VERDICT spin {SPIN} (plant '{PLANT or 'none'}'): {out['verdict']}; target {t_target} passed: {out['target_passed']}")
    return out


if __name__ == "__main__":
    mode = os.environ.get("C3_MODE", "jetcheck")
    if mode == "selftest_npb":
        r = selftest_npb()
        log(json.dumps(r))
        sys.exit(0 if r["PASS"] else 1)
    if mode == "modhash":
        EC()
        import _nve_lower_kc as _kc                         # noqa: F401  (hashed too: the engine of the jets check)
        log(json.dumps(module_hashes()))
        sys.exit(0)
    if mode == "selftest_a3":
        r = selftest_a3()
        log(json.dumps(r))
        sys.exit(0 if r["PASS"] else 1)
    if mode == "selftest_ivconv":
        r = selftest_ivconv()
        log(json.dumps(r))
        sys.exit(0 if r["PASS"] else 1)
    if mode == "run":
        os.makedirs(OUTD, exist_ok=True)
        fn = os.environ.get("C3_OUT") or os.path.join(OUTD, f"cert_{TAG}{('_' + PLANT) if PLANT else ''}.json")
        if os.path.exists(fn):                              # A4 item 5: no stale record can be judged
            os.remove(fn)
        res = run()
        with open(fn, "w") as fh:
            json.dump(res, fh, indent=1, default=str)
        log(f"wrote {fn}")
    if mode == "devwalk":
        t0 = time.time()
        circ = V2.circle_vertices(96)
        MC, n1 = walk_jets(circ, 2)
        b, sqb, Ub = chain_to_b()
        frb = Frame(b, sqb, Ub, rout=0.01)
        log(f"circle walk: {n1} steps, M0 - I = {[[ (MC[0][i][j] - (1 if i == j else 0)).abs_upper() for j in range(2)] for i in range(2)]} {time.time() - t0:.0f}s")
        import _nve_eps_certify as EC_
        poly, delta = EC_.capsule_polygon()
        ML, n2 = walk_jets(poly, 1)
        log(f"lasso walk: {n2} steps {time.time() - t0:.0f}s")
        s4 = frb.sq.coeffs()[0].sqrt()
        Ubv = frb.U.coeffs()[0]
        vp, vm = s4 * (Ubv * KAP).exp(), s4 * (Ubv * (-KAP)).exp()
        Nb, Db = ND_of(b)
        dl = ((2 * N2 * b + N1) * Db + Nb * 2 * (b - 2)) / (4 * Nb * Db)
        eT = (KAP * U0).exp()
        Phs = [[vp / eT, vm * eT], [vp * (dl + KAP / frb.sq.coeffs()[0]) / eT, vm * (dl - KAP / frb.sq.coeffs()[0]) * eT]]
        det = Phs[0][0] * Phs[1][1] - Phs[0][1] * Phs[1][0]
        Pi = [[Phs[1][1] / det, -Phs[0][1] / det], [-Phs[1][0] / det, Phs[0][0] / det]]
        conj = lambda Mx: mat_mul(mat_mul(Pi, Mx), Phs)
        D0 = conj(ML[0])
        X, Y = conj(MC[1]), conj(MC[2])
        m = -D0[0][0]
        Xi1 = conj(ML[1])
        Xi = [[Xi1[0][0] / D0[0][0], Xi1[0][1] / D0[0][0]], [Xi1[1][0] / D0[1][1], Xi1[1][1] / D0[1][1]]]
        sh2 = ((m - 1 / m) / 2) ** 2
        c2 = -4 * sh2 * X[0][1] * X[1][0]
        c3 = (-4 * sh2 * (X[0][1] * Y[1][0] + X[1][0] * Y[0][1]) + 2 * (m * m - 1) * X[0][0] * X[1][0] * Xi[0][1]
              + 2 * (1 - 1 / (m * m)) * X[0][0] * X[0][1] * Xi[1][0] - 2 * (m * m - 1 / (m * m)) * Xi[0][0] * X[0][1] * X[1][0])
        log(f"det Phi = {det.str(8)} (W = {W.str(8)}); D offdiag {D0[0][1].abs_upper()}, {D0[1][0].abs_upper()}; m = {m.str(10)}")
        log(f"c2 = {c2.str(20)}\nc3 = {c3.str(20)}  {time.time() - t0:.0f}s")
    if mode == "devlasso":
        t0 = time.time()
        hmax = float(os.environ.get("C3_HL", "0.006"))
        b, sqb, Ub = chain_to_b()
        frb = Frame(b, sqb, Ub, rout=ROUTF * hmax / 2)
        mc = matching_constants()
        al, be = alpha_beta_jets(mc, 1 / 80)
        r = lasso_integrals(hmax, al, be, mc, frb, b, 1 / 80)
        nX = sum((abs(r["Xihat"][i][j]) ** 2 for i in range(2) for j in range(2)), arb(0)).sqrt()
        log(f"hmax={hmax} pieces={r['pieces']} l1hat={r['G'][1].str(6)} G2={r['G'][2].str(6)} G3={r['G'][3].str(5)} "
            f"G8={r['G'][8].str(4)} crude={r['crude'].str(4)} |Xihat|={nX.str(6)} dU={(r['U_end'] - Ub).str(8)} "
            f"sqratio={(r['sq_end'] / sqb).str(5)} {time.time() - t0:.0f}s")
    if mode == "devcircle":
        t0 = time.time()
        n = int(os.environ.get("C3_NC", "400"))
        r = circle_integrals(n)
        log(f"n={n} l1={r['Q'][1].str(6)} Q2={r['Q'][2].str(6)} Q3={r['Q'][3].str(6)} "
            f"Q8={r['Q'][8].str(4)} crude={r['crude'].str(4)} dU={r['closure']['dU'].str(5)} {time.time() - t0:.0f}s")
    if mode == "jetcheck":
        pts = [complex(float(R0S) * math.cos(2 * math.pi * j / 16), float(R0S) * math.sin(2 * math.pi * j / 16)) for j in range(16)]
        import _nve_eps_certify as EC_
        poly, _ = EC_.capsule_polygon()
        ring = poly[1:-1]
        rpf = complex(float(RP.real.mid()), 0.0)
        ppf = complex(2.0, float(A.mid()))
        near = [min(ring, key=lambda z: abs(z - rpf)), min(ring, key=lambda z: abs(z - ppf))]
        step = max(1, len(ring) // 14)
        lpts = near + [ring[i] for i in range(0, len(ring), step)][:14]
        r = jetcheck(pts + lpts)
        r["circle_points"], r["lasso_points"] = len(pts), len(lpts)
        log(json.dumps({k: v for k, v in r.items() if k != "rows"}, indent=1))
        fn = os.environ.get("C3_OUT") or os.path.join(OUTD, f"jetcheck_{TAG}{('_' + PLANT) if PLANT else ''}.json")
        with open(fn, "w") as fh:
            json.dump(r, fh, indent=1, default=str)
