#!/usr/bin/env python3
"""Near-Kerr phase 1 revert tests for amendment A9 (the Bridge's rule). Each new or changed A9 check is run against a
scratch copy of scripts/ with ONLY that one check reverted (each start / mid-run check separately), and must FAIL there
and PASS on the fix. Helpers and method as scripts/nk_p1_reverts.py and nk_p1_reverts_a8.py.

  V1 nk_floats: the code-changed check before the replace             (B10i nk_floats)
  V2 nk_v6p1 at exit: the whole code-changed branch (check and quarantine) (B10i nk_v6p1 at exit)
  V7 nk_v6p1 at exit: the quarantine (its check kept)                    (B10i nk_v6p1 at exit)
  V3 nk_gate: the check before each record write                         (B10i nk_gate)
  V5 nk_v6p1: the check at import                                        (B10h nk_v6p1 AT IMPORT)
  V6 nk_gate: the check at its start                                     (B10h nk_gate AT ITS START)
  V4 the driver: the pin re-checked at the end                           (B9(xii))
  V8 the pin compares the code, not HEAD                                 (B9(x): a data-only commit passes)
  V8b the pin refuses a later one-character code commit (the code comparison removed entirely)
  V9 the battery runner requires the registered commit as an argument    (a scratch copy of the runner)
  W1-W7 the lane runner (B12, tools/nk_lane.sh): TERM trap, stale refusal, read-only step, EXIT trap, the WHOLE group
        signalled, the worktree lock, the restore waiting for an empty group (A10)
  X1 / X1b the driver requires read-only code at its start / end; X2 `all` at its start; X3 the stamp-wide quarantine;
  X4 B10j finds a stage that leaves the process group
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
    shown("V2", "nk_v6p1 at exit: the whole code-changed branch (check and quarantine; V7 the quarantine alone)", pick(b10_fix(), "B10i nk_v6p1 at exit: the code changing"),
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
    rel = os.path.join("tools", "nk_p1_bat.sh")                       # A10: the runners live in tools/
    src = open(os.path.join(ROOT, rel)).read()
    a = src.index("if [[ -z $1 ]]; then echo \"REFUSE: no registered commit given")
    b = src.index("export NK_COMMIT=$1\n") + len("export NK_COMMIT=$1\n")
    pre = "export NK_COMMIT=${NK_COMMIT:-$(git rev-parse HEAD)}\n"
    out = {}
    for tag, text in (("fix", src), ("rev", src[:a] + pre + src[b:])):
        d = os.path.join(SCR, f"a9_v9_{tag}")
        os.makedirs(os.path.join(d, "data", "nve", "route1_check", "nk", "logs"), exist_ok=True)
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)
        rc, o = R.run(["zsh", p], dict(os.environ), d)
        out[tag] = (rc == 3 and "REFUSE: no registered commit" in o, f"rc {rc}")
    R.record("V9", "the battery runner refuses without the registered commit", out["fix"][0], not out["rev"][0],
             f"fix: {out['fix'][1]} | revert: {out['rev'][1]}")


def lane():
    """W1-W7: the lane runner's own checks (B12), each reverted alone in its text (tools/nk_lane.sh, A9 and A10)."""
    import nk_p1_batteries as B
    B.BD = os.path.join(SCR, "a9_lane")
    os.makedirs(B.BD, exist_ok=True)
    src = open(os.path.join(ROOT, "tools", "nk_lane.sh")).read()
    fix = {k: v[0] for k, v in B.lane_checks(src, "fix").items()}
    stale_blk = src[src.index("stale=$(find"):src.index('JOB=""\n')]
    lock_blk = src[src.index("if ! mkdir $LOCK"):src.index("stale=$(find")]
    cases = (("W1", "the TERM trap", "SIGTERM", [("trap 'on_sig 143' TERM\n", "")]),
             ("W2", "a stale read-only state refuses the start", "stale read-only", [(stale_blk, "")]),
             ("W3", "the code is read-only during the run", "read-only during", [("chmod -R a-w scripts tools\n", "")]),
             ("W4", "the EXIT trap restores the code after a normal end", "read-only during", [("trap restore EXIT\n", "")]),
             ("W5", "the WHOLE process group is signalled (A10)", "SIGTERM",
              [("kill -TERM -$JOB", "kill -TERM $JOB"), ("pgrep -g $JOB >/dev/null 2>&1", "kill -0 $JOB 2>/dev/null")]),
             ("W6", "the worktree lock refuses a second runner (A10)", "a second runner", [(lock_blk, "")]),
             ("W7", "the restore waits until the group is empty (A10)", "SIGTERM",
              [("restore() { stop_group; chmod", "restore() { chmod")]))
    for wid, what, key, reps in cases:
        t = src
        for old, new in reps:
            assert t.count(old) == 1, f"{wid}: revert text {old[:30]!r} not found exactly once"
            t = t.replace(old, new)
        rev = {k: v[0] for k, v in B.lane_checks(t, wid.lower()).items()}
        shown(wid, what, {k: v for k, v in fix.items() if key in k}, {k: v for k, v in rev.items() if key in k})


def readonly():
    """X1 (the driver at start and end), X2 (`all` at its start), X3 (the quarantine takes every stamp file), A10."""
    fix, _ = R.b9_lines(ROOT)
    st = between("nk_p1.py", "    ro = safe_start(lambda: CODEDEF.readonly_code(ROOT))", "    ch = safe_start(codehash)")
    rev, _ = R.b9_lines(R.tree("a10_x1", [("nk_p1.py", st, "")]))
    shown("X1", "the driver refuses writable code at its start", pick(fix, "B9(xiii) main refuses"),
          pick(rev, "B9(xiii) main refuses"))
    end = "    ro_ok = isinstance(ro_end, tuple) and ro_end[0] is True\n"
    rev, _ = R.b9_lines(R.tree("a10_x1b", [("nk_p1.py", end, "    ro_ok = True\n")]))
    shown("X1b", "the driver stops when the code becomes writable during the run",
          pick(fix, "B9(xiii) code made writable"), pick(rev, "B9(xiii) code made writable"))
    # X2: `all` with the pin stubbed (so only the read-only check stands in the way), in a writable scratch tree
    import signal
    blk = between("nk_p1_batteries.py", "    ro, rwhy = C.readonly_code(ROOT)", "    ch = K.codehash()")
    out = {}
    for tag, reps in (("fix", []), ("rev", [("nk_p1_batteries.py", blk, "")])):
        root = R.tree(f"a10_x2_{tag}", reps)
        os.remove(os.path.join(root, "data"))
        os.makedirs(os.path.join(root, "data", "nve", "route1_check", "nk"))
        os.makedirs(os.path.join(root, "tools"))
        bat = os.path.join(root, "data", "nve", "route1_check", "nk", "p1_batteries.json")
        snip = ("import sys; sys.argv = ['x']; sys.path.insert(0, 'scripts'); import nk_p1_code as C; "
                "C.pinned = lambda root, want: (True, 'stub'); import nk_p1_batteries as B; sys.exit(B.all_())")
        p = subprocess.Popen([R.PY313, "-I", "-u", "-c", snip], cwd=root, env=dict(os.environ),
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
        t0, started = time.time(), False
        while time.time() - t0 < 60 and p.poll() is None:
            if os.path.exists(bat):
                started = True
                break
            time.sleep(0.2)
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)
            p.wait()
        o = p.stdout.read() or ""
        out[tag] = (p.returncode == 3 and "not read-only" in o and not os.path.exists(bat),
                    started or os.path.exists(bat))
    R.record("X2", "a counting pass refuses writable code", out["fix"][0], out["rev"][1],
             f"fix refused {out['fix'][0]} | revert got past the check {out['rev'][1]}")
    # X3: the quarantine takes EVERY file with the stamp, not a hand list
    fixb = b10_fix()
    glob_rp = between("nk_v6p1.py", "def record_paths():", "\n\n\ndef exit_guard")
    hand = ('def record_paths():\n    """The records a prove / verdict of this process writes (read at call time)."""\n'
            '    return [S5.ROWS, S5.MJSON, S4.CKFILE, S6.NODEF, S6.VJSON]')
    rev = b10_rev("x3", [("nk_v6p1.py", glob_rp, hand)])
    shown("X3", "the quarantine takes every file carrying the stamp (not a hand list)",
          pick(fixb, "B10i nk_v6p1 at exit: the code changing"), pick(rev, "B10i nk_v6p1 at exit: the code changing"))


def session():
    """X4 (the Bridge, A10): B10j's static check. A stage file that leaves the process group (here nk_gate.py with a
    planted os.setsid call) must fail it; the real tree passes."""
    anchor = "import nk_p1_code as CODEDEF               # noqa: E402  (A4: the unhashed-code guard)\n"
    rev = b10_rev("x4", [("nk_gate.py", anchor, anchor + "_PLANTED = 'os.setsid'   # X4\n")])
    shown("X4", "the static check finds a stage that leaves the process group", pick(b10_fix(), "B10j"),
          pick(rev, "B10j"))


TESTS = (floats_end, v6p1_exit, gate_record, starts, driver, runner, lane, readonly, session)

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
