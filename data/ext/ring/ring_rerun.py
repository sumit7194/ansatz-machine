#!/usr/bin/env python3
"""The rerun on fresh parameters, as registered in RERUN_REGISTRATION.md; every function is ring_test.py's, unchanged."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ring_test as T
import sympy as sp
import mpmath as mp
R, x, y = sp.Rational, T.x, T.y
ok, V = True, {}
PAIRS = (("balanced", R(7, 43), R(301, 949)), ("unbalanced", R(9, 28), R(3, 4)))
pts = [(R(1, 2), R(-3, 2)), (R(-1, 3), R(-5, 4))]
for nm, nu, la in PAIRS:
    C = sp.sqrt(la*(la - nu)*(1 + la)/(1 - la))
    assert C.is_rational and (nm != "balanced" or la == 2*nu/(1 + nu**2)) and (nm != "unbalanced" or C == R(3, 2))
    g, co = T.ring(nu, la, C)
    ok &= T.check(f"{nm} ({nu}, {la}, {C}): Ricci-flat, 2 points", all(r == 0 for p in pts for r in T.ricci_at(g, co, p)))
    gp, cp = T.ring(nu, la, 2*C)
    ok &= T.check(f"{nm}: PLANT 2C refused by the Ricci check", any(r != 0 for r in T.ricci_at(gp, cp, pts[0])))
    F = lambda s: 1 + la*s
    bl = {}
    for E in (R(7, 5), R(9, 10)):
        for o, q in (("O1", 0), ("O2", R(2, 3))):
            b = T.build(g, co, 0, -1 - T.rho**2, E, q, 0)
            L = E**2*F(x)/(1 - la) - 1
            N = (1 - x)*(1 + nu*x)*L - (x + 1)*q**2
            qh = (1 - nu)/(2*(1 + x)*N)*(2*L/(x + 1) - E**2*la*F(x)/(1 - la)**2 + (x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x)))
            ok &= T.check(f"{nm} {o} E = {E}: builder's q equals the registered formula", sp.cancel(b["q"] - qh) == 0)
            bl[(o, E)] = b
        bl[("O3", E)] = T.build(g, co, 1, 1 - T.rho**2, E, 0, 0)
    E = R(7, 5)
    for o in ("O1", "O2"):
        w, e = T.d1(bl[(o, E)], bl[(o, E)]["q"], f"{nm} {o} E = 7/5")
        ok &= T.check(f"{nm} D1 {o} < 1e-12", w < mp.mpf("1e-12") and e < mp.mpf("1e-14"), mp.nstr(w, 4))
    L = E**2*F(x)/(1 - la) - 1
    q2 = sp.cancel(bl[("O1", E)]["q"] + (1 - nu)/(2*(1 + x)*(1 - x)*(1 + nu*x)*L)*(x + 1)**2*C**2*E**2/(2*(1 - la)*(1 - nu)*F(x)))
    w, e = T.d1(bl[("O1", E)], q2, f"{nm} PLANT 2C^2")
    ok &= T.check(f"{nm}: PLANT 2C^2 refused by D1 (> 1e-3)", w > mp.mpf("1e-3"), mp.nstr(w, 4))
    for (o, E_), b in bl.items():
        V[(nm, o, str(E_))] = T.group_test(f"{nm} {o} E = {E_}", T.nform(b["p"], b["q"], b["var"]), b["var"])[0]
want = {"O1": "SL2", "O2": "SL2", "O3": "ABELIAN"}
hits = {k: v == want[k[1]] for k, v in V.items()}
gates = all(c["gates_ok"] for c in T.REC["cases"].values())
contradict = any(v != "INDETERMINATE" and v != want[k[1]] for k, v in V.items())
d1bad = any((not o) and " D1 " in n for n, o, _ in T.REC["checks"])
verdict = "FAIL" if contradict or d1bad else ("PASS" if ok and gates and all(hits.values()) else "INDETERMINATE")
T.REC["verdict"] = verdict
T.REC["orbits"] = {" ".join(k): v for k, v in V.items()}
T.say("predictions hit:", sum(hits.values()), "of", len(hits))
T.say("VERDICT", verdict)
json.dump(T.REC, open(sys.argv[1], "w"), indent=1, default=str)
