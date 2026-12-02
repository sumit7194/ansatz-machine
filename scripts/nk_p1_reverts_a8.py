#!/usr/bin/env python3
"""Near-Kerr phase 1 revert tests for amendment A8 (the Bridge's rule: every new or changed check is shown to FAIL on
the pre-fix code and PASS on the fix). Same method and helpers as scripts/nk_p1_reverts.py (A7): a scratch copy of
scripts/ with ONLY that fix reverted, asserted to apply exactly once; the check runs on the real tree and on the
scratch tree. Nothing in the repo is written except the result file.

  R1  nk_floats refuses a lane file named for other code                    (B10h, floats)
  R11 the floats wrapper stamps each entry with its code's hash              (B10f)
  R6  B10g catches an in-place overwrite before the guard                    (B10g)
  R4  nk_v6p1 refuses a run hash that is not its own code's                  (B10h, nk_v6p1)
  R5  nk_gate refuses a run hash that is not its own code's (no record)      (one-node gate run)
  R2  the stage refuses a floats entry made by other code                     (B9(ixd))
  R3  R0 / spin compared as exact numbers                                    (B9(ixe))
  R12 another spin stops the lane                                            (B9(ixc))
  R7  the driver refuses an unpinned checkout                                (B9(x), main)
  R13 the pinned-checkout check itself                                       (B9(x), the function)
  R8  a refusal never overwrites the lane's outcome file                     (B9(xi))
  R9  ball_q's strict grammar, both modules                                  (B11 malformed forms)
  R10 a counting pass refuses an unpinned checkout                           (`all`)
    PY313=... PY314=... <.venv313 python> -I -u scripts/nk_p1_reverts_a8.py <scratch dir> <result json> [R1,R5,...]
"""
import json
import os
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_p1_reverts as R                    # noqa: E402  (its helpers: tree, run, record, b9_lines, props_malformed)

ROOT, SCR, OUT, E = R.ROOT, R.SCR, R.OUT, R.E
PY313, PY314 = R.PY313, R.PY314


def cur(f):
    return open(os.path.join(HERE, f)).read()


def between(f, start, end):
    """The exact text of file f from `start` up to (not including) the next `end` after it."""
    s = cur(f)
    assert s.count(start) == 1, f"{f}: start anchor occurs {s.count(start)} times"
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]


def b10_lines(root, scr_bd):
    """Run B10 (the battery function) in `root`, its record directory inside the scratch area."""
    probe = ("import sys, os; sys.argv = ['x']; sys.path.insert(0, 'scripts'); import nk_p1_batteries as B; "
             f"B.BD = {scr_bd!r}; os.makedirs(B.BD, exist_ok=True); B.b10()")
    rc, o = R.run([PY313, "-I", "-u", "-c", probe], dict(os.environ), root)
    return {ln.split(": PASS")[0].split(": FAIL")[0]: (": PASS  (" in ln) for ln in o.splitlines()
            if ln.startswith("B10") and (": PASS  (" in ln or ": FAIL  (" in ln)}


def pick(d, prefix):
    return {k: v for k, v in d.items() if k.startswith(prefix)}


def shown(rid, what, fix, rev):
    R.record(rid, what, bool(fix) and all(fix.values()), bool(rev) and not all(rev.values()),
             f"fix {list(fix.values())}; revert {list(rev.values())}")


def floats_and_v6p1():
    fix = b10_lines(ROOT, os.path.join(SCR, "a8_fix_bd"))
    # R1: the name-hash check at the wrapper's start
    blk = between("nk_floats.py", "    m = HASHED.search(name)", "    CODEDEF.require_codehash(")
    rev = b10_lines(R.tree("a8_r1", [("nk_floats.py", blk, "    own = CODEDEF.codehash()\n")]),
                    os.path.join(SCR, "a8_r1_bd"))
    shown("R1", "nk_floats refuses a lane file named for other code", pick(fix, "B10h nk_floats"),
          pick(rev, "B10h nk_floats"))
    # R11: the stamp
    stamp = between("nk_floats.py", "        for kc in sys.argv[1:]:", "        with open(part, \"w\") as fh:")
    rev = b10_lines(R.tree("a8_r11", [("nk_floats.py", stamp, "")]), os.path.join(SCR, "a8_r11_bd"))
    shown("R11", "the floats wrapper stamps each entry with its code's hash", pick(fix, "B10f"), pick(rev, "B10f"))
    # R6: an in-place overwrite (copyfile keeps the inode) before the guard
    guard = "    extra = CODEDEF.unhashed()                 # A6: the guard runs BEFORE the lane file is replaced\n"
    rev = b10_lines(R.tree("a8_r6", [("nk_floats.py", guard, "    shutil.copyfile(part, lane)\n" + guard)]),
                    os.path.join(SCR, "a8_r6_bd"))
    shown("R6", "B10g catches an in-place overwrite before the guard", pick(fix, "B10g"), pick(rev, "B10g"))
    # R4: nk_v6p1's two run-hash checks (import and exit)
    imp = between("nk_v6p1.py", "CODEDEF.require_codehash(\"nk_v6p1 (import)\")", "\n") + "\n"
    # the exit check, in A9+ code: the drift branch of exit_guard (A8 had a require_codehash line there)
    ext = between("nk_v6p1.py", "    want = os.environ.get(\"NK_CODEHASH\")\n    if want and CODEDEF.codehash() != want:",
                  "\n\n\nif __name__")
    rev = b10_lines(R.tree("a8_r4", [("nk_v6p1.py", imp, ""), ("nk_v6p1.py", ext, "")]), os.path.join(SCR, "a8_r4_bd"))
    shown("R4", "nk_v6p1 refuses a run hash that is not its own code's", pick(fix, "B10h nk_v6p1"),
          pick(rev, "B10h nk_v6p1"))


def gate_runhash():
    def one(root, tag):
        nodes = os.path.join(SCR, f"a8_r5_{tag}_nodes.jsonl")
        open(nodes, "w").write(next(l for l in open(R.S1_R140) if '|node0"' in l))
        outj = os.path.join(SCR, f"a8_r5_{tag}_gate.jsonl")
        if os.path.exists(outj):
            os.remove(outj)
        env = dict(os.environ, **R.GENV, R1_CODE="a8", NODES=nodes, OUTJ=outj, NK_CODEHASH="f" * 16,
                   FLOATS=os.path.join(E, "route1_floats_prod_3_10.json"))
        rc, o = R.run([PY314, "-I", "-u", "scripts/nk_gate.py"], env, root)
        n = sum(1 for l in open(outj) if l.strip()) if os.path.exists(outj) else 0
        return rc, n
    start = between("nk_gate.py", "    CODEDEF.require_codehash(\"nk_gate (start)\")", "\n") + "\n"
    write = between("nk_gate.py", "        CODEDEF.require_codehash(f\"nk_gate (before writing", "\n") + "\n"
    rcf, nf = one(ROOT, "fix")
    rcr, nr = one(R.tree("a8_r5", [("nk_gate.py", start, ""), ("nk_gate.py", write, "")]), "rev")
    # A9: the revert must have WRITTEN a record (a crash does not count as "fails on revert")
    R.record("R5", "nk_gate refuses a run hash that is not its own code's (no record)", rcf == 4 and nf == 0, nr >= 1,
             f"fix: rc {rcf}, records {nf} | revert: rc {rcr}, records {nr}")


def driver():
    fix, _ = R.b9_lines(ROOT)
    stamp_chk = between("nk_p1.py", "        if ent.get(\"nk_codehash\") != env[\"NK_CODEHASH\"]:",
                        "        if not ent[\"geometry_ok\"]:")
    pin_blk = between("nk_p1.py", "    pin = safe_start(lambda: CODEDEF.pinned(", "    ch = safe_start(codehash)")
    same_new = between("nk_p1.py", "        if not same_q(ent.get(\"R0\")", "\n")
    same_str = '        if str(ent.get("R0")) != env.get("R1_R0") or str(ent.get("spin")) != env.get("NVE_SPIN"):'
    same_nospin = '        if not same_q(ent.get("R0"), env.get("R1_R0")):'
    refuse_new = between("nk_p1.py", "    json.dump(dict(lane=LANE, refused=msg", "\n")
    refuse_old = '    json.dump(dict(lane=LANE, stopped=msg, reach=None, segments=[]), open(OUTCOME, "w"), indent=1)'
    pinned_body = between("nk_p1_code.py", "    if not want:\n        return False, \"no registered commit", "\n\n\ndef ")
    cases = [("R2", "the stage refuses a floats entry made by other code (its stamp)", "B9(ixd)",
              [("nk_p1.py", stamp_chk, "")]),
             ("R3", "R0 / spin compared as exact numbers (0.9 = 9/10)", "B9(ixe)", [("nk_p1.py", same_new, same_str)]),
             ("R12", "another spin stops the lane", "B9(ixc)", [("nk_p1.py", same_new, same_nospin)]),
             ("R7", "the driver refuses an unpinned checkout", "B9(x) main refuses",
              [("nk_p1.py", pin_blk, "    why = 'unchecked'\n")]),
             ("R13", "the pinned-checkout check itself", "B9(x) the pinned-checkout check",
              [("nk_p1_code.py", pinned_body, "    return True, 'always'")]),
             ("R8", "a refusal never overwrites the lane's outcome file", "B9(xi)",
              [("nk_p1.py", refuse_new, refuse_old)])]
    for rid, what, prefix, reverts in cases:
        rev, _ = R.b9_lines(R.tree(f"a8_{rid.lower()}", reverts))
        shown(rid, what, pick(fix, prefix), pick(rev, prefix))


def ballq():
    s = cur("nk_p1.py")
    i = s.index("    s0 = s\n", s.index("def ball_q(s):"))
    new = s[i:s.index("    return m - r, m + r\n", i)]
    old = ("    s0 = s\n"
           "    s = s.strip()\n"
           "    if s.startswith(\"[\") or s.endswith(\"]\"):                 # A6: both brackets or neither\n"
           "        if not (s.startswith(\"[\") and s.endswith(\"]\")):\n"
           "            raise ValueError(f\"malformed ball string {s0!r}\")\n"
           "        s = s[1:-1]\n"
           "    m, sep, r = (t.strip() for t in s.partition(\"+/-\"))\n"
           "    if (sep and not r) or (not sep and not m):\n"
           "        raise ValueError(f\"malformed ball string {s0!r}\")\n"
           "    m, r = Q(m) if m else Q(0), Q(r) if r else Q(0)\n"
           "    assert r >= 0, f\"negative radius in {s0!r}\"\n")
    fix = R.props_malformed(ROOT)
    rev = R.props_malformed(R.tree("a8_r9", [("nk_p1.py", new, old), ("nk_gate.py", new, old)]))
    R.record("R9", "B11: ball_q's strict grammar (both modules)", all(v is True for v in fix.values()),
             all(v is False for v in rev.values()),
             f"fix {fix}; revert {rev}")


def all_pinned():
    """`all` refuses an unpinned checkout before running anything. The scratch tree is not a git checkout, so the fix
    refuses at once; the revert (no check) starts running batteries and is stopped after 60 s. Its data/ is a real
    directory (eps linked read-only in use), so nothing it writes reaches the repo."""
    blk = between("nk_p1_batteries.py", "    ok, why = C.pinned(ROOT, os.environ.get(\"NK_COMMIT\"))", "    ch = K.codehash()")
    out = {}
    for tag, reverts in (("fix", []), ("rev", [("nk_p1_batteries.py", blk, "")])):
        root = R.tree(f"a8_r10_{tag}", reverts)
        os.remove(os.path.join(root, "data"))
        os.makedirs(os.path.join(root, "data", "nve", "route1_check", "nk"))
        eps = os.path.join(root, "data", "nve", "eps")            # A9: a REAL directory of per-file links, so a new
        os.makedirs(eps)                                          # file written there lands in the scratch tree
        for f in os.listdir(os.path.join(ROOT, "data", "nve", "eps")):
            os.symlink(os.path.join(ROOT, "data", "nve", "eps", f), os.path.join(eps, f))
        os.makedirs(os.path.join(root, "tools"), exist_ok=True)   # A10: `all` also needs read-only code, so the scratch
        for d in ("scripts", "tools"):                            # code is made read-only (restored below)
            for base, dirs, files in sorted(os.walk(os.path.join(root, d)), key=lambda t: -len(t[0])):
                for f in files:
                    os.chmod(os.path.join(base, f), 0o444)
                os.chmod(base, 0o555)
        bat = os.path.join(root, "data", "nve", "route1_check", "nk", "p1_batteries.json")
        p = subprocess.Popen([PY313, "-I", "-u", "scripts/nk_p1_batteries.py", "all"], cwd=root,
                             env=dict(os.environ, NK_COMMIT="0" * 40), stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, start_new_session=True)
        t0, o = time.time(), ""
        started = False
        while time.time() - t0 < 60 and p.poll() is None:      # A10: stopped as soon as `all` writes its "running"
            if os.path.exists(bat):                             # battery file, before any battery runs: the
                started = True                                  # evidence that it got past the pin check
                break
            time.sleep(0.2)
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGTERM)
            p.wait()
            o = (p.stdout.read() or "") + "\n(past the pin check: stopped before any battery)"
        else:
            o = p.stdout.read() or ""                           # (no non-blocking text reads: TextIOWrapper raises)
        started = started or os.path.exists(bat)
        for d in ("scripts", "tools"):
            for base, dirs, files in os.walk(os.path.join(root, d)):
                os.chmod(base, 0o755)
                for f in files:
                    os.chmod(os.path.join(base, f), 0o644)
        out[tag] = (p.returncode == 3 and "not pinned" in o and not started, started,
                    (o.strip().splitlines() or [""])[-1][:80])
    # the revert must have got PAST the pin check (its battery file written), not merely failed
    R.record("R10", "a counting pass refuses an unpinned checkout", out["fix"][0], out["rev"][1],
             f"fix: {out['fix'][2]} | revert: past the pin check {out['rev'][1]}; {out['rev'][2]}")


if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    t0 = time.time()
    only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
    for fn in (floats_and_v6p1, gate_runhash, driver, ballq, all_pinned):
        if only and fn.__name__ not in only:
            continue
        try:
            fn()
        except Exception as e:                    # noqa: BLE001
            R.record(fn.__name__, "harness error", False, False, f"{type(e).__name__}: {str(e)[:200]}")
    import nk_p1_code as C
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    res = dict(amendment="A8", code_commit=head, codehash=C.codehash(), all_ok=all(r["ok"] for r in R.RESULTS),
               results=R.RESULTS, sec=round(time.time() - t0), when=time.strftime("%F %T"))
    json.dump(res, open(OUT, "w"), indent=1)
    print(f"REVERT TESTS A8: {'ALL SHOWN' if res['all_ok'] else 'NOT ALL SHOWN'} "
          f"({sum(r['ok'] for r in R.RESULTS)}/{len(R.RESULTS)}); code {head}, hash {res['codehash']}", flush=True)
    sys.exit(0 if res["all_ok"] else 1)
