#!/usr/bin/env python3
"""Near-Kerr phase 1 gate (NEARKERR_P1_REGISTRATION.md §1, edits E1-E3): the two-implementation engine gate, with the
engine's floor MEASURED at every node.

The second implementation is the gate's own engine, `_nve_spin_scan.LauA` (mpmath), unchanged in code. It runs at
two method settings per node:
    T2: Taylor order per step 110, step factor 0.20, Laurent target 90 digits, dps 70
    T3: Taylor order per step 140, step factor 0.15, Laurent target 110 digits, dps 90
on the same loops as the production gate (the circle |z| = R0 and the lasso of k_c from the floats file, with the
singular points walked from Kerr). The settings are applied by wrapping (`_nve_lower.step`'s order, `evaluate`'s
step argument, a `LauA.problem` override for the digit target); no production or gate file is edited.

Per node (the readings, fixed as registered):
  READBACK: the settings read back from INSIDE the engine at run time must equal the requested ones, or exit 2:
      the set of Taylor orders K received by `_nve_lower.r_series`, the set of mp.dps values seen there, the step
      factor of every `_nve_lower.Walker` instance built, and the problem's Laurent order NW (against the order the
      digit target implies, recomputed here).
  change = max over F, tr M0, tr M1 (real and imaginary parts) of |T3 - T2|;
  minrad = the smallest real or imaginary half-width of the node's three balls (the gate's `parse_ball`).
  PASS              change * 100 <= minrad, and the T3 values lie inside all three balls (the gate's `inside`)
  ENGINE-UNRESOLVED change * 100 > minrad: no verdict for the segment; exit 6 at this node
  MISS              change * 100 <= minrad, but a T3 value lies outside its ball: exit 2 at this node
Exit 0 iff every node PASSES. One fsynced jsonl line per node, carrying the code (R1_CODE) and the settings; a rerun
skips nodes already done with the same code and settings, and refuses to continue past a recorded non-PASS.
Battery switches (B5, B8; never set in production): NKG_LOW=base replaces T2 by A1's base setting (50, 0.35, 50, 50);
NKG_SABOTAGE=keepK requests T3 but leaves the step's order at 50 (the read-back check must refuse it).
    NVE_SPIN R1_R0 R1_KC R1_HALF R1_CODE NODES FLOATS OUTJ <.venv python> -I -u scripts/nk_gate.py
"""
import json
import re
import os
import sys
import time

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_spin_scan as S                 # noqa: E402  (the gate's engine; mp.dps 50 at import)
import _nve_lower as L                     # noqa: E402
import _nve_lower_kc as KC                 # noqa: E402
import _nve_route1_engine_gate as G        # noqa: E402  (its q, paths and env; main() is not run)
import nk_p1_code as CODEDEF               # noqa: E402  (A4: the unhashed-code guard)
from fractions import Fraction as Q        # noqa: E402

SET = {"T2": (110, "0.20", 90, 70), "T3": (140, "0.15", 110, 90)}
if os.environ.get("NKG_LOW") == "base":
    SET["T2"] = (50, "0.35", 50, 50)
SABOTAGE = os.environ.get("NKG_SABOTAGE", "")
NAMES = ("F", "T0", "T1")
_STEP, _RSER, _WALKER = L.step, L.r_series, L.Walker
assert L.KSER == 50, f"the engine's registered default Taylor order per step is 50; found {L.KSER}"
SEEN = dict(K=set(), dps=set(), step=[])


def r_series_rec(pr, z0, K):
    SEEN["K"].add(K)
    SEEN["dps"].add(mp.mp.dps)
    return _RSER(pr, z0, K)


class WalkerRec(_WALKER):
    def __init__(self, pr, sing, STEP):
        super().__init__(pr, sing, STEP)
        SEEN["step"].append(self.STEP)


def need_nw(R0, k, D):
    """The Laurent order LauA's problem ends with for digit target D (recomputed here, independently of LauD)."""
    C, rho, NW = KC.c0_laurent_c(k)
    R = R0 - mp.mpf("0.05")
    return max(NW, int(D * mp.log(10) / mp.log(R / rho)) + 20)


class LauD(S.LauA):
    """LauA with the Laurent target D digits at R0 - 0.05 (LauA.problem hard-codes 50); otherwise identical."""
    D = 50

    def problem(self, k):
        C, rho, NW = KC.c0_laurent_c(k)
        R = self.R0 - mp.mpf("0.05")
        if not rho < R:
            raise RuntimeError(f"rho_c {rho} too close to R0 {self.R0}")
        need = int(self.D * mp.log(10) / mp.log(R / rho)) + 20
        pr = KC.ProblemC(KC.FK, k, S.E2)
        if need > pr.NW:
            pr.C, pr.rho, pr.NW = KC.c0_laurent_c(k, NW=need)
        return pr


def engine(name, j, n):
    """-> (values, read-back, requested) for node j of n at setting `name`."""
    K, st, D, dps = SET[name]
    Kstep = 50 if (SABOTAGE == "keepK" and name == "T3") else K
    mp.mp.dps = dps
    for x in SEEN.values():
        x.clear()
    L.step = lambda pr, z0, h, Y, K_=None: _STEP(pr, z0, h, Y, K=Kstep)
    L.r_series, L.Walker = r_series_rec, WalkerRec
    try:
        kc, half = G.q(G.KCS), G.q(G.HALFS)
        lasso = [mp.mpc(mp.mpf(p[0]), mp.mpf(p[1])) for p in json.load(open(G.FLOATS))[G.KCS]["lasso"]]
        lau = LauD(mp.mpf(G.R0S))
        lau.D = D
        k = mp.mpc(kc + half * mp.cos(mp.pi * j / n), 0)
        cur = S.kerr_points()
        for jj in range(1, 9):                       # walk the singular points from Kerr, as the gate does
            pr, outer, extras = lau.state(k * jj / 8, cur)
            cur = outer
        for x in SEEN.values():                      # read back the evaluation only (the walk above builds no Walker)
            x.clear()
        val = lau.evaluate(pr, outer, extras, lasso, step=st)
        rb = dict(K=sorted(SEEN["K"]), dps=sorted(SEEN["dps"]), step=sorted({mp.nstr(s, 6) for s in SEEN["step"]}),
                  NW=int(pr.NW), NW_expected=int(need_nw(mp.mpf(G.R0S), k, D)), D=lau.D)
    finally:
        L.step, L.r_series, L.Walker = _STEP, _RSER, _WALKER
    req = dict(K=[K], dps=[dps], step=[mp.nstr(mp.mpf(st), 6)], D=D)
    return val, rb, req


def readback_ok(rb, req):
    return (rb["K"] == req["K"] and rb["dps"] == req["dps"] and rb["step"] == req["step"] and rb["D"] == req["D"]
            and rb["NW"] == rb["NW_expected"])


_DEC = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_UDEC = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_BALL = re.compile(rf"^\[\s*(?P<m>{_DEC})?\s*(?:\+/-\s*(?P<r>{_UDEC}))?\s*\]$")
_POINT = re.compile(rf"^(?P<m>{_DEC})$")


def ball_q(s):
    """A decimal ball string -> exact (lo, hi) Fractions (A4; the same rule as nk_p1.ball_q, kept here so the gate
    imports no driver code). The production gate's parse_ball rounds to nearest at the working dps; at 90 digits that
    is about 1e-91 off, harmless against radii of 1e-29 or larger, but the decision is now exact."""
    s0 = s
    s = s.strip()
    # A8: a strict grammar. The only forms are "m", "[m]", "[m +/- r]" and "[+/- r]", with m a signed decimal and r an
    # UNSIGNED decimal ("1/3", "1_0", an unbracketed "m +/- r", an empty or signed radius are all refused)
    mm = _BALL.match(s) or _POINT.match(s)
    if not mm or (s.startswith("[") and not (mm.group("m") or mm.group("r"))):
        raise ValueError(f"malformed ball string {s0!r}")
    m, r = mm.group("m"), mm.groupdict().get("r")
    m, r = Q(m) if m else Q(0), Q(r) if r else Q(0)
    if r < 0:
        raise ValueError(f"negative radius in {s0!r}")
    return m - r, m + r


class NonFinite(ValueError):
    pass


def qf(x):
    """A finite mpf -> the exact Fraction it represents, WITH its sign; inf / nan raise NonFinite. Exact for the mpf as
    held (the engine's value is already rounded to the working precision; mp.mpf(x) re-rounds to the current one).
    (A5: A4 built this from mpf.man_exp, which drops the sign and maps inf / nan to 0; the A4 cold read's blocker.)
    _mpf_ = (sign, mantissa, exponent, bitcount); zero is (0, 0, 0, 0); inf / -inf / nan have mantissa 0 and a
    nonzero exponent code."""
    sign, man, exp, bc = mp.mpf(x)._mpf_
    if man == 0:
        if exp == 0 and bc == 0:
            return Q(0)
        raise NonFinite(f"non-finite value {x}")
    v = Q(man) * Q(2) ** exp if exp >= 0 else Q(man, 2 ** -exp)
    return -v if sign else v


def inside_exact(val, enc):
    (rl, rh), (il, ih) = ball_q(enc[0]), ball_q(enc[1])
    return rl <= qf(mp.re(val)) <= rh and il <= qf(mp.im(val)) <= ih


def halfwidths(enc):
    (rl, rh), (il, ih) = ball_q(enc[0]), ball_q(enc[1])
    return (rh - rl) / 2, (ih - il) / 2


def main():
    CODEDEF.require_codehash("nk_gate (start)")          # A8: this process runs the run's code, or exit 4
    recs = [r for r in map(json.loads, open(G.NODES)) if r.get("key", "").count("|node")]
    recs.sort(key=lambda r: int(r["key"].split("|node")[1]))
    assert recs, "no node records"
    code, outj = G.CODE, G.OUTJ
    settings = {k: list(v) for k, v in SET.items()}
    done = {}
    if os.path.exists(outj):
        raw = open(outj, "rb").read()               # A4: a torn last line (a power cut mid-write) is cut, as the
        cut = raw.rfind(b"\n") + 1                  # production gate does; complete lines are kept and checked
        if cut < len(raw):
            print(f"  torn last line in {outj} ({len(raw) - cut} bytes): truncated", flush=True)
            with open(outj, "r+b") as fh:
                fh.truncate(cut)
                fh.flush()
                os.fsync(fh.fileno())
        for ln in raw[:cut].decode().split("\n"):
            if ln.strip():
                r = json.loads(ln)
                assert r["code"] == code and r["settings"] == settings, \
                    f"gate record {r['key']} from other code or settings: refusing it"
                done[r["key"]] = r
    print(f"== nk gate == spin {S.SPIN}, R0 {G.R0S}; segment k_c {G.KCS}, half {G.HALFS}; {len(recs)} node records; "
          f"settings {settings}; sabotage {SABOTAGE or 'none'}; {len(done)} done", flush=True)
    npass = 0
    for r in recs:
        key = r["key"]
        if key in done:
            if done[key]["cls"] != "PASS":
                print(f"  REFUSE: a recorded {done[key]['cls']} at {key}", flush=True)
                return 6 if done[key]["cls"] == "ENGINE-UNRESOLVED" else 2
            npass += 1
            continue
        t0 = time.time()
        n = int(key.split("|n=")[1].split("|")[0])
        j = int(key.split("|node")[1])
        kr = G.q(G.KCS) + G.q(G.HALFS) * mp.cos(mp.pi * j / n)
        lo, hi = G.parse_ball(r["k"][0])
        assert abs(kr - (lo + hi) / 2) < mp.mpf("1e-12") * max(1, abs(kr)) and G.parse_ball(r["k"][1])[0] == 0, \
            f"key and stored k disagree at {key}"
        v2, rb2, rq2 = engine("T2", j, n)
        v3, rb3, rq3 = engine("T3", j, n)
        mp.mp.dps = 90
        rb_ok = readback_ok(rb2, rq2) and readback_ok(rb3, rq3)
        minrad = min(min(halfwidths(r[x])) for x in NAMES)                 # exact (A4)
        try:                                                                # exact, signed, finite (A5)
            q2 = {x: (qf(mp.re(v2[x])), qf(mp.im(v2[x]))) for x in NAMES}
            q3 = {x: (qf(mp.re(v3[x])), qf(mp.im(v3[x]))) for x in NAMES}
            qchange = max(abs(q3[x][i] - q2[x][i]) for x in NAMES for i in (0, 1))
            change = mp.mpf(qchange.numerator) / qchange.denominator
            inside = {x: bool(inside_exact(v3[x], r[x])) for x in NAMES}
            finite = True
        except NonFinite:
            change, qchange, inside, finite = mp.inf, None, {x: False for x in NAMES}, False
        if not rb_ok:
            cls = "READBACK-MISMATCH"
        elif not finite or qchange * 100 > minrad:
            cls = "ENGINE-UNRESOLVED"
        elif all(inside.values()):
            cls = "PASS"
        else:
            cls = "MISS"
        out = dict(key=key, code=code, settings=settings, k=mp.nstr(kr, 30), cls=cls, change=mp.nstr(change, 4),
                   minrad=mp.nstr(mp.mpf(minrad.numerator) / minrad.denominator, 4), inside_T3=inside, readback=dict(T2=rb2, T3=rb3),
                   requested=dict(T2=rq2, T3=rq3), sec=round(time.time() - t0, 1),
                   T3={x: [mp.nstr(mp.re(v3[x]), 60), mp.nstr(mp.im(v3[x]), 60)] for x in NAMES},
                   T2={x: [mp.nstr(mp.re(v2[x]), 60), mp.nstr(mp.im(v2[x]), 60)] for x in NAMES})
        if CODEDEF.unhashed():                    # A7: never write a record from a process running unhashed code
            print(f"  UNHASHED CODE before writing {key}: no record written", flush=True)
            return 2
        CODEDEF.require_codehash(f"nk_gate (before writing {key})")   # A8: nor from code changed during the run
        with open(outj, "a") as fh:
            fh.write(json.dumps(out) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        print(f"  node{j}: {cls}; |T3 - T2| {out['change']} vs smallest radius {out['minrad']}; T3 inside "
              f"{inside}; read-back T2 {rb2}, T3 {rb3}; {out['sec']} s", flush=True)
        if cls == "READBACK-MISMATCH":
            print(f"  READBACK REFUSED at {key}: requested T2 {rq2}, T3 {rq3}", flush=True)
            return 2
        if cls == "ENGINE-UNRESOLVED":
            print(f"  ENGINE-UNRESOLVED at {key}: no verdict for this segment", flush=True)
            return 6
        if cls == "MISS":
            print(f"  MISS at {key}: a converged engine value outside its enclosure (possible enclosure fault)", flush=True)
            return 2
        npass += 1
    if CODEDEF.unhashed():
        return 2                                  # reported (and enforced) at the __main__ exit, A5
    print(f"  NK GATE: {npass}/{len(recs)} nodes PASS", flush=True)
    return 0


if __name__ == "__main__":
    try:
        rc = main()
    except Exception:                             # noqa: BLE001  (A6: an exception also passes the guard below)
        import traceback
        traceback.print_exc()
        rc = 1
    extra = CODEDEF.unhashed()                    # A5: on EVERY exit path, not only after 23/23 PASS
    if extra:
        print(f"  UNHASHED CODE: the gate loaded {extra}, outside nk_p1_code.FILES; exit 2 (was {rc})", flush=True)
        rc = 2
    sys.exit(rc)
