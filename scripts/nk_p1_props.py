#!/usr/bin/env python3
"""Near-Kerr phase 1, battery B11 (amendment A5, the Bridge): a property test of EVERY exact parser / converter, against
an independent reference, on a few thousand random values. Random coverage would have caught A4's sign-dropping qf at
once; four hand-picked values did not.

Reference: Fraction(Decimal(s)) of the same decimal string s (the decimal module and Fraction, no mpmath, no flint).
Values: random sign, magnitude 1e-40 .. 1e40 (random significand length 1..40 digits), exact zero, "-0.0", "-0",
values straddling zero (|m| < r), and inf / -inf / nan, which every parser must refuse.

  driver  (PY313): nk_p1.ball_q on "[m +/- r]", "[m]", "[+/- r]", "m"; nk_p1.ball_contains against the reference
          interval test; nk_p1.node_id on random (n, j) keys; the batteries' qdec (the plant builder's Fraction ->
          decimal string) by round trip.
  gate    (PY314): nk_gate.qf on mp.mpf(s) at the gate's 90 digits: the SIGN must equal the reference's, zero must be
          exactly 0, and |qf - ref| <= 2^(1 - prec) |ref| (mpf rounds the decimal to prec bits); nk_gate.ball_q as the
          driver's; nk_gate.inside_exact on random complex values against the reference interval test.
  control (PY314): the same qf test run on A4's sign-dropping version must FAIL (the property test discriminates).
    <python> -I -u scripts/nk_p1_props.py driver|gate|control      (gate / control need the gate's environment)
"""
import os
import random
import sys
from decimal import Decimal
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
N = 4000
SEED = 20261202
RES = []


def check(name, ok, note=""):
    RES.append(bool(ok))
    print(f"{name}: {'PASS' if ok else 'FAIL'}  ({note})", flush=True)


def ref(s):
    return Q(Decimal(s))


def rnd_dec(R, lo=-40, hi=40):
    """A random decimal string: sign, 1..40 significant digits, exponent so the magnitude is in 1e-40 .. 1e40."""
    nd = R.randint(1, 40)
    digs = str(R.randint(1, 9)) + "".join(str(R.randint(0, 9)) for _ in range(nd - 1))
    e = R.randint(lo, hi) - (nd - 1)
    return ("-" if R.random() < 0.5 else "") + f"{digs}e{e}"


def specials():
    return ["0", "-0", "0.0", "-0.0", "0e5", "-0e-12"]


def nonfinite():
    return ["inf", "-inf", "nan", "Infinity", "-Infinity", "NaN"]


def ball_cases(R):
    out = []
    for _ in range(N):
        m = rnd_dec(R)
        if R.random() < 0.2:                                   # straddling zero: r > |m| (an exact decimal)
            r = str(abs(Decimal(m)) * R.randint(2, 9))
        else:
            r = f"{R.randint(1, 999)}e{R.randint(-60, 30)}"
        out.append((m, r))
    for z in specials():
        out.append((z, f"{R.randint(1, 999)}e{R.randint(-60, 30)}"))
    return out


def test_ball_q(tag, ball_q):
    R = random.Random(SEED)
    bad, n = [], 0
    for m, r in ball_cases(R):
        want = (ref(m) - ref(r), ref(m) + ref(r))
        for s, w in ((f"[{m} +/- {r}]", want), (f"[{m}]", (ref(m), ref(m))), (m, (ref(m), ref(m))),
                     (f"[+/- {r}]", (-ref(r), ref(r)))):
            n += 1
            if ball_q(s) != w:
                bad.append(s)
    check(f"B11 {tag}.ball_q equals Fraction(Decimal) endpoints on {n} strings (signs, 1e-40..1e40, zeros, straddling 0)",
          not bad, f"{len(bad)} mismatches; first {bad[:2]}")
    refused = []
    for s in nonfinite():
        for form in (f"[{s} +/- 1e-3]", s, f"[1 +/- {s}]"):
            try:
                ball_q(form)
                refused.append(False)
            except (ValueError, ArithmeticError, AssertionError):
                refused.append(True)
    check(f"B11 {tag}.ball_q refuses inf / nan in the midpoint or radius", all(refused), f"{sum(refused)}/{len(refused)}")
    refused = []                                               # A6: malformed brackets are refused, not parsed
    for form in ("[1.25 +/- 1e-30", "1.25 +/- 1e-30]", "[1.25", "1.25]", "[[1.25 +/- 1e-3]", "[1.25 +/- 1e-3]]",
                 "", "   ", "[]", "[ ]", "+/-", "[+/-]", "[1.25 +/- ]", "1.25 +/-",            # A7: the empty forms
                 "[1/3 +/- 1e-3]", "[1_0 +/- 1]", "1.25 +/- 1e-3", "[1.5 +/- -0]", "[1.5 +/- -1e-3]",
                 "[1.5 +/- +1e-3]", "1/3", "0x10", "[1e5e3 +/- 1]"):                         # A8: the strict grammar
        try:
            ball_q(form)
            refused.append(False)
        except (ValueError, ArithmeticError, AssertionError):
            refused.append(True)
    check(f"B11 {tag}.ball_q refuses malformed brackets", all(refused), f"{sum(refused)}/{len(refused)}")


def driver():
    import nk_p1 as K
    import nk_p1_batteries as B
    test_ball_q("nk_p1", K.ball_q)
    R = random.Random(SEED + 1)
    bad, n, nt = [], 0, 0
    for _ in range(N):                                         # containment against the reference interval test
        m1, m2 = rnd_dec(R, -10, 10), rnd_dec(R, -10, 10)
        if R.random() < 0.5:                                   # a nearby midpoint, so containment is often decided
            m2 = str(Decimal(m1) + Decimal(rnd_dec(R, -30, -12)))
        r1, r2 = f"{R.randint(1, 999)}e{R.randint(-30, -5)}", f"{R.randint(1, 999)}e{R.randint(-30, -5)}"
        a, b = f"[{m1} +/- {r1}]", f"[{m2} +/- {r2}]"
        want = ref(m1) - ref(r1) <= ref(m2) - ref(r2) and ref(m2) + ref(r2) <= ref(m1) + ref(r1)
        n += 1
        nt += want
        if K.ball_contains(a, b) != want:
            bad.append((a, b))
    check(f"B11 nk_p1.ball_contains equals the reference interval test on {n} pairs (both outcomes at least 10%)",
          not bad and 0.1 * n <= nt <= 0.9 * n, f"{len(bad)} mismatches; {nt} contained, {n - nt} not")
    bad = []
    for _ in range(N):
        nn = R.randint(1, 200)
        j = R.randint(0, nn)
        key = f"spin 9/10|k in [1/10240, 1/5120]|Fk2|n={nn}|node{j}"
        if K.node_id(key) != ("k in [1/10240, 1/5120]|Fk2", Q(j, nn)):
            bad.append(key)
    check(f"B11 nk_p1.node_id gives (prefix, j/n) exactly on {N} random keys", not bad, f"{bad[:2]}")
    bad = []
    for _ in range(N):
        x = ref(rnd_dec(R)) + ref(rnd_dec(R)) * Q(3, 2)        # plant midpoints: m + 1.5 r, exact decimals
        s = B.qdec(x)
        if ref(s) != x:
            bad.append(s)
    for z in specials():
        if ref(B.qdec(ref(z))) != 0:
            bad.append(z)
    check(f"B11 the plant builder's qdec round-trips exactly on {N} values and the zeros", not bad, f"{bad[:2]}")


def qf_test(tag, qf, NonFinite):
    import mpmath as mp
    mp.mp.dps = 90
    prec = mp.mp.prec
    R = random.Random(SEED + 2)
    bad, n = [], 0
    vals = [rnd_dec(R) for _ in range(N)] + specials()
    for s in vals:
        n += 1
        got, want = qf(mp.mpf(s)), ref(s)
        if want == 0:
            ok = got == 0
        else:
            ok = (got > 0) == (want > 0) and abs(got - want) <= abs(want) * Q(2) ** (1 - prec)
        if not ok:
            bad.append(s)
    check(f"B11 {tag}: sign equal to the reference, zero exact, |qf - ref| <= 2^(1-prec)|ref| on {n} values",
          not bad, f"{len(bad)} mismatches; first {bad[:2]}")
    ref_ok = []
    for v in (mp.inf, -mp.inf, mp.nan):
        try:
            qf(v)
            ref_ok.append(False)
        except NonFinite:
            ref_ok.append(True)
    check(f"B11 {tag} refuses inf, -inf and nan", all(ref_ok), str(ref_ok))
    return bad, ref_ok


def gate():
    import mpmath as mp
    import nk_gate as N_
    qf_test("nk_gate.qf", N_.qf, N_.NonFinite)
    test_ball_q("nk_gate", N_.ball_q)
    mp.mp.dps = 90
    R = random.Random(SEED + 3)
    bad, nt = [], 0
    for _ in range(N):
        mr, mi = rnd_dec(R, -10, 10), rnd_dec(R, -10, 10)
        rr, ri = f"{R.randint(1, 999)}e{R.randint(-30, -5)}", f"{R.randint(1, 999)}e{R.randint(-30, -5)}"
        enc = [f"[{mr} +/- {rr}]", f"[{mi} +/- {ri}]"]
        vr = Decimal(mr) + Decimal(rnd_dec(R, -32, -4)) if R.random() < 0.7 else -Decimal(mr)
        vi = Decimal(mi) + Decimal(rnd_dec(R, -32, -4)) if R.random() < 0.7 else -Decimal(mi)
        val = mp.mpc(mp.mpf(str(vr)), mp.mpf(str(vi)))
        # the reference on the value the gate actually holds (the mpf), converted independently via its decimal string
        xr, xi = ref(mp.nstr(mp.re(val), 700)), ref(mp.nstr(mp.im(val), 700))
        want = (ref(mr) - ref(rr) <= xr <= ref(mr) + ref(rr)) and (ref(mi) - ref(ri) <= xi <= ref(mi) + ref(ri))
        nt += want
        if N_.inside_exact(val, enc) != want:
            bad.append(enc)
    check(f"B11 nk_gate.inside_exact equals the reference interval test on {N} complex values (incl. mirrored signs; "
          "both outcomes at least 10%)", not bad and 0.1 * N <= nt <= 0.9 * N, f"{len(bad)} mismatches; {nt} inside")


def control():
    """A4's qf (from man_exp, sign dropped, inf / nan -> 0) must FAIL the same property test."""
    import mpmath as mp

    class NF(ValueError):
        pass

    def qf_a4(x):
        man, exp = mp.mpf(x).man_exp
        return Q(man) * Q(2) ** exp
    global RES
    saved, RES = RES, []
    bad, ref_ok = qf_test("A4's qf (control)", qf_a4, NF)
    RES = saved
    # A6: each subtest must fail ON ITS OWN, so neither can carry the control alone
    check("B11 control: A4's qf FAILS the value / sign subtest on its own (many mismatches)", len(bad) >= 100,
          f"{len(bad)} mismatches")
    check("B11 control: A4's qf FAILS the non-finite subtest on its own", not all(ref_ok), str(ref_ok))


if __name__ == "__main__":
    mode = sys.argv[1]
    dict(driver=driver, gate=gate, control=control)[mode]()
    print(f"b11 {mode} RESULT:", "PASS" if RES and all(RES) else "FAIL", f"({sum(RES)}/{len(RES)})")
    sys.exit(0 if RES and all(RES) else 1)
