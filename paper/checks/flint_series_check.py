#!/usr/bin/env python3
"""Does python-flint's acb_series, used as scripts/_nve_c3_certify.py uses it (ctx.cap, products, division, sqrt, exp,
integral, derivative, coeffs), give every coefficient it claims? Independent reference: exact Taylor coefficients by
mpmath contour means at 80 digits. Each ball must contain the reference. Control: a reference shifted by 1e-25 must be
flagged. Run with the certificate's interpreter (python-flint 0.9.0)."""
import sys
import mpmath as mp
from flint import acb, acb_series, arb, ctx
ctx.prec = 256
CAP = 32
mp.mp.dps = 80
zc = mp.mpc("1.2639", "0.31")


def ref(f, n, R, npts=512):
    zs = [zc + R * mp.expjpi(mp.mpf(2) * j / npts) for j in range(npts)]
    v = [f(z) for z in zs]
    return [mp.fsum(v[j] * mp.expjpi(-mp.mpf(2) * j * i / npts) for j in range(npts)) / npts / R ** i for i in range(n)]


def a(x):
    return acb(mp.nstr(x.real, 90), mp.nstr(x.imag, 90)) if isinstance(x, mp.mpc) else acb(mp.nstr(x, 90))


ctx.cap = CAP
t = acb_series([a(zc), 1])
A2 = arb(81) / 100
u2 = t * t / A2
ND = ((t * t) * (arb(16) / 25 - 1) + t * (2 - arb(64) / 25) + 2) * ((t - 2) * (t - 2) + A2)
sq = ND.sqrt()
isq = 1 / sq
U = isq.integral()
ctx.cap = CAP
U = acb_series(U.coeffs()[:CAP])
ep = (U * 2).exp()
phi = (21 * u2 * u2 - 18 * u2 + 1) / (10 * (3 * u2 - 1) * (3 * u2 - 1))
dsq = sq.derivative()
ND_f = lambda z: (z * z * (mp.mpf(16) / 25 - 1) + z * (2 - mp.mpf(64) / 25) + 2) * ((z - 2) ** 2 + mp.mpf(81) / 100)
s0 = mp.sqrt(ND_f(zc))
def sqf(z):                                             # the branch continued from zc (radius small)
    w = mp.sqrt(ND_f(z))
    return w if abs(w - s0) < abs(w + s0) else -w
R = mp.mpf("0.05")
rs = ref(sqf, CAP, R)
ris = ref(lambda z: 1 / sqf(z), CAP, R)
rU = [mp.mpf(0)] + [ris[n] / (n + 1) for n in range(CAP - 1)]
# exp(2U) by the ODE e' = 2 U' e on the reference coefficients
rep = [mp.mpc(1)]
for n in range(1, CAP):
    rep.append(mp.fsum(2 * j * rU[j] * rep[n - j] for j in range(1, n + 1)) / n)
phif = lambda z: (21 * (z * z / mp.mpf("0.81")) ** 2 - 18 * z * z / mp.mpf("0.81") + 1) / (10 * (3 * z * z / mp.mpf("0.81") - 1) ** 2)
rphi = ref(phif, CAP, R)
tests = dict(sqrt=(sq, rs, CAP), inverse=(isq, ris, CAP), integral=(U, rU, CAP), exp=(ep, rep, CAP), rational=(phi, rphi, CAP),
             derivative=(dsq, [(n + 1) * rs[n + 1] for n in range(CAP - 1)], CAP - 1))
bad = 0
sgn = 1 if abs(complex(sq.coeffs()[0].real.mid(), sq.coeffs()[0].imag.mid()) - complex(s0)) < 1e-9 else -1
tol = mp.mpf(10) ** -45                                  # the reference's own error (alias (R/Rsing)^512 and 80 digits)
for name, (s, r, n) in tests.items():
    c = s.coeffs()
    miss, far = 0, 0
    for i in range(n):
        ball = c[i] if i < len(c) else acb(0)
        rr = r[i] * (sgn if name in ("sqrt", "derivative") else 1)
        pad = acb(arb(0, 1), arb(0, 1)) * arb(str(tol)) * arb(mp.nstr(max(abs(rr), 1), 20)) * arb(str(1 / R ** 0))
        if not (ball + pad).overlaps(a(mp.mpc(rr))):
            miss += 1
    ball = c[5]
    flagged = not (ball + acb(arb(0, 1), arb(0, 1)) * arb(str(tol))).overlaps(a(mp.mpc(r[5] * (sgn if name in ("sqrt", "derivative") else 1))) + arb("1e-25"))
    print(f"{'PASS' if miss == 0 and flagged else 'FAIL'} {name}: {n} coefficients, {miss} outside; shifted reference flagged: {flagged}; len(coeffs) {len(c)}")
    bad += (miss != 0) or (not flagged)
sys.exit(1 if bad else 0)
