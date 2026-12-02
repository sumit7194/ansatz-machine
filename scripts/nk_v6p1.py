#!/usr/bin/env python3
"""Near-Kerr phase 1 (NEARKERR_P1_REGISTRATION.md): nk_v6 under phase 1's own stamp.

`nk_v6.py` (phase 0, unchanged) sets the production v6's walk orders V.NT / V.NW from NK_NT / NK_NW and writes every
record under stamp sha256(production CODE, nk_v6 bytes, NT, NW). Phase 1's S1 runs at the same orders as phase 0's
R140(S1), so under nk_v6 it would RESUME phase 0's records and overwrite phase 0's committed verdict file. This wrapper
imports nk_v6 (all of its setup, including the order asserts) and re-stamps every path with
    STAMP = sha256(nk_v6's STAMP, nk_p1_code.codehash())[:16],   BASE = "nkp1..._NT{NT}_NW{NW}_{STAMP}",
(A4: nk_p1_code.codehash covers every file phase 1 runs, this one included, and both interpreters' versions),
so phase 1 and phase 0 never share a record. Nothing else changes: the production's prove / verdict run unchanged.
    NVE_SPIN R1_R0 R1_KC R1_HALF R1_FLOATS R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel [R1_FULLCTL=1] NK_NT=140 NK_NW=250 \\
      .venv313/bin/python -I -u scripts/nk_v6p1.py prove|verdict|stamp
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_v6 as NK                            # noqa: E402  (sets V.NT, V.NW and phase 0's paths; asserts the orders)

V, S6, S5, S4 = NK.V, NK.S6, NK.S5, NK.S4
NT, NW, PROD_CODE = NK.NT, NK.NW, NK.PROD_CODE
import nk_p1_code as CODEDEF                  # noqa: E402  (A4: the one definition of the code that runs)
# A4: the stamp covers EVERY file the phase 1 processes run (the gate, the driver, the gate's engine, this file) and both
# interpreters' versions, not just production v6 + nk_v6 + this file, so a resume after any change refuses old records.
STAMP = hashlib.sha256(NK.STAMP.encode() + CODEDEF.codehash().encode()).hexdigest()[:16]
CODEDEF.require_codehash("nk_v6p1 (import)")  # A8: when the driver names the run's hash, this process must run that code
BASE = f"nkp1{V.TAG}{S5.KTAG}{S6.MTAG}_NT{NT}_NW{NW}_{STAMP}"
for mod in (S6, S5):
    mod.CODE, mod.BASE = STAMP, BASE
S4.CKFILE = os.path.join(V.OUTD, f"route1_seg_{BASE}_dqck.jsonl")
S5.ROWS = os.path.join(V.OUTD, f"route1_seg_{BASE}_rows.jsonl")
S5.MJSON = os.path.join(V.OUTD, f"route1_seg_M_{BASE}.json")
S5.LOG5 = V.LOG = os.path.join(V.OUTD, f"route1_seg_{BASE}.out")
S6.NODEF = os.path.join(V.OUTD, f"route1_seg_nodes_{BASE}.jsonl")
S6.VJSON = os.path.join(V.OUTD, f"route1_seg_verdict_{BASE}.json")

def record_paths():
    """A10: EVERY file in the records directory that carries this process's stamp (not a hand-made list: v5/v6 may
    write more than rows, proof JSON, dq checkpoint, nodes and verdict), except ones already quarantined."""
    import glob
    return sorted(p for p in glob.glob(os.path.join(V.OUTD, f"*{STAMP}*")) if not p.endswith(".codechanged"))


def exit_guard():
    """A4 / A8 / A9: at exit, if this process loaded a local module outside nk_p1_code.FILES, or its code no longer
    hashes to the run's (NK_CODEHASH), QUARANTINE the records it may have written (A9: they were written under the
    valid stamp, so a decided resume would otherwise reuse them), then exit 4."""
    extra = CODEDEF.unhashed()
    if extra:
        print(f"UNHASHED CODE: this run loaded {extra}, outside nk_p1_code.FILES; exit 4", flush=True)
        CODEDEF.quarantine(record_paths(), "unhashed code")
        os._exit(4)
    want = os.environ.get("NK_CODEHASH")
    if want and CODEDEF.codehash() != want:
        print(f"CODE MISMATCH in nk_v6p1 (exit): the code changed during the run (the run's hash {want}); exit 4",
              flush=True)
        CODEDEF.quarantine(record_paths(), "code changed during the run")
        os._exit(4)


if __name__ == "__main__":
    import atexit
    atexit.register(exit_guard)
    mode = sys.argv[1]
    if mode == "stamp":
        print(STAMP, BASE, PROD_CODE, V.NT, V.NW)
        sys.exit(0)
    S6.say(f"== nk_v6p1 (near-Kerr phase 1) == {V.SEG}; production code {PROD_CODE}; walk Taylor order NT {V.NT}, "
           f"Laurent order NW {V.NW}; stamp {STAMP}; full controls {os.environ.get('R1_FULLCTL') == '1'}")
    dict(prove=S6.prove, verdict=S6.verdict)[mode]()
    assert V.NT == NT and V.NW == NW, "the orders changed during the run"
