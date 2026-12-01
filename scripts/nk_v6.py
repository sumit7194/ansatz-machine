#!/usr/bin/env python3
"""Near-Kerr phase 0 (data/nve/route1_check/NEARKERR_P0_REGISTRATION.md): run the PRODUCTION's own route-(i) v6
`prove` / `verdict`, unchanged, for a stated segment, with only the walk's Taylor order V.NT (and, for control C3,
the Laurent order V.NW) set from the environment. Both are v2 module globals read at call time (v2's step and
laurent are the only users; v3-v6 never read them).

Every record is written under its own stamp, sha256(production CODE, this file's bytes, NT, NW)[:16], so no
production record is read or overwritten, and runs at different orders never share node records.
    NVE_SPIN R1_R0 R1_KC R1_HALF R1_FLOATS R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=140 NK_NW=190 \\
      .venv313/bin/python -I -u scripts/nk_v6.py prove|verdict|stamp
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_route1_segment_v6 as S6           # noqa: E402  (the production's code, unchanged; its CODE is computed here)

V, S5, S4 = S6.V, S6.S5, S6.S4
NT = int(os.environ.get("NK_NT", "70"))
NW = int(os.environ.get("NK_NW", "190"))
assert V.NT == 70 and V.NW == 190, f"phase 0: the production orders are NT 70, NW 190; found {V.NT}, {V.NW}"
PROD_CODE = S6.CODE
V.NT, V.NW = NT, NW
STAMP = hashlib.sha256(PROD_CODE.encode() + open(os.path.abspath(__file__), "rb").read()
                       + f"NT{NT}NW{NW}".encode()).hexdigest()[:16]
BASE = f"nk{V.TAG}{S5.KTAG}{S6.MTAG}_NT{NT}_NW{NW}_{STAMP}"
for mod in (S6, S5):
    mod.CODE, mod.BASE = STAMP, BASE
S4.CKFILE = os.path.join(V.OUTD, f"route1_seg_{BASE}_dqck.jsonl")
S5.ROWS = os.path.join(V.OUTD, f"route1_seg_{BASE}_rows.jsonl")
S5.MJSON = os.path.join(V.OUTD, f"route1_seg_M_{BASE}.json")
S5.LOG5 = V.LOG = os.path.join(V.OUTD, f"route1_seg_{BASE}.out")
S6.NODEF = os.path.join(V.OUTD, f"route1_seg_nodes_{BASE}.jsonl")
S6.VJSON = os.path.join(V.OUTD, f"route1_seg_verdict_{BASE}.json")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stamp":
        print(STAMP, BASE, PROD_CODE, V.NT, V.NW)
        sys.exit(0)
    S6.say(f"== nk_v6 (near-Kerr phase 0) == {V.SEG}; production code {PROD_CODE}; walk Taylor order NT {V.NT}, "
           f"Laurent order NW {V.NW}; stamp {STAMP}")
    dict(prove=S6.prove, verdict=S6.verdict)[mode]()
    assert V.NT == NT and V.NW == NW, "the orders changed during the run"
