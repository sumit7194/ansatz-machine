#!/usr/bin/env python3
"""Near-Kerr phase 0, amendment A1 (NEARKERR_P0_REGISTRATION.md): the S1 engine-floor check.

The gate's own 50-digit engine (`_nve_spin_scan.LauA`), at three method settings, on every S1 R140 node record.
- base: Taylor order per step 50, step factor 0.35, Laurent target 50 digits, dps 50 (the gate as it ran).
- T1: 80, 0.25, 70 digits, dps 70.
- T2: 110, 0.20, 90 digits, dps 70.
Each value is compared with the node's R140 Arb ball (the target) and its R70 ball (the control), using the gate's
own `parse_ball` / `inside`. The settings are applied by wrapping (`_nve_lower.step`'s Taylor order, `evaluate`'s
step argument, and a `LauA.problem` override for the digit target); no production or gate file is edited.

The readings are fixed here exactly as registered:
  d1 = |T1 - base|, d2 = |T2 - T1|: the max over F, tr M0, tr M1 of |difference| / max(1, |value|).
  Control 1 (node 0, run first): d1 >= 1e-24 and d2 < d1, else UNRESOLVED and stop.
  Control 2: T2 inside every node's R70 ball (F, tr M0, tr M1), else NO READING.
  Per node at T2 against R140: INSIDE (all three inside); CONVERGED-OUTSIDE (some quantity outside, with d2 < d1 at
    the node, and that quantity's distance outside its ball > 10 x its absolute |T2 - T1|); else UNCONVERGED.
  Overall: ENCLOSURE-SUSPECT if any node is CONVERGED-OUTSIDE (stop and report at once); METHOD-FLOOR if both
    controls pass and every node is INSIDE; otherwise UNRESOLVED.
One fsynced jsonl line per node; a rerun skips nodes already done (same settings). No caps.
    NVE_SPIN=3/10 R1_R0=1.1492 R1_KC=3/1280 R1_HALF=1/1280 R1_CODE=x NODES=<R140 nodes> NODES70=<R70 nodes> \\
      FLOATS=<floats> OUTJ=<out jsonl> .venv/bin/python -I -u scripts/nk_engine_floor.py
"""
import json
import os
import sys
import time

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_spin_scan as S                 # noqa: E402  (the gate's engine; mp.dps 50 at import)
import _nve_lower as L                     # noqa: E402  (Walker / step: the walk's Taylor order KSER)
import _nve_lower_kc as KC                 # noqa: E402
import _nve_route1_engine_gate as G        # noqa: E402  (its own parse_ball / inside; main() is not run)

SET = {"base": (50, "0.35", 50, 50), "T1": (80, "0.25", 70, 70), "T2": (110, "0.20", 90, 70)}
ORDER = ("base", "T1", "T2")
NAMES = ("F", "T0", "T1")
_STEP = L.step
assert L.KSER == 50, f"the engine's registered Taylor order per step is 50; found {L.KSER}"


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
    K, st, D, dps = SET[name]
    mp.mp.dps = dps
    L.step = lambda pr, z0, h, Y, K_=None: _STEP(pr, z0, h, Y, K=K)
    try:
        kc, half = G.q(G.KCS), G.q(G.HALFS)
        lasso = [mp.mpc(mp.mpf(p[0]), mp.mpf(p[1])) for p in json.load(open(G.FLOATS))[G.KCS]["lasso"]]
        lau = S.LauA(mp.mpf(G.R0S)) if name == "base" else LauD(mp.mpf(G.R0S))
        lau.D = D
        k = mp.mpc(kc + half * mp.cos(mp.pi * j / n), 0)
        cur = S.kerr_points()
        for jj in range(1, 9):                       # walk the singular points from Kerr, as the gate does
            pr, outer, extras = lau.state(k * jj / 8, cur)
            cur = outer
        return lau.evaluate(pr, outer, extras, lasso, step=st)
    finally:
        L.step = _STEP


def rel(a, b):
    return max(abs(a[x] - b[x]) / max(1, abs(b[x])) for x in NAMES)


def outside_dist(val, enc):
    (rl, rh), (il, ih) = G.parse_ball(enc[0]), G.parse_ball(enc[1])
    dr = max(rl - mp.re(val), mp.re(val) - rh, 0)
    di = max(il - mp.im(val), mp.im(val) - ih, 0)
    return max(dr, di)


def main():
    rec140 = {r["key"]: r for r in map(json.loads, open(G.NODES)) if "|node" in r["key"]}
    rec70 = {r["key"]: r for r in map(json.loads, open(os.environ["NODES70"])) if "|node" in r["key"]}
    keys = sorted(rec140, key=lambda s: int(s.split("|node")[1]))
    assert len(keys) == 23 and set(keys) == set(rec70), "S1 has 23 node records in both R140 and R70"
    outj = G.OUTJ
    done = {}
    if os.path.exists(outj):
        for ln in open(outj):
            if ln.strip():
                r = json.loads(ln)
                assert r["settings"] == {k: list(v) for k, v in SET.items()}, "a record from other settings"
                done[r["key"]] = r
    print(f"== engine floor (A1) == spin {S.SPIN}, R0 {G.R0S}, segment k_c {G.KCS}, half {G.HALFS}; 23 nodes; "
          f"settings {SET}; {len(done)} done", flush=True)
    rows = []
    for key in keys:
        if key in done:
            rows.append(done[key])
            continue
        n = int(key.split("|n=")[1].split("|")[0])
        j = int(key.split("|node")[1])
        t0 = time.time()
        v = {nm: engine(nm, j, n) for nm in ORDER}
        mp.mp.dps = 70
        d1, d2 = rel(v["T1"], v["base"]), rel(v["T2"], v["T1"])
        q = {}
        for x in NAMES:
            in140, _ = G.inside(v["T2"][x], rec140[key][x])
            in70, _ = G.inside(v["T2"][x], rec70[key][x])
            base140, _ = G.inside(v["base"][x], rec140[key][x])
            q[x] = dict(in140=bool(in140), in70=bool(in70), base_in140=bool(base140),
                        out140=mp.nstr(outside_dist(v["T2"][x], rec140[key][x]), 4),
                        abs_d2=mp.nstr(abs(v["T2"][x] - v["T1"][x]), 4))
        if all(q[x]["in140"] for x in NAMES):
            cls = "INSIDE"
        elif any(not q[x]["in140"] and d2 < d1 and mp.mpf(q[x]["out140"]) > 10 * mp.mpf(q[x]["abs_d2"])
                 for x in NAMES):
            cls = "CONVERGED-OUTSIDE"
        else:
            cls = "UNCONVERGED"
        r = dict(key=key, settings={k: list(s) for k, s in SET.items()}, j=j, d1=mp.nstr(d1, 4), d2=mp.nstr(d2, 4),
                 cls=cls, q=q, sec=round(time.time() - t0, 1),
                 values={nm: {x: [mp.nstr(mp.re(v[nm][x]), 45), mp.nstr(mp.im(v[nm][x]), 45)] for x in NAMES}
                         for nm in ORDER})
        with open(outj, "a") as fh:
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        rows.append(r)
        print(f"  node{j}: d1 {r['d1']}, d2 {r['d2']}; T2 vs R140: {cls} "
              f"({', '.join(x + (' in' if q[x]['in140'] else ' OUT ' + q[x]['out140']) for x in NAMES)}); "
              f"T2 in R70: {all(q[x]['in70'] for x in NAMES)}; base in R140: "
              f"{all(q[x]['base_in140'] for x in NAMES)}; {r['sec']} s", flush=True)
        if j == 0:
            c1 = mp.mpf(r["d1"]) >= mp.mpf("1e-24") and mp.mpf(r["d2"]) < mp.mpf(r["d1"])
            print(f"  CONTROL 1 (node 0: d1 >= 1e-24 and d2 < d1): {'PASS' if c1 else 'FAIL'}", flush=True)
            if not c1:
                print("  READING: UNRESOLVED (the knobs do not reach the floor); no further runs", flush=True)
                return 3
        if cls == "CONVERGED-OUTSIDE":
            print(f"  ENCLOSURE-SUSPECT at {key}: STOP and report to the Bridge at once", flush=True)
            return 4
    c2 = all(all(r["q"][x]["in70"] for x in NAMES) for r in rows)
    cls = [r["cls"] for r in rows]
    print(f"  CONTROL 2 (T2 inside every R70 ball): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"  per node: INSIDE {cls.count('INSIDE')}, CONVERGED-OUTSIDE {cls.count('CONVERGED-OUTSIDE')}, "
          f"UNCONVERGED {cls.count('UNCONVERGED')}", flush=True)
    if not c2:
        reading = "NO READING"
    elif "CONVERGED-OUTSIDE" in cls:
        reading = "ENCLOSURE-SUSPECT"
    elif all(c == "INSIDE" for c in cls):
        reading = "METHOD-FLOOR"
    else:
        reading = "UNRESOLVED"
    print(f"  READING: {reading}", flush=True)
    return 0 if reading == "METHOD-FLOOR" else 5


if __name__ == "__main__":
    sys.exit(main())
