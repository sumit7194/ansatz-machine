#!/usr/bin/env python3
"""Addendum B2-5 (C2_B2FIX_REGISTRATION.md): the C2-M verdict with v6's 8 ellipse samples at Taylor order 140.

_nve_c2m.py is imported AS IT IS (byte-identical at 993c9e6): its code hash is the COVER code, the one that made every
saved cover, and the two cover-code asserts are substituted to compare with it. Everything this file's verdict writes
is stamped CODE_B25 = sha256(cover code, this file's bytes)[:16] and named from it (proof file, node file, verdict
JSON, log), so no record can be mistaken for, or overwrite, a 993c9e6 one.

The v6 verdict source gets C2-M's two substitutions (via _nve_c2m.verdict_c2m) plus a THIRD, asserted to find its
text: the ellipse-sample lookup goes through ellipse_get, which evaluates at V.NT = 140 under the key suffix '|nt140'.
Nodes, held-out points, interpolation, conditions, gate B and M4's real check are untouched (order 70).

    C2M_PLANT = '' | M2F | M2T0 | M2T1 | M4 (as _nve_c2m.py) | ELL (B2-5 control ii: ellipse sample 0's F rescaled IN
                MEMORY to |F'| = M_F + 10 (M_F - |F|upper); the check must return False and the verdict ALARM)
    <the segment's env> .venv313/bin/python -I -u scripts/c2m_b25.py verdict | stamp
"""
import hashlib
import inspect
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_c2m as M                          # noqa: E402  (unchanged; its CODE is the cover code)
from flint import acb, arb                   # noqa: E402

V, S5, S6, S7, L = M.V, M.S5, M.S6, M.S7, M.L
COVER_CODE = M.CODE
PLANT = M.PLANT
assert PLANT in ("", "M2F", "M2T0", "M2T1", "M4", "ELL"), PLANT
NT_ELLIPSE = 140
assert V.NT == 70, f"B2-5: the nodes' order is 70, have {V.NT}"
assert V.step.__name__ == "step_native", "B2-5: the walk must use v7B's native step (it reads V.NT at call time)"
CODE_B25 = hashlib.sha256(COVER_CODE.encode() + open(os.path.abspath(__file__), "rb").read()).hexdigest()[:16]
BASE = f"c2m{V.TAG}{S5.KTAG}{S6.MTAG}_{CODE_B25}"
CODE_FILES = M.CODE_FILES + ("c2m_b25.py",)
M.CODE, M.BASE, M.CODE_FILES = CODE_B25, BASE, CODE_FILES          # the proof file and verdict carry CODE_B25
for mod in (S5, S6, S7, L):
    mod.CODE, mod.CODE_FILES, mod.BASE = CODE_B25, CODE_FILES, BASE
sfx = "_" + PLANT if PLANT else ""
S5.MJSON = os.path.join(V.OUTD, f"route1_seg_M_{BASE}{sfx}.json")
S5.LOG5 = V.LOG = os.path.join(V.OUTD, f"route1_seg_{BASE}.out")
S6.NODEF = os.path.join(V.OUTD, f"route1_seg_nodes_{BASE}.jsonl")
S6.VJSON = os.path.join(V.OUTD, f"route1_seg_verdict_{BASE}{sfx}.json")

# ------------------------------------------------------------------------------------------------ the cover-code asserts
# (run 1 at add20dc missed the third: cover_gate's per-cell nonce check; it failed closed, "not this code's run")
for fname, olds in (("make_proof", ['assert C["code"] == CODE and C["stop"] is None']),
                    ("cover_gate", ['assert C["code"] == CODE, "F2 gate: the cover was made by another code"',
                                    '.startswith(CODE + f"|{cid}|")'])):
    src = inspect.getsource(getattr(M, fname))
    for old in olds:
        assert src.count(old) == 1, f"B2-5: {fname} source changed: substitution refused"
        src = src.replace(old, old.replace("CODE", "COVER_CODE", 1) if old.startswith(".") else
                          old.replace('C["code"] == CODE', 'C["code"] == COVER_CODE'))
    assert src.count("COVER_CODE") == len(olds), f"B2-5: {fname}: substitution count"
    M.__dict__["COVER_CODE"] = COVER_CODE
    exec(compile(src, f"<{fname}, B2-5 cover code>", "exec"), M.__dict__)

# ------------------------------------------------------------------------------------------------ substitution (3)
_ELL_OLD = '''        v = get(done, f"{base}|ellipse{j}/8 rho={rho}", kre, kim)
'''
_ELL_NEW = '''        v = C2M_ELLIPSE(done, f"{base}|ellipse{j}/8 rho={rho}", kre, kim)   # B2-5 substitution (3): order 140
'''
PLANTED = dict(ell=0)


def ellipse_get(done, key, kre, kim):
    """the ellipse sample at Taylor order 140, under its own key; ELL plants sample 0's F above M_F (in memory)"""
    V.NT = NT_ELLIPSE
    try:
        v = S6.get(done, key + "|nt140", kre, kim)
    finally:
        V.NT = 70
    if PLANT == "ELL" and key.split("|")[-1].startswith("ellipse0/"):
        MF = arb(json.load(open(M.COVER))["M"][0])
        F = v[0]
        margin = MF - F.abs_upper()
        assert bool(margin > 0), "ELL plant: sample 0's F is not decided below M_F; the plant would prove nothing"
        Fm = acb(F.real.mid(), F.imag.mid())
        Fp = Fm * ((MF + 10 * margin) / Fm.abs_lower())
        assert bool(Fp.abs_lower() > MF), "ELL plant: the planted |F| is not above M_F"
        PLANTED["ell"] += 1
        M.say(f"  B2-5 control ELL: sample 0's F planted at |F'| = M_F + 10 x margin {float(margin):.2e} (in memory)")
        return (Fp, v[1], v[2])
    return v


def verdict_c2m_b25():
    """_nve_c2m.verdict_c2m's two substitutions (its own asserted texts) plus the third"""
    src = inspect.getsource(S6.verdict)
    assert src.count(M._F3_OLD) == 1 and src.count(M._INTERP_OLD) == 1 and src.count(_ELL_OLD) == 1, \
        "v6 verdict source changed: substitutions refused"
    src = (src.replace(M._F3_OLD, M._F3_NEW).replace(M._INTERP_OLD, M._INTERP_NEW).replace(_ELL_OLD, _ELL_NEW)
           .replace("def verdict():", "def _verdict_c2m():"))
    g = S6.__dict__
    g["C2M_COVER_GATE"], g["C2M_NODE_PRECISION"], g["C2M_ELLIPSE"] = M.cover_gate, M.node_precision, ellipse_get
    exec(compile(src, "<v6 verdict, C2-M + B2-5 substituted>", "exec"), g)
    return g["_verdict_c2m"]


M.verdict_c2m = verdict_c2m_b25


if __name__ == "__main__":
    if sys.argv[1] == "stamp":
        print(CODE_B25, BASE, COVER_CODE)
    elif sys.argv[1] == "verdict":
        M.say(f"B2-5 verdict: cover code {COVER_CODE}, verdict code {CODE_B25}, ellipse order {NT_ELLIPSE}"
              f"{', PLANT ' + PLANT if PLANT else ''}")
        M.verdict()
        if PLANT == "ELL":
            assert PLANTED["ell"] == 1, "ELL plant: sample 0 was not planted"
    else:
        raise SystemExit(f"unknown mode {sys.argv[1]}")
