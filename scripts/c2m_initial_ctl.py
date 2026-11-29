#!/usr/bin/env python3
"""Addendum B2-3 controls: one C2-M cell's glue (`_nve_c2_capd.py drive`) must REFUSE by name, not crash.

  plant R_INF|START_NF        a planted non-finite radius / the named start AssertionError, on cell L0_0 of the
                              segment in the environment (the caller sets BOX, NVE_SPIN, R1_* as c2m_segment.sh does)
  replay <cell id> [<label>]  an actual cell (e.g. L0_11 or L0_21.2) of that segment, with the cover's own geometry
                              (cell_of / quadrants of _nve_c2m) and the cover's own environment (base_env)

PASS (exit 0): the drive record has rc 2, its `refused` holds one of the named refusal messages below, and the glue's
output has NO "Traceback". Anything else: FAIL (exit 3). Prints the record's `refused` and the output's last line.
The control runs outside the production trees; its files carry the cell id RPL_* or CTL_*, never a cover's.
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_c2m as M  # noqa: E402

NAMED = ("start: the d/dk start integrals are not finite", "initial set not finite/exact",
         "d2kc0 not finite at the base point", "d2kc0 refused at the base point")


def cell(cid):
    parts = cid.split(".")
    assert parts[0].startswith("L0_")
    c, h = M.cell_of(M.acb(M.KC) + M.SUBS[int(parts[0][3:])])
    for j in parts[1:]:
        c, h = M.quadrants(c, h)[int(j)]
    return c, h


def run(cid, tag, plant=""):
    c, h = cell(cid)
    env = M.base_env()
    env["C2_CELL"] = f"{M.me(c.real)} {M.me(c.imag)} {M.me(h)}"
    env["C2_CELL_ID"] = tag
    env["C2_RUN_ID"] = f"{M.CODE}|{tag}|{time.time_ns()}"
    if plant:
        env["C2_PLANT"] = plant
    path = os.path.join(M.OUTD, f"c2m_{M.BOX}_k5_o20_v2_tol1e-15{'_' + plant if plant else ''}_cell{tag}_drive.json")
    if os.path.exists(path):
        os.remove(path)
    p = subprocess.run([sys.executable, "-I", "-u", M.GLUE, "drive"], env=env, cwd=M.ROOT, capture_output=True,
                       text=True)
    out = p.stdout + p.stderr
    rec = json.load(open(path)) if os.path.exists(path) else None
    refused = (rec or {}).get("refused") or []
    named = any(any(n in r for n in NAMED) for r in refused)
    ok = rec is not None and rec.get("rc") == 2 and named and "Traceback" not in out
    last = out.strip().splitlines()[-1] if out.strip() else ""
    print(f"{'PASS' if ok else 'FAIL'} {tag}: cell {cid} rc {None if rec is None else rec.get('rc')}; refused {refused}; "
          f"Traceback in output: {'Traceback' in out}; last line: {last[:160]}", flush=True)
    return ok


def main():
    mode = sys.argv[1]
    if mode == "plant":
        ok = run("L0_0", f"CTL_{sys.argv[2]}", plant=sys.argv[2])
    elif mode == "replay":
        lab = sys.argv[3] if len(sys.argv) > 3 else "RPL"
        ok = run(sys.argv[2], f"{lab}_{sys.argv[2].replace('.', '_')}")
    else:
        raise SystemExit("usage: c2m_initial_ctl.py plant R_INF|START_NF | replay <cell id> [label]")
    return 0 if ok else 3


if __name__ == "__main__":
    sys.exit(main())
