#!/usr/bin/env python3
"""A4 item 2: call-site tests of scripts/_nve_c3_certify.py. For each site the real caller is run with its helper replaced
(a sentinel, or an input the check must refuse) and must react; the same test must FAIL on a copy of the source with the
named one-line mutation (the old line, or the check deleted). Plus rows on the real data: wide intervals with planted
inward raw functions, balls of positive radius, the real lasso reversed and widened.
    NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 python -I scripts/c3_selftest_sites.py      (exit 0 = all as stated)"""
import json
import os
import random
import sys
import types
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATH = os.path.join(HERE, "_nve_c3_certify.py")
SRC = open(PATH).read()
from mpmath import iv as _iv                                # noqa: E402
NAMES = ("exp", "log", "atan2", "cos", "sin")
PRISTINE = {nm: getattr(_iv, nm) for nm in NAMES}           # before any copy hardens iv: mpmath's own functions


def pristine():
    """every copy hardens mpmath's own functions, never an already hardened version"""
    os.environ.pop("EPS_R0", None)                          # set by the copy before it; the script refuses an inherited one
    for nm_ in NAMES:
        setattr(_iv, nm_, PRISTINE[nm_])


class Hit(BaseException):
    """The sentinel: passes through every 'except Exception'."""


def load(src):
    pristine()
    m = types.ModuleType("c3_copy")
    m.__file__ = PATH
    exec(compile(src, PATH, "exec"), m.__dict__)
    m.log = lambda *a: None
    return m


def hit(*a, **k):
    raise Hit


def surfaces(f, *a):
    try:
        f(*a)
    except Hit:
        return True
    except Exception:
        return False
    return False


def refuses(M, text, f, *a):
    try:
        f(*a)
    except M.CertFail as e:
        return text in str(e)
    except (Hit, Exception):
        return False
    return False


def fake_E(M):
    """the real certifier module with a fast lasso_boxes (its winding is tested on the real data below)"""
    E = M.EC()
    iv = M._IV
    return types.SimpleNamespace(lasso_boxes=lambda: (None, None, None, [iv.mpf(1), iv.mpf(0), iv.mpf(1), iv.mpf(0)], 0),
                                 BranchFail=E.BranchFail, NotRHP=E.NotRHP)


def t_homotopy_radius(M):
    M.up_float = hit
    return surfaces(M.homotopy_check, M.matching_constants(), 1 / 80, 1 / 80, 0.1)


def t_homotopy_finite(M):
    M.alpha_eta_ball = lambda *a: (None, lambda zb: M.acb("nan"))
    return refuses(M, "non-finite", M.homotopy_check, M.matching_constants(), 1 / 80, 1 / 80, 0.1)


def t_strip(M):
    M.strip_ok = lambda *a: False
    M.q_jets = hit
    return refuses(M, "strip is not covered", M.circle_integrals, 400)


def t_winding(M):
    M.EC = lambda E=fake_E(M): E
    M.winding_ok = lambda w: False
    M.circle_integrals = hit
    return refuses(M, "the winding of L is not", M.build, 1 / 80, 4000, 0.002)


def t_xihat_len(M):
    b, sqb, Ub = M.chain_to_b()
    mc = M.matching_constants()
    al, be = M.alpha_beta_jets(mc, 1 / 80)
    pieces, dl, poly = M.lasso_pieces(0.002)
    M.lasso_pieces = lambda h: (pieces[:1], dl, poly)
    real = M.jsc

    def short(c, a):
        r = real(c, a)
        if sys._getframe(1).f_code.co_name == "lasso_integrals":
            r = [None if x is None else M.acb_series(x.coeffs()[:10]) for x in r]
        return r
    M.jsc = short
    return refuses(M, "Xihat series has", M.lasso_integrals, 0.002, al, be, mc, M.Frame(b, sqb, Ub, rout=0.004), b, 1 / 80)


def t_walk_guard(M):
    return refuses(M, "the walk is not away", M.walk_jets, [complex(0.5), complex(0.6), complex(0.5)], 0)


def _cc(M, ratio):
    z = M.arb(0)
    return dict(Q=[z] * 9, crude=z, closure=dict(dU=M.acb(0), sq_ratio=ratio))


def t_circle_closure(M):
    M.EC = lambda E=fake_E(M): E
    M.circle_integrals = lambda n: _cc(M, M.acb(M.arb(0, 2)))
    M.lasso_integrals = hit
    return refuses(M, "does not close round C", M.build, 1 / 80, 4000, 0.002)


def t_lasso_closure(M):
    M.EC = lambda E=fake_E(M): E
    M.circle_integrals = lambda n: _cc(M, M.acb(1))
    _, sqb, Ub = M.chain_to_b()
    M.lasso_integrals = lambda *a: dict(sq_end=sqb * M.acb(M.arb(0, 2)), U_end=Ub)
    M.has_overlap_omega = hit
    return refuses(M, "does not return to itself round L", M.build, 1 / 80, 4000, 0.002)


def t_omega_gate(M):
    E = M.EC()
    real = E.omega_certificate
    E.omega_certificate = lambda: None
    M.iv_to_acb = lambda w: M.acb(M.arb(0, 5), M.arb(0, 5))
    try:
        return M.has_overlap_omega(M.acb(0)) is False
    finally:
        E.omega_certificate = real


def t_walk_K(M):
    M.walk_K = hit
    return surfaces(M.step_jets, M.acb(1.2639), M.acb(0, 0.01), 0.05, 0)


def t_rk(M):
    M.up_float = hit
    return surfaces(M.crude_dq, M.box(M.acb(1.2639), 0.001))


def t_target(M):
    M.target_float = hit
    M.build = lambda *a: (_ for _ in ()).throw(M.CertFail("stop"))
    return surfaces(M.run)


def t_series_error(M):
    M.build = lambda *a: (_ for _ in ()).throw(ValueError("planted"))
    try:
        r = M.run()
    except Exception:
        return False
    return r.get("verdict") == "NO_R" and r.get("why") == "ValueError: planted"


def t_after_build(M):
    k4 = dict(X=True, m=True, Xi=True, S1_vs_fable_closed_form=True)
    M.build = lambda *a: ({}, dict(homotopy=dict(ok=True, eta_sup=0.0, dist_lo=1.0), K4=k4))
    M.assemble = lambda *a: (_ for _ in ()).throw(M.CertFail("planted after build"))
    try:
        r = M.run()
    except Exception:
        return False
    return r.get("verdict") == "NO_R" and r.get("why") == "planted after build" and r.get("plant") == "" and bool(r.get("modules"))


def t_unknown_plant(M):
    M.PLANT = "no_such_plant"
    M.build = hit
    try:
        M.run()
    except SystemExit as e:
        return "unknown plant" in str(e)
    except (Hit, Exception):
        return False
    return False


SITES = {
    "homotopy_radius": (t_homotopy_radius, "up_float(r) * 1.0000001)).abs_upper())", "float(r.upper()))).abs_upper())"),
    "homotopy_finite": (t_homotopy_finite, "eta_sup, dist_lo = fin_max(sups), fin_min(dists)", "eta_sup, dist_lo = max(sups), min(dists)"),
    "strip": (t_strip, "        if not strip_ok(n, rout):", "        if False:"),
    "winding": (t_winding, "    if not winding_ok(wind):", "    if False:"),
    "xihat_len": (t_xihat_len, "            if len(c) != nt:", "            if False:"),
    "walk_guard": (t_walk_guard, "            if not dist > 0:", "            if False:"),
    "circle_closure": (t_circle_closure, 'closes(Cc["closure"]["sq_ratio"])', '(Cc["closure"]["sq_ratio"] - 1).contains(0)'),
    "lasso_closure": (t_lasso_closure, 'not closes(Ll["sq_end"] / sqb)', 'not (Ll["sq_end"] / sqb - 1).contains(0)'),
    "omega_gate": (t_omega_gate, "return one_sign(ovl(kw, w), ovl(kw, -w))", "return ovl(kw, w) or ovl(kw, -w)"),
    "walk_K": (t_walk_K, "Kc = walk_K([[V[m][j].abs_upper() for m in range(kord + 1)] for j in range(NT + 1)], mu)",
               "Kc = V2.amax(max((V[m][j].abs_upper() for m in range(kord + 1)), key=float) / mu ** j for j in range(NT + 1))"),
    "rk": (t_rk, "else up_float(RK)", "else float(RK.upper())"),
    "target": (t_target, "tT = target_float(t_target)", "tT = float(t_target)"),
    "series_error": (t_series_error, "except (CertFail, ValueError, ZeroDivisionError) as e:", "except CertFail as e:"),
    "after_build": (t_after_build, "        out = run_inner(out, t_target, tT, nc, hl, tlow)\n    except (CertFail, ValueError, ZeroDivisionError) as e:",
                    "        out = run_inner(out, t_target, tT, nc, hl, tlow)\n    except ValueError as e:"),
    "unknown_plant": (t_unknown_plant, "    if PLANT not in KNOWN_PLANTS:", "    if False:"),
}


def sites():
    rows = {}
    for nm, (test, old, new) in SITES.items():
        assert SRC.count(old) == 1, (nm, SRC.count(old))
        good = test(load(SRC))
        bad = test(load(SRC.replace(old, new)))
        rows[f"site {nm}"] = dict(PASS=bool(good and not bad), as_coded=bool(good), mutated=bool(bad))
    return rows


# ---------------------------------------------------------------------------------------- rows on real data
def iv_rows(M):
    """wide and point intervals for the five functions; each planted inward raw version must be caught un-hardened."""
    from mpmath.libmp import from_man_exp, round_nearest
    from flint import ctx
    iv, raw = M._IV, PRISTINE
    rng = random.Random(4)
    names = NAMES

    def pt(pos):
        man, e = rng.getrandbits(iv.prec) | 1, -iv.prec + rng.randint(-3, 2)
        sg = 1 if pos else rng.choice((1, -1))
        return sg * man, e

    def mk(a, b):
        ra, rb = (from_man_exp(x[0], x[1], iv.prec, round_nearest) for x in (a, b))
        return iv.make_mpf((ra, rb))

    def val(x):
        return Q(x[0]) * Q(2) ** x[1]

    def truth(nm, *xs):
        old, ctx.prec = ctx.prec, 640
        a = [M.arb(x) for x in xs]
        v = a[0].exp() if nm == "exp" else a[0].log() if nm == "log" else a[0].cos() if nm == "cos" else a[0].sin() if nm == "sin" else (a[0] / a[1]).atan()
        lo, hi = M._arb_frac(v)
        ctx.prec = old
        return lo, hi

    def misses(fun, nm, n):
        bad = 0
        for i in range(n):
            pos = nm == "log"
            a, b = sorted((pt(pos), pt(pos)), key=val) if i % 2 else (lambda x: (x, x))(pt(pos))
            args, pts = [mk(a, b)], [[a, b]]
            if nm == "atan2":
                c, d = sorted((pt(True), pt(True)), key=val) if i % 2 else (lambda x: (x, x))(pt(True))
                args.append(mk(c, d))
                pts.append([c, d])
            lo, hi = M._iv_frac(fun(*args))
            for xs in ([(x,) for x in pts[0]] if len(pts) == 1 else [(x, y) for x in pts[0] for y in pts[1]]):
                tl, th = truth(nm, *xs)
                bad += not (lo <= tl and th <= hi)
        return bad

    def inward(nm):
        bits = 2 ** -124

        def f(*a):
            v = raw[nm](*a)
            (lo, hi) = (iv.mpf(v.a), iv.mpf(v.b))
            return iv.mpf([(lo + bits).b, (hi - bits).a]) if bool(hi.b - lo.a > 4 * bits) else iv.mpf([(lo + bits).a, (lo + bits).b])
        return f
    rows = {}
    live = {nm: getattr(iv, nm) for nm in names}
    for nm in names:
        rows[f"iv {nm}, wide and points"] = dict(PASS=misses(live[nm], nm, 400) == 0 and M.IV_RAW[nm] == PRISTINE[nm])
    plants = {nm: inward(nm) for nm in names}
    rows["iv planted inward raw is caught un-hardened"] = dict(misses={nm: misses(plants[nm], nm, 100) for nm in names})
    rows["iv planted inward raw is caught un-hardened"]["PASS"] = all(v > 0 for v in rows["iv planted inward raw is caught un-hardened"]["misses"].values())
    for nm in names:
        setattr(iv, nm, plants[nm])
    M.harden_iv()
    rows["iv planted inward raw is covered once hardened"] = dict(misses={nm: misses(getattr(iv, nm), nm, 400) for nm in names})
    rows["iv planted inward raw is covered once hardened"]["PASS"] = all(v == 0 for v in rows["iv planted inward raw is covered once hardened"]["misses"].values())
    for nm in names:
        setattr(iv, nm, live[nm])
    return rows


def real_rows(M):
    rng = random.Random(5)
    E = M.EC()
    rows = {}
    bad = old_bad = 0
    for _ in range(2000):
        x = M.arb(M.arb((rng.getrandbits(200) | 1, -200)), M.arb((rng.getrandbits(60) | 1, -70 - rng.randint(0, 80))))
        up = M._arb_frac(x)[1]
        bad += Q(M.up_float(x)) < up
        old_bad += Q(float(x.mid()) + float(x.rad())) < up
    rows["up_float, balls of positive radius"] = dict(PASS=bad == 0 and old_bad > 0, naive_sum_misses=old_bad)
    poly, delta = E.capsule_polygon()
    real = E.capsule_polygon
    wind = E.lasso_boxes()[3]
    E.capsule_polygon = lambda: (poly[::-1], delta)
    wrev = E.lasso_boxes()[3]
    E.capsule_polygon = real
    E.DELTA = "wide"
    wwide = E.lasso_boxes()[3]
    poly_w = E.capsule_polygon()[0]
    E.DELTA = ""
    rows["winding, the real lasso"] = dict(PASS=M.winding_ok(wind))
    rows["winding, the real lasso reversed, refused"] = dict(PASS=not M.winding_ok(wrev))
    rows["winding, the real lasso widened, accepted"] = dict(PASS=M.winding_ok(wwide) and poly_w != poly)
    return rows


if __name__ == "__main__":
    rows = sites()
    pristine()
    import _nve_c3_certify as REAL                           # hardens the pristine functions
    rows.update(real_rows(REAL))
    rows.update(iv_rows(REAL))
    for k, v in rows.items():
        print(("PASS " if v["PASS"] else "FAIL ") + k + " " + json.dumps({a: b for a, b in v.items() if a != "PASS"}), flush=True)
    sys.exit(0 if all(v["PASS"] for v in rows.values()) else 1)
