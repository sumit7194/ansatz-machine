#!/usr/bin/env python3
"""Near-Kerr phase 1 revert tests (the Bridge, 2026-12-02, from A7 on): every new or changed battery check is shown to
FAIL on the pre-fix code and PASS on the fix. Four cold reads in a row each found a major in the previous fix's own
checks; the common root was a check never shown to fail on the code it is meant to catch.

Method: for each check, a scratch copy of scripts/ in which ONLY that fix is reverted (a literal string replacement
of the fix back to the pre-fix text, asserted to apply exactly once). The check runs on the real tree (must PASS) and on
the scratch tree (must FAIL). Nothing in the repo is written except the result file; scratch trees, records and lane
files live under the scratchpad directory given as the first argument.

  A7 checks covered:
    T1 B10g       the floats wrapper's guard runs before the lane replace (pre-fix: A5's replace-then-guard order)
    T2 B9(ix)a    the lane floats file name carries the code hash (pre-fix: the A4-A6 name)
    T3 B9(ix)b    a floats entry's R0 / spin must equal the run's (pre-fix: no check)
    T4 B11        ball_q refuses the empty forms, both modules (pre-fix: A6 ball_q)
    T5 gate       no node record is written by a process running unhashed code (pre-fix: write, then guard at the end)
    T6 driver     fail fast without a code hash (pre-fix: the chain runs under an error string)
    T7 B0 / B1    the B1 refusal counts only when existing records were found (pre-fix: any FAIL line, e.g. no stamp)
    PY313=... PY314=... <.venv313 python> -I -u scripts/nk_p1_reverts.py <scratch dir> <result json> [t1,t2_t3,...]
  T7 plants (and removes) a record under this code's stamp: never run it while a battery pass of the same code runs.
"""
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = os.path.join(ROOT, "data", "nve", "eps")
PY313, PY314 = os.environ["PY313"], os.environ["PY314"]
SCR = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
GENV = dict(NVE_SPIN="3/10", R1_R0="1.1492", R1_KC="3/1280", R1_HALF="1/1280")
S1_R140 = os.path.join(E, "route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT140_NW190_d1818de00eb5fb14.jsonl")
RESULTS = []


def run(cmd, env, cwd):
    p = subprocess.run(cmd, env=env, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def tree(name, reverts):
    """A scratch root with scripts/ copied and `reverts` [(file, fixed_text, prefix_text)] applied, each exactly once;
    data/ is a symlink to the real data (the checks below write only to paths they are given, inside SCR)."""
    root = os.path.join(SCR, name)
    shutil.rmtree(root, ignore_errors=True)
    shutil.copytree(HERE, os.path.join(root, "scripts"), ignore=shutil.ignore_patterns("__pycache__"))
    for base, dirs, files in os.walk(os.path.join(root, "scripts")):     # A10: the copies are edited, and a pass
        os.chmod(base, 0o755)                                             # runs with read-only code
        for f in files:
            os.chmod(os.path.join(base, f), 0o644)
    os.symlink(os.path.join(ROOT, "data"), os.path.join(root, "data"))
    for f, fixed, pre in reverts:
        p = os.path.join(root, "scripts", f)
        s = open(p).read()
        assert s.count(fixed) == 1, f"revert of {f} does not apply exactly once ({s.count(fixed)})"
        open(p, "w").write(s.replace(fixed, pre))
    return root


def record(tid, check, fix_ok, revert_failed, note):
    ok = bool(fix_ok) and bool(revert_failed)
    RESULTS.append(dict(test=tid, check=check, passes_on_fix=bool(fix_ok), fails_on_revert=bool(revert_failed),
                        ok=ok, note=note))
    print(f"{tid} {check}: fix {'PASS' if fix_ok else 'FAIL'}, revert {'FAILS' if revert_failed else 'PASSES'} -> "
          f"{'OK' if ok else 'NOT SHOWN'}  ({note})", flush=True)


# ------------------------------------------------------------------------------------------------------------ T1
NKF_FIX = '''    extra = CODEDEF.unhashed()                 # A6: the guard runs BEFORE the lane file is replaced
    if extra:
        print(f"UNHASHED CODE: the floats run loaded {extra}, outside nk_p1_code.FILES; the lane file is NOT "
              f"replaced; exit 4", flush=True)
        return 4
    if rc == 0:
        with open(part, "r+b") as fh:
            os.fsync(fh.fileno())
        os.replace(part, lane)
    return rc'''
NKF_PRE = '''    if rc == 0:
        with open(part, "r+b") as fh:
            os.fsync(fh.fileno())
        os.replace(part, lane)
    extra = CODEDEF.unhashed()
    if extra:
        print(f"UNHASHED CODE: the floats run loaded {extra}, outside nk_p1_code.FILES; exit 4", flush=True)
        return 4
    return rc'''


def b10g(root, tag):
    """B10g's three conditions, on the tree at `root`: rc 4 + UNHASHED, lane file bytes AND inode unchanged, .partial
    left in place."""
    lanef = os.path.join(SCR, f"t1_{tag}_lane.json")
    for f in (lanef, lanef + ".partial"):
        if os.path.exists(f):
            os.remove(f)
    # ABSOLUTE: data/ is a symlink in a scratch tree, so a relative path climbing out of it would resolve through the
    # real repo; every consumer joins R1_FLOATS with os.path.join, which keeps an absolute path as given
    env = dict(os.environ, **GENV, R1_FLOATS=lanef)
    rc, o = run([PY314, "-I", "-u", "scripts/nk_floats.py", "3/1280"], env, root)
    assert rc == 0 and os.path.exists(lanef), f"first floats run failed: rc {rc} {o[-200:]}"
    import hashlib
    h0, i0 = hashlib.sha256(open(lanef, "rb").read()).hexdigest(), os.stat(lanef).st_ino
    g = ("import sys, runpy; sys.path.insert(0, 'scripts'); import nk_p1_code as C; "
         "C.FILES = tuple(f for f in C.FILES if f != '_nve_lower_kc.py'); sys.argv = ['nk_floats.py', '3/1280']; "
         "runpy.run_path('scripts/nk_floats.py', run_name='__main__')")
    rc, o = run([PY314, "-I", "-u", "-c", g], env, root)
    h1, i1 = hashlib.sha256(open(lanef, "rb").read()).hexdigest(), os.stat(lanef).st_ino
    part = os.path.exists(lanef + ".partial")
    return (rc == 4 and "UNHASHED CODE" in o and h1 == h0 and i1 == i0 and part,
            f"rc {rc}; bytes same {h1 == h0}; inode same {i1 == i0}; partial left {part}")


def t1():
    fix_ok, fn = b10g(ROOT, "fix")
    rev = tree("t1", [("nk_floats.py", NKF_FIX, NKF_PRE)])
    rev_ok, rn = b10g(rev, "rev")
    record("T1", "B10g lane file not replaced on a guarded failure", fix_ok, not rev_ok, f"fix: {fn} | revert: {rn}")


# ------------------------------------------------------------------------------------------------------------ T2-T3
FN_FIX = '''    if "ch" not in _FLOATS_CH:
        _FLOATS_CH["ch"] = codehash()
    return f"nk_p1_floats_{P.TAGS}_{LANE}_{_FLOATS_CH['ch']}.json"'''
FN_PRE = '''    return f"nk_p1_floats_{P.TAGS}_{LANE}.json"'''
R0_FIX = '''        ent = json.load(open(fl))[kc]
        if str(ent.get("R0")) != env.get("R1_R0") or str(ent.get("spin")) != env.get("NVE_SPIN"):   # A7
            raise P.Stop(f"floats entry at k_c {kc} is for R0 {ent.get('R0')}, spin {ent.get('spin')}; this run has "
                         f"R0 {env.get('R1_R0')}, spin {env.get('NVE_SPIN')}")
        if not ent["geometry_ok"]:'''
R0_PRE = '''        ent = json.load(open(fl))[kc]
        if not ent["geometry_ok"]:'''


def b9_lines(root):
    rc, o = run([PY313, "-I", "-u", "scripts/nk_p1_b9.py"], dict(os.environ, NVE_SPIN="9/10"), root)
    return {ln.split(": PASS")[0].split(": FAIL")[0]: (": PASS  (" in ln) for ln in o.splitlines()
            if ln.startswith("B9(") and (": PASS  (" in ln or ": FAIL  (" in ln)}, o


def t2_t3():
    fix, _ = b9_lines(ROOT)
    a = "B9(ix) a lane floats file without the code hash in its name is ignored (all three k_c computed)"
    b = "B9(ix) a floats entry for another R0 stops the lane (rc 2, the R0 named)"
    r2, o2 = b9_lines(tree("t2", [("nk_p1.py", FN_FIX, FN_PRE)]))
    record("T2", "B9(ix)a lane file name carries the code hash", fix.get(a) is True, r2.get(a) is False,
           f"fix {fix.get(a)}; revert {r2.get(a)}")
    r3, o3 = b9_lines(tree("t3", [("nk_p1.py", R0_FIX, R0_PRE)]))
    record("T3", "B9(ix)b floats entry R0 / spin checked", fix.get(b) is True, r3.get(b) is False,
           f"fix {fix.get(b)}; revert {r3.get(b)}")


# ------------------------------------------------------------------------------------------------------------ T4
BQ_FIX = '''    m, sep, r = (t.strip() for t in s.partition("+/-"))
    # A7: the only forms are "m", "[m]", "[m +/- r]" and "[+/- r]"; an empty string, "[]", a "+/-" without a radius,
    # or nothing at all is refused (they used to read as exact points)
    if (sep and not r) or (not sep and not m):
        raise ValueError(f"malformed ball string {s0!r}")
    m, r = Q(m) if m else Q(0), Q(r) if r else Q(0)'''
BQ_PRE = '''    m, _, r = s.partition("+/-")
    m, r = Q(m.strip()) if m.strip() else Q(0), Q(r.strip()) if r.strip() else Q(0)'''


def props_malformed(root):
    out = {}
    for mode, py, env in (("driver", PY313, dict(os.environ)),
                          ("gate", PY314, dict(os.environ, **GENV, R1_CODE="x", NODES="x", FLOATS="x", OUTJ="x"))):
        rc, o = run([py, "-I", "-u", "scripts/nk_p1_props.py", mode], env, root)
        ln = next((l for l in o.splitlines() if "refuses malformed brackets" in l), "")
        completed = f"b11 {mode} RESULT:" in o           # A9: a crashed run is neither a pass nor a "fails on revert"
        out[mode] = (": PASS  (" in ln) if completed else None
    return out


def t4():
    fix = props_malformed(ROOT)
    rev = props_malformed(tree("t4", [("nk_p1.py", BQ_FIX, BQ_PRE), ("nk_gate.py", BQ_FIX, BQ_PRE)]))
    record("T4", "B11 ball_q refuses the empty forms (both modules)", all(v is True for v in fix.values()),
           all(v is False for v in rev.values()),
           f"fix {fix}; revert {rev}")


# ------------------------------------------------------------------------------------------------------------ T5
GW_FIX = '''        if CODEDEF.unhashed():                    # A7: never write a record from a process running unhashed code
            print(f"  UNHASHED CODE before writing {key}: no record written", flush=True)
            return 2
        with open(outj, "a") as fh:'''
GW_PRE = '''        with open(outj, "a") as fh:'''


def gate_unhashed(root, tag):
    nodes = os.path.join(SCR, f"t5_{tag}_nodes.jsonl")
    open(nodes, "w").write(next(l for l in open(S1_R140) if '|node0"' in l))
    outj = os.path.join(SCR, f"t5_{tag}_gate.jsonl")
    if os.path.exists(outj):
        os.remove(outj)
    g = ("import sys, runpy; sys.path.insert(0, 'scripts'); import nk_p1_code as C; "
         "C.FILES = tuple(f for f in C.FILES if f != '_nve_lower.py'); sys.argv = ['nk_gate.py']; "
         "runpy.run_path('scripts/nk_gate.py', run_name='__main__')")
    env = dict(os.environ, **GENV, R1_CODE="t5", NODES=nodes, OUTJ=outj,
               FLOATS=os.path.join(E, "route1_floats_prod_3_10.json"))
    rc, o = run([PY314, "-I", "-u", "-c", g], env, root)
    n = sum(1 for l in open(outj) if l.strip()) if os.path.exists(outj) else 0
    return rc == 2 and n == 0, f"rc {rc}; records written {n}"


def t5():
    fix_ok, fn = gate_unhashed(ROOT, "fix")
    rev_ok, rn = gate_unhashed(tree("t5", [("nk_gate.py", GW_FIX, GW_PRE)]), "rev")
    record("T5", "gate writes no record while running unhashed code", fix_ok, not rev_ok, f"fix: {fn} | revert: {rn}")


# ------------------------------------------------------------------------------------------------------------ T6
FF_FIX = '''    if str(ch).startswith("error:"):                            # A7: fail fast, never run a chain without a code hash
        P.say(f"REFUSE: the code hash cannot be computed ({ch}); nothing run")
        json.dump(dict(lane=LANE, stopped=f"no code hash: {ch}", reach=None, segments=[]), open(OUTCOME, "w"), indent=1)
        return 2
'''
FF_PRE = ''
FF_PROBE = '''
import sys, os, json, tempfile, shutil
sys.path.insert(0, "scripts")
import nk_p1_b9 as T
K = T.K
tmp = tempfile.mkdtemp(prefix="nk_t6_")
try:
    T.setup(tmp)
    import nk_p1_code as CD
    def boom(*a, **k):
        raise RuntimeError("no hash")
    CD.codehash = boom
    sim = T.Sim(tmp)
    try:
        rc = T.go(sim)
    except Exception as e:
        rc = "raised " + type(e).__name__
    print("T6", rc, len(sim.calls))
finally:
    shutil.rmtree(tmp)
'''


def failfast(root):
    rc, o = run([PY313, "-I", "-u", "-c", FF_PROBE], dict(os.environ, NVE_SPIN="9/10"), root)
    ln = next((l for l in o.splitlines() if l.startswith("T6 ")), "T6 ? ?")
    _, r, calls = ln.split(" ", 2)
    return r == "2" and calls == "0", f"rc {r}; stage calls {calls}"


def t6():
    fix_ok, fn = failfast(ROOT)
    rev_ok, rn = failfast(tree("t6", [("nk_p1.py", FF_FIX, FF_PRE)]))
    record("T6", "driver fails fast without a code hash (no stage runs)", fix_ok, not rev_ok, f"fix: {fn} | revert: {rn}")


# ------------------------------------------------------------------------------------------------------------ T7
def t7():
    """B0's B1-refusal predicate, A7 (existing records named) vs pre-A7 (any FAIL line), on two real b1() outputs: one
    where the stamp command fails (no records looked for) and one with a planted record of this code's stamp."""
    probe = ("import sys, os, tempfile; sys.argv = ['x']; sys.path.insert(0, 'scripts'); import nk_p1_batteries as B\n"
             "B.BD = tempfile.mkdtemp(prefix='nk_t7_'); mode = sys.argv_mode = os.environ['T7']\n"
             "if mode == 'nostamp':\n    real = B.run\n    B.run = lambda c, e: (1, '') if 'stamp' in c else real(c, e)\n"
             "    B.b1()\nelse:\n    rc, o = B.run([B.PY313, '-I', '-u', 'scripts/nk_v6p1.py', 'stamp'], B.env35())\n"
             "    f = os.path.join(B.E, 'route1_seg_' + o.split()[1] + '_t7probe.out'); open(f, 'w').write('x')\n"
             "    try:\n        B.b1()\n    finally:\n        os.remove(f)\n")
    lines = {}
    for mode in ("nostamp", "planted"):
        rc, o = run([PY313, "-I", "-u", "-c", probe], dict(os.environ, T7=mode), ROOT)
        lines[mode] = next((l for l in o.splitlines() if l.startswith("B1 no stage record")), "")

    def new(l):                                   # A7's predicate, as in nk_p1_batteries.all_
        return ": FAIL" in l and "existing [" in l and "existing []" not in l and "(no stamp)" not in l

    def old(l):                                   # the pre-A7 predicate
        return "B1 no stage record of this code exists before prove (a battery never resumes): FAIL" in l
    fix_ok = new(lines["planted"]) and not new(lines["nostamp"])
    rev_vacuous = old(lines["nostamp"])           # the old predicate counts a failed stamp as a refusal
    record("T7", "B0's B1 refusal requires existing records", fix_ok, rev_vacuous,
           f"new: planted {new(lines['planted'])}, no stamp {new(lines['nostamp'])}; old: no stamp {old(lines['nostamp'])}")


if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    t0 = time.time()
    only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None    # e.g. "t1,t2_t3": T7 plants a record of this
    for fn in (t1, t2_t3, t4, t6, t7, t5):                              # code's stamp, so it runs only when no
        if only and fn.__name__ not in only:                            # battery pass of the same code is running
            continue
        try:
            fn()
        except Exception as e:                    # noqa: BLE001
            record(fn.__name__.upper(), "harness error", False, False, f"{type(e).__name__}: {str(e)[:200]}")
    sys.path.insert(0, HERE)
    import nk_p1_code as C
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    res = dict(amendment="A7", code_commit=head, codehash=C.codehash(), all_ok=all(r["ok"] for r in RESULTS),
               results=RESULTS, sec=round(time.time() - t0), when=time.strftime("%F %T"))
    json.dump(res, open(OUT, "w"), indent=1)
    print(f"REVERT TESTS: {'ALL SHOWN' if res['all_ok'] else 'NOT ALL SHOWN'} "
          f"({sum(r['ok'] for r in RESULTS)}/{len(RESULTS)}); code {head}, hash {res['codehash']}", flush=True)
    sys.exit(0 if res["all_ok"] else 1)
