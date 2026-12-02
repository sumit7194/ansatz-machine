#!/usr/bin/env python3
"""Near-Kerr phase 1 revert tests for amendment A9 (the Bridge's rule). Each new or changed A9 check is run against a
scratch copy of scripts/ with ONLY that one check reverted (each start / mid-run check separately), and must FAIL there
and PASS on the fix. Helpers and method as scripts/nk_p1_reverts.py and nk_p1_reverts_a8.py.

  V1 nk_floats: the code-changed check before the replace             (B10i nk_floats)
  V2 nk_v6p1 at exit: the code-changed check (its quarantine kept)       (B10i nk_v6p1 at exit)
  V7 nk_v6p1 at exit: the quarantine (its check kept)                    (B10i nk_v6p1 at exit)
  V3 nk_gate: the check before each record write                         (B10i nk_gate)
  V5 nk_v6p1: the check at import                                        (B10h nk_v6p1 AT IMPORT)
  V6 nk_gate: the check at its start                                     (B10h nk_gate AT ITS START)
  V4 the driver: the pin re-checked at the end                           (B9(xii))
  V8 the pin compares the code, not HEAD                                 (B9(x): a data-only commit passes)
  V8b the pin refuses a later one-character code commit (the code comparison removed entirely)
  V9 the battery runner requires the registered commit as an argument    (a scratch copy of the runner)
  W1-W5 the lane runner (B12): TERM trap, stale refusal, read-only during the run, EXIT trap, signal forwarded
    PY313=... PY314=... <.venv313 python> -I -u scripts/nk_p1_reverts_a9.py <scratch dir> <result json> [names]
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_p1_reverts as R                    # noqa: E402
import nk_p1_reverts_a8 as A8                # noqa: E402  (between, b10_lines, pick, shown)

ROOT, SCR, OUT = R.ROOT, R.SCR, R.OUT
between, b10_lines, pick, shown = A8.between, A8.b10_lines, A8.pick, A8.shown
_B10 = {}


def b10_fix():
    if "fix" not in _B10:
        _B10["fix"] = b10_lines(ROOT, os.path.join(SCR, "a9_fix_bd"))
    return _B10["fix"]


def b10_rev(tag, reverts):
    return b10_lines(R.tree(f"a9_{tag}", reverts), os.path.join(SCR, f"a9_{tag}_bd"))


def floats_end():
    blk = between("nk_floats.py", "    if CODEDEF.codehash() != own:              # A8", "    if rc == 0:")
    rev = b10_rev("v1", [("nk_floats.py", blk, "")])
    shown("V1", "nk_floats stops the replace when the code changes during the run", pick(b10_fix(), "B10i nk_floats"),
          pick(rev, "B10i nk_floats"))


def v6p1_exit():
    chk = between("nk_v6p1.py", "    want = os.environ.get(\"NK_CODEHASH\")\n    if want and CODEDEF.codehash() != want:",
                  "\n\n\nif __name__")
    rev = b10_rev("v2", [("nk_v6p1.py", chk, "")])
    shown("V2", "nk_v6p1 at exit: the code-changed check", pick(b10_fix(), "B10i nk_v6p1 at exit: the code changing"),
          pick(rev, "B10i nk_v6p1 at exit: the code changing"))
    q = "        CODEDEF.quarantine(record_paths(), \"code changed during the run\")\n"
    rev = b10_rev("v7", [("nk_v6p1.py", q, "")])
    shown("V7", "nk_v6p1 at exit: the quarantine of the records", pick(b10_fix(), "B10i nk_v6p1 at exit: the code changing"),
          pick(rev, "B10i nk_v6p1 at exit: the code changing"))


def gate_record():
    w = between("nk_gate.py", "        CODEDEF.require_codehash(f\"nk_gate (before writing", "\n") + "\n"
    rev = b10_rev("v3", [("nk_gate.py", w, "")])
    shown("V3", "nk_gate: the check before each record write", pick(b10_fix(), "B10i nk_gate"),
          pick(rev, "B10i nk_gate"))


def starts():
    imp = between("nk_v6p1.py", "CODEDEF.require_codehash(\"nk_v6p1 (import)\")", "\n") + "\n"
    rev = b10_rev("v5", [("nk_v6p1.py", imp, "")])
    shown("V5", "nk_v6p1: the check at import (the exit check alone would fire later)", pick(b10_fix(), "B10h nk_v6p1"),
          pick(rev, "B10h nk_v6p1"))
    st = between("nk_gate.py", "    CODEDEF.require_codehash(\"nk_gate (start)\")", "\n") + "\n"
    rev = b10_rev("v6", [("nk_gate.py", st, "")])
    shown("V6", "nk_gate: the check at its start (the per-record check alone would fire later)",
          pick(b10_fix(), "B10h nk_gate"), pick(rev, "B10h nk_gate"))


def driver():
    fix, _ = R.b9_lines(ROOT)
    end = between("nk_p1.py", "    pin_end = safe0(lambda: CODEDEF.pinned(", "    if extra or ch_end != ch or not pin_ok:")
    rev, _ = R.b9_lines(R.tree("a9_v4", [("nk_p1.py", end, "    pin_ok = True\n"),
                                         ("nk_p1.py", "    if extra or ch_end != ch or not pin_ok:",
                                          "    pin_end = None\n    if extra or ch_end != ch or not pin_ok:")]))
    shown("V4", "the driver re-checks the pin at the end of the run", pick(fix, "B9(xii)"), pick(rev, "B9(xii)"))
    diff = between("nk_p1_code.py", "    if head != w.stdout.strip():", "    st = git(\"status\"")
    rev, _ = R.b9_lines(R.tree("a9_v8", [("nk_p1_code.py", diff, "    if head != w.stdout.strip():\n"
                                         "        return False, f\"HEAD {head[:12]} is not the registered commit {want}\"\n")]))
    shown("V8", "the pin compares the code, not HEAD (a data-only commit passes, a code commit is refused)",
          pick(fix, "B9(x) the pinned-checkout check"), pick(rev, "B9(x) the pinned-checkout check"))
    # V8b (the Bridge): the relaxation is exact. With the code comparison removed (HEAD may move freely), a later
    # commit changing one character of code (x = 1 -> x = 3 in B9(x)'s repository) must no longer be refused
    rev, _ = R.b9_lines(R.tree("a9_v8b", [("nk_p1_code.py", diff, "")]))
    shown("V8b", "the pin refuses a later commit changing one character of code",
          pick(fix, "B9(x) the pinned-checkout check"), pick(rev, "B9(x) the pinned-checkout check"))


def runner():
    rel = os.path.join("data", "nve", "route1_check", "nk", "nk_p1_bat.sh")
    src = open(os.path.join(ROOT, rel)).read()
    a = src.index("# A9: the registered commit is an ARGUMENT")
    b = src.index("export NK_COMMIT=$1\n") + len("export NK_COMMIT=$1\n")
    pre = "export NK_COMMIT=${NK_COMMIT:-$(git rev-parse HEAD)}\n"
    out = {}
    for tag, text in (("fix", src), ("rev", src[:a] + pre + src[b:])):
        d = os.path.join(SCR, f"a9_v9_{tag}")
        os.makedirs(os.path.join(d, "data", "nve", "route1_check", "nk", "logs"), exist_ok=True)
        p = os.path.join(d, rel)
        open(p, "w").write(text)
        rc, o = R.run(["zsh", p], dict(os.environ), d)
        out[tag] = (rc == 3 and "REFUSE: no registered commit" in o, f"rc {rc}")
    R.record("V9", "the battery runner refuses without the registered commit", out["fix"][0], not out["rev"][0],
             f"fix: {out['fix'][1]} | revert: {out['rev'][1]}")


def lane():
    """W1-W5: the lane runner's own checks (B12), each reverted alone in its text."""
    import nk_p1_batteries as B
    B.BD = os.path.join(SCR, "a9_lane")
    os.makedirs(B.BD, exist_ok=True)
    src = open(os.path.join(ROOT, "data", "nve", "route1_check", "nk", "nk_lane.sh")).read()
    fix = {k: v[0] for k, v in B.lane_checks(src, "fix").items()}
    stale_blk = src[src.index("stale=$(find"):src.index("JOB=\"\"\n")]
    fwd = "  [[ -n $JOB ]] && { kill -TERM $JOB 2>/dev/null; wait $JOB 2>/dev/null }\n"
    for wid, what, key, old, new in (
            ("W1", "the TERM trap restores the code", "SIGTERM", "trap 'on_sig TERM 143' TERM\n", ""),
            ("W2", "a stale read-only state refuses the start", "a stale", stale_blk, ""),
            ("W3", "the code is read-only during the run", "read-only during", "chmod -R a-w scripts tools\n", ""),
            ("W4", "the EXIT trap restores the code after a normal end", "read-only during", "trap restore EXIT\n", ""),
            ("W5", "a signal is forwarded to the job before the restore", "SIGTERM", fwd, "")):
        assert src.count(old) == 1, f"{wid}: revert text not found exactly once"
        rev = {k: v[0] for k, v in B.lane_checks(src.replace(old, new), wid.lower()).items()}
        f = {k: v for k, v in fix.items() if key in k}
        r = {k: v for k, v in rev.items() if key in k}
        shown(wid, what, f, r)


TESTS = (floats_end, v6p1_exit, gate_record, starts, driver, runner, lane)

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    t0 = time.time()
    only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
    for fn in TESTS:
        if only and fn.__name__ not in only:
            continue
        try:
            fn()
        except Exception as e:                    # noqa: BLE001
            R.record(fn.__name__, "harness error", False, False, f"{type(e).__name__}: {str(e)[:200]}")
    import nk_p1_code as C
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    res = dict(amendment="A9", code_commit=head, codehash=C.codehash(), all_ok=all(r["ok"] for r in R.RESULTS),
               results=R.RESULTS, sec=round(time.time() - t0), when=time.strftime("%F %T"))
    json.dump(res, open(OUT, "w"), indent=1)
    print(f"REVERT TESTS A9: {'ALL SHOWN' if res['all_ok'] else 'NOT ALL SHOWN'} "
          f"({sum(r['ok'] for r in R.RESULTS)}/{len(R.RESULTS)}); code {head}, hash {res['codehash']}", flush=True)
    sys.exit(0 if res["all_ok"] else 1)
