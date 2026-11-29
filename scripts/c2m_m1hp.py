#!/usr/bin/env python3
"""Addendum B2-4 (C2_B2FIX_REGISTRATION.md): control M1 at a RESOLVED reference precision.

The old M1 (_nve_c2m.py m1, unchanged) checks that each accepted cell's CAPD enclosures of F, tr M0, tr M1 CONTAIN an
independent Arb point value at the cell's centre. Near 30/7 the enclosures became narrower than the old reference ball
(Taylor order NT = 70), so containment could no longer be decided (E19). This file recomputes the SAME reference
(V.evaluate: the v2 walk with v7B's native step and FieldB, python-flint/Arb, ctx.prec 256) with only V.NT changed, and
adds the registered resolution rule, checked per cell:

    max over F, T0, T1 (re, im) of the point ball's radius  <=  (min over F, T0, T1 (re, im) of the enclosure radius) / 100

Modes (environment: the segment's own, as the runner sets it: BOX=P2 C2M_LABEL R1_KC R1_HALF NVE_SPIN R1_R0 R1_FLOATS
R1_RHOS R1_MODE R1_TOLMODE; plus M1HP_COVER = the saved cover json, M1HP_OUT = the output directory):
  grade   the new M1 at M1HP_NT (default 140) -> m1hp_<L>_nt<NT>[_<plant>].jsonl and .json, verdict
          ALARM (a disjoint pair) > FAIL (a reference not contained) > UNRESOLVED (the rule broken) > PASS
          M1HP_PLANT=shift:<cell>:<F|T0|T1> adds 10x that cell's enclosure radius of that quantity to the reference's
          real part (control (b) only; separate files; a planted verdict is labelled PLANTED)
  agree   control (a): per cell the OLD reference (NT 70) and the NEW one (NT 140). The old one's containment booleans
          must equal the original M1 record (M1HP_OLDM1 = c2m_<L>_M1.jsonl) and the new ball must lie inside the old ball
          for F, T0 and T1 -> m1hp_<L>_agree.jsonl and .json, verdict AGREE or STOP
SLICE=i/n splits the cells between processes (resumable). Reads the cover and old M1 files only; writes only in M1HP_OUT.
"""
import hashlib
import json
import os
import socket
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_c2m as M                          # noqa: E402  (setup only: the segment's environment, S6.REF, V)
from flint import acb, arb, ctx              # noqa: E402

V, S6 = M.V, M.S6
assert ctx.prec == 256, f"B2-4: ctx.prec must be 256, have {ctx.prec}"
assert V.step.__name__ == "step_native", "B2-4: the walk must use v7B's native step (it reads V.NT at call time)"
assert V.NT == 70, f"B2-4: the old reference order is 70, have {V.NT}"
QS = ("F", "T0", "T1")
MODE = sys.argv[1] if len(sys.argv) > 1 else "grade"
assert MODE in ("grade", "agree"), MODE
LABEL = M.LABEL
assert LABEL != M.BOX, "B2-4 grades production labels only (no step 0' samples)"
COVER = os.environ["M1HP_COVER"]
OUT = os.environ["M1HP_OUT"]
os.makedirs(OUT, exist_ok=True)
NT = int(os.environ.get("M1HP_NT", "140"))
PLANT = os.environ.get("M1HP_PLANT", "")
assert not (PLANT and MODE == "agree"), "no plants in the agreement control"
raw = open(COVER, "rb").read()
CSHA = hashlib.sha256(raw).hexdigest()
C = json.loads(raw)
assert C["stop"] is None and C["n_leaves"] > 0 and C["leaves"], "the cover was not accepted"
assert arb(C["k_c"]).overlaps(arb(M.KC)) and arb(C["half"]).overlaps(arb(M.HALF)), \
    "the cover's k_c/half disagree with this environment's R1_KC/R1_HALF"
sl = os.environ.get("SLICE", "0/1")
I0, NSL = (int(v) for v in sl.split("/"))


def f_(t):
    return arb(int(t.split()[0])) * arb(2) ** int(t.split()[1])


def centre_and_enc(cid):
    cell = C["cells"][cid]
    ex = cell["exact"]
    c = acb(f_(ex["re"]), f_(ex["im"]))
    k = acb(c.real.mid(), c.imag.mid())                       # as the old M1: the exact centre
    enc = {q: acb(arb(cell["rec"][q][0]), arb(cell["rec"][q][1])) for q in QS}
    return cell, k, enc


def ref(k, nt):
    V.NT = nt
    try:
        r = V.evaluate(k.real, k.imag, S6.REF)
    finally:
        V.NT = 70
    return {q: acb(arb(r[q][0]), arb(r[q][1])) for q in QS}, r["sec"], r["steps"]


def rmax(z):
    return max(arb(z.real.rad()), arb(z.imag.rad()))


def rmin(z):
    return min(arb(z.real.rad()), arb(z.imag.rad()))


def s(z):
    return [z.real.str(40, radius=True), z.imag.str(40, radius=True)]


def load(path):
    d = {}
    if os.path.exists(path):
        for ln in open(path):
            x = json.loads(ln)
            d[x["key"]] = x
    return d


def append(path, rec):
    with open(path, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


PROV = dict(cover=COVER, cover_sha256=CSHA, cover_code=C["code"], label=LABEL, host=socket.gethostname(),
            ctx_prec=ctx.prec, engine="V.evaluate (v2 walk, v7B step_native + FieldB), python-flint Arb")


def grade():
    tag = f"m1hp_{LABEL}_nt{NT}" + (f"_PLANT_{PLANT.replace(':', '_')}" if PLANT else "")
    path = os.path.join(OUT, tag + ".jsonl")
    pcell = pq = None
    if PLANT:
        kind, pcell, pq = PLANT.split(":")
        assert kind == "shift" and pcell in C["leaves"] and pq in QS, PLANT
    done = load(path)
    for idx, cid in enumerate(C["leaves"]):
        key = f"{CSHA}|{cid}|nt{NT}|{PLANT}"
        if idx % NSL != I0 or key in done:
            continue
        cell, k, enc = centre_and_enc(cid)
        vals, sec, steps = ref(k, NT)
        if cid == pcell:
            vals[pq] = vals[pq] + 10 * rmax(enc[pq])          # control (b): a shift of 10x the enclosure radius
        emin = min(rmin(enc[q]) for q in QS)
        pmax = max(rmax(vals[q]) for q in QS)
        rec = dict(key=key, cell=cid, nt=NT, plant=PLANT, sec=sec, steps=steps,
                   contained=[bool(enc[q].contains(vals[q])) for q in QS],
                   overlaps=[bool(enc[q].overlaps(vals[q])) for q in QS],
                   rule_ok=bool(pmax * 100 <= emin), point_rad_max=float(pmax), enc_rad_min=float(emin),
                   vals={q: s(vals[q]) for q in QS})
        append(path, rec)
        done[key] = rec
        print(f"M1HP {LABEL} {cid} nt {NT}: contained {rec['contained']} overlaps {rec['overlaps']} rule "
              f"{'ok' if rec['rule_ok'] else 'BROKEN'} (point {rec['point_rad_max']:.2e} vs enc/100 "
              f"{rec['enc_rad_min'] / 100:.2e}) [{sec} s]", flush=True)
    keys = {f"{CSHA}|{cid}|nt{NT}|{PLANT}" for cid in C["leaves"]}
    if not keys <= set(done):
        return
    recs = [done[k_] for k_ in sorted(keys)]
    disj = sorted(r["cell"] for r in recs if not all(r["overlaps"]))
    notc = sorted(r["cell"] for r in recs if not all(r["contained"]))
    unres = sorted(r["cell"] for r in recs if not r["rule_ok"])
    verdict = "ALARM" if disj else "FAIL" if notc else "UNRESOLVED" if unres else "PASS"
    out = dict(PROV, mode="grade", nt=NT, plant=PLANT, n_cells=len(recs), verdict=verdict, disjoint=disj,
               not_contained=notc, rule_broken=unres,
               worst_ratio=max(r["point_rad_max"] * 100 / r["enc_rad_min"] if r["enc_rad_min"] else float("inf")
                               for r in recs))
    json.dump(out, open(os.path.join(OUT, tag + ".json"), "w"), indent=1)
    print(f"M1HP {LABEL} nt {NT}{' PLANTED ' + PLANT if PLANT else ''}: {verdict} ({len(recs)} cells; disjoint "
          f"{disj}; not contained {notc}; rule broken {len(unres)}; worst point/(enc/100) {out['worst_ratio']:.2e})",
          flush=True)


def agree():
    tag = f"m1hp_{LABEL}_agree"
    path = os.path.join(OUT, tag + ".jsonl")
    old = {}
    for ln in open(os.environ["M1HP_OLDM1"]):
        x = json.loads(ln)
        if x["key"].startswith(C["code"] + "|") and x["key"].endswith("|centre"):
            old[x["cell"]] = x["contained"]
    assert set(old) == set(C["leaves"]), "the old M1 record does not cover this cover's leaves"
    done = load(path)
    for idx, cid in enumerate(C["leaves"]):
        key = f"{CSHA}|{cid}|agree"
        if idx % NSL != I0 or key in done:
            continue
        cell, k, enc = centre_and_enc(cid)
        v70, s70, _ = ref(k, 70)
        v140, s140, _ = ref(k, 140)
        rep = [bool(enc[q].contains(v70[q])) for q in QS]
        inside = [bool(v70[q].contains(v140[q])) for q in QS]
        rec = dict(key=key, cell=cid, old_record=old[cid], old_recomputed=rep, reproduced=rep == old[cid],
                   new_inside_old=inside, sec=[s70, s140], v70={q: s(v70[q]) for q in QS},
                   v140={q: s(v140[q]) for q in QS})
        append(path, rec)
        done[key] = rec
        print(f"M1HP agree {LABEL} {cid}: old reproduced {rec['reproduced']} ({rep}); new inside old {inside} "
              f"[{s70} + {s140} s]", flush=True)
    keys = {f"{CSHA}|{cid}|agree" for cid in C["leaves"]}
    if not keys <= set(done):
        return
    recs = [done[k_] for k_ in sorted(keys)]
    bad_rep = sorted(r["cell"] for r in recs if not r["reproduced"])
    bad_in = sorted(r["cell"] for r in recs if not all(r["new_inside_old"]))
    verdict = "AGREE" if not bad_rep and not bad_in else "STOP"
    out = dict(PROV, mode="agree", n_cells=len(recs), verdict=verdict, not_reproduced=bad_rep, new_outside_old=bad_in,
               old_m1=os.environ["M1HP_OLDM1"],
               old_m1_sha256=hashlib.sha256(open(os.environ["M1HP_OLDM1"], "rb").read()).hexdigest())
    json.dump(out, open(os.path.join(OUT, tag + ".json"), "w"), indent=1)
    print(f"M1HP agree {LABEL}: {verdict} ({len(recs)} cells; not reproduced {bad_rep}; new outside old {bad_in})",
          flush=True)


if __name__ == "__main__":
    t0 = time.time()
    (grade if MODE == "grade" else agree)()
    print(f"M1HP {MODE} {LABEL} slice {sl}: {time.time() - t0:.0f} s", flush=True)
