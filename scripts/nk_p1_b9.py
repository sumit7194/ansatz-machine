#!/usr/bin/env python3
"""Battery B9 (the Bridge, 2026-12-02; NEARKERR_P1_REGISTRATION.md amendment A2): a SIMULATED test of nk_p1's own top
level, with no real evaluation. Each case can fail.

What is simulated, and what is real:
  - The REAL code under test: nk_p1.main() (plan, chain call, batch rerun, outcome rule, reach, outcome file),
    nk_p1.NkStage.stage / rerun_verdict (including the gate exit-code mapping: 6 -> stop without split, 2 -> Stop),
    nk_p1.gate_all_pass, nk_p1.batteries_ok, and the production's chain() / record / load_state / say.
  - SIMULATED: NkStage.paths (temporary file names, no nk_v6p1 import) and the production's run() (no subprocess): the
    mock writes exactly the files the real stages would read (the floats entry, the proof JSON with a chosen row, the
    node file, the verdict JSON, the gate records) and returns the exit code the scenario asks for.
Cases, on a 3-segment plan [1/160, 1/80], [1/320, 1/160], [1/640, 1/320] (segment 1 = the top):
  (i)   all certify: reach = [1/640, 1/80]; all three CERTIFIED.
  (ii)  the gate exits 6 on segment 2: the chain stops WITHOUT splitting (no split record, no half segment run);
        reach = [1/160, 1/80]; segment 2 UNCONTROLLED with ENGINE-UNRESOLVED named; segment 3 never runs.
  (iii) the gate exits 2 on segment 2: main returns 2; the outcome file's `stopped` names the gate exit 2 (a MISS);
        the state's RUN record is "stopped"; no split; segment 3 never runs.
  (iv)  an interrupt during segment 2, then a resume: the final state (each record without its `sec`) and the outcome
        file are equal to an uninterrupted run's; the resume does not rerun segment 1's stages.
  (v)   a planted reach bug (main's `_plant_top_shift=1`: the plan's top taken one segment too low): the reach check
        of case (i) must FAIL on it (the battery passes iff the check notices the bug).
  A4 adds:
  (iv b-d) interrupts after the gate wrote its records (before the state record), before and after the full-controls
        verdict of segment 2: each resume equals the uninterrupted run, segment 1 not rerun.
  (vi)  two lanes each write only their own floats file (the production one's hash is unchanged; each lane file holds
        only its own k_c) and every stage ran against its lane's file; an NKG_LOW exported in the shell reaches no
        stage.
  (vii) with this file taken out of nk_p1_code.FILES, main stops with UNHASHED CODE (rc 2) and no reach.
  A6: lane floats files start EMPTY (no production seeding), so (vi) expects each lane file to hold only its own k_c.
  A5 adds: (vi) also requires the gate's FLOATS (which the gate reads; it ignores R1_FLOATS) to be the lane's file;
  A8: (ix c-e) another spin and an entry made by other code stop the lane, "0.9" for 9/10 does not; (x) the
        pinned-checkout check on a scratch git repository, and main refusing an unpinned checkout; (xi) fail-fast
        writes a .refused file and leaves the outcome file alone; the simulated entries carry the wrapper's stamp.
  A7: (ix) a lane floats file without the code hash in its name is ignored, and an entry for another R0 stops the
        lane; the simulated floats entries carry R0 and spin.
  (viii) the code hash differing at the end of the run from its start stops the lane (rc 2, CODE CHANGED, no reach).
    NVE_SPIN=9/10 PY313=... PY314=... <.venv313 python> -I -u scripts/nk_p1_b9.py
"""
import json
import os
import shutil
import sys
import tempfile
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("NVE_SPIN", "9/10")
os.environ["NK_LANE"] = "b9"
import nk_p1 as K                           # noqa: E402
CODE_PINNED = K.CODEDEF.pinned              # the real pinned check (setup() stubs it; case (x) tests this one)
CODE_READONLY = K.CODEDEF.readonly_code     # A10: the real read-only check (setup() stubs it; case (xiii))
P = K.P

RES = []
PLAN = "1/160:1/80,1/320:1/160,1/640:1/320"


def check(name, ok, note=""):
    ok = bool(ok)
    RES.append(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  ({note})", flush=True)


class Sim:
    """The scenario: gate exit codes and an interrupt, keyed by k_c; records every simulated command.
    interrupt = (k_c, stage, when): stage in floats / prove / verdict / verdict_full / gate; when "before" (the stage
    never ran) or "after" (its files are written, the driver has not yet recorded the outcome)."""
    def __init__(self, tmp, gate_rc=None, interrupt=None):
        self.tmp, self.gate_rc, self.interrupt, self.calls = tmp, gate_rc or {}, interrupt, []

    def files(self, kc):
        b = "sim_" + kc.replace("/", "o")
        return (f"nkp1sim_{b}_0123456789abcdef", os.path.join(self.tmp, b + "_M.json"),
                os.path.join(self.tmp, b + "_nodes.jsonl"), os.path.join(self.tmp, b + "_v.json"))

    def run(self, cmd, env, label):
        kc = env["R1_KC"]
        what = "gate" if cmd[-1].endswith("nk_gate.py") else "floats" if "floats" in cmd[-2] else cmd[-1]
        full = env.get("R1_FULLCTL") == "1"
        self.calls.append((kc, what, full, label.split(" ")[0], env.get("R1_FLOATS"),
                           sorted(k for k in env if k.startswith("NKG_")), env.get("FLOATS")))
        stage = "verdict_full" if (what == "verdict" and full and not label.startswith("batch")) else what
        if self.interrupt and self.interrupt[:2] == (kc, stage) and self.interrupt[2] == "before":
            raise KeyboardInterrupt("simulated interrupt")
        rc = self.do(kc, what, env, label)
        if self.interrupt and self.interrupt[:2] == (kc, stage) and self.interrupt[2] == "after":
            raise KeyboardInterrupt("simulated interrupt")
        return rc

    def do(self, kc, what, env, label):
        base, mjson, nodef, vjson = self.files(kc)
        if what == "floats":
            assert env["R1_FLOATS"] == K.floats_name(), f"floats run against {env['R1_FLOATS']}, not the lane's file"
            fl = K.floats_path()
            d = json.load(open(fl)) if os.path.exists(fl) else {}
            # A8: as the real floats script writes it (spin as str(Rational)), stamped as the wrapper stamps it
            d[kc] = dict(geometry_ok=True, R0=env["R1_R0"], spin=str(Q(env["NVE_SPIN"])), nk_codehash=env["NK_CODEHASH"])
            json.dump(d, open(fl, "w"))
        elif what == "prove":
            json.dump(dict(chosen=dict(n=4), rows=[]), open(mjson, "w"))
            open(nodef, "w").write("".join(json.dumps(dict(key=f"sim|k_c={kc}|n=4|node{j}")) + "\n" for j in range(5)))
        elif what == "verdict":
            if label.startswith("batch"):
                return 0                                      # the batch rerun: deterministic, writes the same bytes
            json.dump(dict(outcome="certified", abs_f_ge="0.0123", abs_F_ge="1e-9",
                           fullctl=env.get("R1_FULLCTL") == "1"), open(vjson, "w"))
        elif what == "gate":
            rc = self.gate_rc.get(kc, 0)
            rb = {t: dict(v, NW=200, NW_expected=200) for t, v in K.REG_READBACK.items()}
            open(env["OUTJ"], "w").write("".join(json.dumps(dict(key=f"sim|k_c={kc}|n=4|node{j}", cls="PASS",
                                                                 settings=K.REG_SET, readback=rb)) + "\n"
                                                 for j in range(5)) if rc == 0 else "")
            return rc
        return 0


class FakeStage(K.NkStage):
    def __init__(self, sim):
        self.sim = sim

    def paths(self, lo, hi, mode):
        return list(self.sim.files(str((lo + hi) / 2)))


def setup(tmp):
    """Point every path nk_p1 and the production write at a temporary directory; a battery file for this code."""
    K.OUTD = tmp
    P.STATE, P.LOG = os.path.join(tmp, "state.jsonl"), os.path.join(tmp, "lane.out")
    K.OUTCOME = os.path.join(tmp, "outcome.json")
    K.BATTERIES = os.path.join(tmp, "batteries.json")
    json.dump(dict(codehash=K.codehash(), all_pass=True), open(K.BATTERIES, "w"))
    K.R70 = {}                                                # nesting n/a in the simulation
    os.environ.update(NK_SEGS=PLAN, NK_EPS="1e-4", R1_R0="1.1")
    json.dump({"9/1": dict(geometry_ok=True)}, open(os.path.join(tmp, P.FLOATS), "w"))   # a stand-in production file
    K.CODEDEF.pinned = lambda root, want: (True, "pinned (simulated)")   # A8: the real check is case (x)
    K.CODEDEF.readonly_code = lambda root: (True, "read-only (simulated)")   # A10: the real check is case (xiii)


def go(sim, **kw):
    saved = P.run
    P.run = sim.run
    try:
        return K.main(S=FakeStage(sim), **kw)
    finally:
        P.run = saved


def state_wo_sec(tmp):
    """The state records without `sec`, with the run's temporary directory written as <tmp> (two runs in two
    directories must compare equal)."""
    return [json.loads(json.dumps({k: v for k, v in json.loads(l).items() if k != "sec"}).replace(tmp, "<tmp>"))
            for l in open(P.STATE) if l.strip()]


def by_seg(out):
    return {s["seg"]: s for s in out["segments"]}


def case(name, fn):
    tmp = tempfile.mkdtemp(prefix=f"nk_b9_{name}_")
    try:
        setup(tmp)
        fn(tmp)
    finally:
        shutil.rmtree(tmp)


def reach_ok(out, want):
    return out.get("reach") == want


def c1(tmp):
    sim = Sim(tmp)
    rc = go(sim)
    out = json.load(open(K.OUTCOME))
    segs = by_seg(out)
    check("B9(i) all certify: rc 0, reach [1/640, 1/80], all three CERTIFIED", rc == 0 and reach_ok(out, ["1/640", "1/80"])
          and len(segs) == 3 and all(s["outcome"] == "CERTIFIED" for s in segs.values()),
          f"rc {rc}; reach {out.get('reach')}; {[(k, s['outcome'], s['missing']) for k, s in segs.items()]}")
    full = [c for c in sim.calls if c[1] == "verdict" and c[2] and c[3] != "batch"]
    check("B9(i) full controls ran on every segment (stage verdicts, not the batch reruns)",
          sorted(c[0] for c in full) == ["3/1280", "3/320", "3/640"], f"full-controls stage verdicts at {sorted(c[0] for c in full)}")


def c2(tmp):
    sim = Sim(tmp, gate_rc={"3/640": 6})
    rc = go(sim)
    out = json.load(open(K.OUTCOME))
    segs = by_seg(out)
    st = [json.loads(l) for l in open(P.STATE) if l.strip()]
    s2 = segs.get("1/320..1/160", {})
    ran = {c[0] for c in sim.calls}
    check("B9(ii) gate exit 6 on segment 2: stop WITHOUT split, reach [1/160, 1/80], segment 2 UNCONTROLLED naming "
          "ENGINE-UNRESOLVED, segment 3 never runs",
          rc == 0 and reach_ok(out, ["1/160", "1/80"]) and not any(r.get("outcome") == "split" for r in st)
          and s2.get("outcome") == "UNCONTROLLED" and "ENGINE-UNRESOLVED" in (s2.get("reason") or "")
          and "3/1280" not in ran and not any(Q(k) not in (Q(3, 320), Q(3, 640)) for k in ran)
          and segs.get("1/160..1/80", {}).get("outcome") == "CERTIFIED",
          f"rc {rc}; reach {out.get('reach')}; seg 2 {s2.get('outcome')} {str(s2.get('reason'))[:60]}; k_c run {sorted(ran)}")


def c3(tmp):
    sim = Sim(tmp, gate_rc={"3/640": 2})
    rc = go(sim)
    out = json.load(open(K.OUTCOME))
    st = [json.loads(l) for l in open(P.STATE) if l.strip()]
    ran = {c[0] for c in sim.calls}
    run_rec = [r for r in st if r["seg"] == "RUN"]
    check("B9(iii) gate exit 2 on segment 2: STOP (rc 2) with the MISS named, RUN stopped, no split, segment 3 never runs",
          rc == 2 and "nk gate exited 2" in (out.get("stopped") or "") and "MISS" in out["stopped"]
          and run_rec and run_rec[-1]["outcome"] == "stopped" and not any(r.get("outcome") == "split" for r in st)
          and "3/1280" not in ran, f"rc {rc}; stopped {str(out.get('stopped'))[:90]}; k_c run {sorted(ran)}")


def interrupted_resume(tmp, name, interrupt, want_state, want_out):
    setup(tmp)
    try:
        go(Sim(tmp, interrupt=interrupt))
        interrupted = False
    except KeyboardInterrupt:
        interrupted = True
    sim2 = Sim(tmp)
    rc = go(sim2)
    got_state, got_out = state_wo_sec(tmp), json.load(open(K.OUTCOME))
    rerun1 = [c for c in sim2.calls if c[0] == "3/320" and c[3] != "batch"]
    check(f"B9(iv{name}) interrupt {interrupt[2]} {interrupt[1]} of segment 2, then resume: same state (without sec) and "
          "same outcome file as an uninterrupted run; segment 1's stages not rerun",
          interrupted and rc == 0 and got_state == want_state and got_out == want_out and not rerun1,
          f"interrupted {interrupted}; rc {rc}; state equal {got_state == want_state}; outcome equal {got_out == want_out}; "
          f"segment 1 stage calls on resume {len(rerun1)}")


def reference():
    ref = tempfile.mkdtemp(prefix="nk_b9_ref_")
    try:
        setup(ref)
        go(Sim(ref))
        return state_wo_sec(ref), json.load(open(K.OUTCOME))
    finally:
        shutil.rmtree(ref)


def c4bc(tmp):
    """A4 (finding 7): interrupts after the gate wrote its records but before the state record, and during the
    full-controls verdict."""
    want_state, want_out = reference()
    for name, intr in (("b", ("3/640", "gate", "after")), ("c", ("3/640", "verdict_full", "before")),
                       ("d", ("3/640", "verdict_full", "after"))):
        sub = tempfile.mkdtemp(prefix=f"nk_b9_iv{name}_")
        try:
            interrupted_resume(sub, name, intr, want_state, want_out)
        finally:
            shutil.rmtree(sub)


def c6(tmp):
    """A4 (findings 3 and 4): TWO lanes, each writing only its own floats file, never the production one; no NKG_ switch
    set in the shell reaches any stage, the gate included."""
    prod = os.path.join(tmp, P.FLOATS)
    h0 = P.sha(prod)
    os.environ["NKG_LOW"] = "base"
    try:
        sim = Sim(tmp)
        rc = go(sim)
        lane_a, name_a = json.load(open(K.floats_path())), K.floats_name()
        saved = K.LANE, P.STATE, P.LOG, K.OUTCOME
        K.LANE, P.STATE, P.LOG = "b9b", os.path.join(tmp, "state_b.jsonl"), os.path.join(tmp, "lane_b.out")
        K.OUTCOME = os.path.join(tmp, "outcome_b.json")
        os.environ["NK_SEGS"] = "1/1280:1/640"
        try:
            sim_b = Sim(tmp)
            rc_b = go(sim_b)
            lane_b, name_b = json.load(open(K.floats_path())), K.floats_name()
        finally:
            K.LANE, P.STATE, P.LOG, K.OUTCOME = saved
            os.environ["NK_SEGS"] = PLAN
    finally:
        del os.environ["NKG_LOW"]
    check("B9(vi) floats isolation, two lanes: the production floats file is unchanged; each lane's own file starts "
          "empty (A6) and holds only its own k_c; every stage ran against its lane's file",
          rc == 0 and rc_b == 0 and P.sha(prod) == h0 and name_a != name_b
          and set(lane_a) == {"3/320", "3/640", "3/1280"} and set(lane_b) == {"3/2560"}
          and all(c[4] == name_a for c in sim.calls) and all(c[4] == name_b for c in sim_b.calls)
          and all(c[6] == os.path.join(tmp, name_a) for c in sim.calls if c[1] == "gate")
          and all(c[6] == os.path.join(tmp, name_b) for c in sim_b.calls if c[1] == "gate")
          and any(c[1] == "gate" for c in sim.calls) and any(c[1] == "gate" for c in sim_b.calls),
          f"rc {rc}, {rc_b}; production unchanged {P.sha(prod) == h0}; lane a {sorted(lane_a)}; lane b {sorted(lane_b)}")
    sim.calls += sim_b.calls
    check("B9(vi) an NKG_LOW exported in the shell reaches no stage (the gate included)",
          all(not c[5] for c in sim.calls) and any(c[1] == "gate" for c in sim.calls),
          f"NKG_ keys seen: {sorted({k for c in sim.calls for k in c[5]})}")


def c7(tmp):
    """A4: the unhashed-code guard. With this test's own file taken out of the code definition, main must stop with
    UNHASHED CODE (rc 2) instead of writing a reach."""
    import nk_p1_code as CD
    saved = CD.FILES
    CD.FILES = tuple(f for f in saved if f != "nk_p1_b9.py")
    try:
        rc = go(Sim(tmp))
    finally:
        CD.FILES = saved
    out = json.load(open(K.OUTCOME))
    check("B9(vii) a loaded module outside the code definition stops the lane (rc 2, UNHASHED CODE, no reach)",
          rc == 2 and "UNHASHED CODE" in (out.get("stopped") or "") and out.get("reach") is None,
          f"rc {rc}; stopped {str(out.get('stopped'))[:80]}")


def c8(tmp):
    """A5: the code changing during a run (the hash differs at the end) stops the lane: rc 2, no reach."""
    import nk_p1_code as CD
    saved, n = CD.codehash, [0]

    def drifting(*a, **k):
        n[0] += 1
        return saved(*a, **k) if n[0] == 1 else "0123456789abcdef"
    CD.codehash = drifting
    try:
        rc = go(Sim(tmp))
    finally:
        CD.codehash = saved
    out = json.load(open(K.OUTCOME))
    check("B9(viii) the code hash changing during the run stops the lane (rc 2, CODE CHANGED, no reach)",
          rc == 2 and "CODE CHANGED" in (out.get("stopped") or "") and out.get("reach") is None,
          f"rc {rc}; stopped {str(out.get('stopped'))[:90]}")


def c9(tmp):
    """A7: (a) a lane floats file WITHOUT the code hash in its name (as A4-A6 wrote them) is ignored: every k_c is
    computed through the wrapper; (b) an entry under the current name whose R0 differs from the run's stops the lane."""
    old = os.path.join(tmp, f"nk_p1_floats_{P.TAGS}_{K.LANE}.json")
    json.dump({k: dict(geometry_ok=True, R0="1.1", spin="9/10") for k in ("3/320", "3/640", "3/1280")}, open(old, "w"))
    sim = Sim(tmp)
    rc = go(sim)
    computed = sorted(c[0] for c in sim.calls if c[1] == "floats")
    check("B9(ix) a lane floats file without the code hash in its name is ignored (all three k_c computed)",
          rc == 0 and computed == ["3/1280", "3/320", "3/640"], f"rc {rc}; floats computed for {computed}")
    tmp2 = tempfile.mkdtemp(prefix="nk_b9_ix_")
    try:
        setup(tmp2)
        ch = K.codehash()
        K._FLOATS_CH["ch"] = ch
        json.dump({"3/320": dict(geometry_ok=True, R0="9.9", spin="9/10", nk_codehash=ch)}, open(K.floats_path(), "w"))
        rc = go(Sim(tmp2))
        out = json.load(open(K.OUTCOME))
        check("B9(ix) a floats entry for another R0 stops the lane (rc 2, the R0 named)",
              rc == 2 and "is for R0 9.9" in (out.get("stopped") or ""), f"rc {rc}; {str(out.get('stopped'))[:90]}")
    finally:
        shutil.rmtree(tmp2)
    # A8: (c) another spin stops; (d) an entry made by other code (its stamp) stops; (e) the same spin written another
    # way ("0.9" for 9/10) is the same number and does NOT stop
    for nm, ent, want_rc, want in (("c", dict(R0="1.1", spin="1/2"), 2, "spin 1/2"),
                                   ("d", dict(R0="1.1", spin="9/10", nk_codehash="0" * 16), 2, "was made by code 0000"),
                                   ("e", dict(R0="1.10", spin="0.9"), 0, None)):
        tmp3 = tempfile.mkdtemp(prefix=f"nk_b9_ix{nm}_")
        try:
            setup(tmp3)
            ch = K.codehash()
            K._FLOATS_CH["ch"] = ch
            e = dict(geometry_ok=True, nk_codehash=ch)
            e.update(ent)
            json.dump({"3/320": e}, open(K.floats_path(), "w"))
            rc = go(Sim(tmp3))
            out = json.load(open(K.OUTCOME))
            ok = rc == want_rc and (want is None or want in (out.get("stopped") or "")) and (want is not None or
                                                                                            out.get("stopped") is None)
            check(f"B9(ix{nm}) floats entry {ent}: rc {want_rc}" + (f", stop naming '{want}'" if want else ", no stop"),
                  ok, f"rc {rc}; stopped {str(out.get('stopped'))[:90]}")
        finally:
            shutil.rmtree(tmp3)


def c10(tmp):
    """A8 (the Bridge): (x) the pinned-checkout check itself, on a scratch git repository, and main refusing when the
    checkout is not pinned (rc 2, a .refused file, no stage run, the lane's outcome file untouched)."""
    import subprocess
    import nk_p1_code as CD
    real = CODE_PINNED
    repo = os.path.join(tmp, "repo")
    os.makedirs(os.path.join(repo, "scripts"))
    os.makedirs(os.path.join(repo, "tools"))
    os.makedirs(os.path.join(repo, "data"))
    g = lambda *a: subprocess.run(["git", *a], cwd=repo, capture_output=True, text=True)
    open(os.path.join(repo, "scripts", "a.py"), "w").write("x = 1\n")
    open(os.path.join(repo, "tools", "t.sh"), "w").write("true\n")
    open(os.path.join(repo, "data", "d.txt"), "w").write("d\n")
    g("init", "-q")
    g("add", "-A")
    g("-c", "user.name=b9", "-c", "user.email=b9@example.invalid", "commit", "-q", "-m", "b9")
    head = g("rev-parse", "HEAD").stdout.strip()
    res = {"clean, at its commit": real(repo, head)[0] is True,
           "abbreviated commit": real(repo, head[:9])[0] is True}
    open(os.path.join(repo, "data", "d.txt"), "w").write("changed data\n")
    res["a data change is allowed"] = real(repo, head)[0] is True
    res["another commit is refused"] = real(repo, "0" * 40)[0] is False
    res["no commit given is refused"] = real(repo, None)[0] is False
    open(os.path.join(repo, "scripts", "a.py"), "w").write("x = 2\n")
    res["a modified script is refused"] = real(repo, head)[0] is False
    g("checkout", "--", "scripts/a.py")
    open(os.path.join(repo, "scripts", "new.py"), "w").write("y = 1\n")
    res["an untracked script is refused"] = real(repo, head)[0] is False
    os.remove(os.path.join(repo, "scripts", "new.py"))
    open(os.path.join(repo, "tools", "t.sh"), "w").write("false\n")
    res["a modified tool is refused"] = real(repo, head)[0] is False
    g("checkout", "--", "tools/t.sh")
    res["not a git checkout is refused"] = real(tmp, head)[0] is False
    # A9: HEAD may move by data-only commits (records committed next to a run); a code commit is refused
    g("add", "data/d.txt")
    g("-c", "user.name=b9", "-c", "user.email=b9@example.invalid", "commit", "-q", "-m", "data")
    res["a data-only commit after the pin passes"] = real(repo, head)[0] is True
    open(os.path.join(repo, "scripts", "a.py"), "w").write("x = 3\n")
    g("add", "scripts/a.py")
    g("-c", "user.name=b9", "-c", "user.email=b9@example.invalid", "commit", "-q", "-m", "code")
    res["a code commit after the pin is refused"] = real(repo, head)[0] is False
    check("B9(x) the pinned-checkout check: clean at its commit passes; another commit, no commit, a modified or "
          "untracked script, a modified tool, a non-checkout and a code commit are refused; data may change, and be "
          "committed",
          all(res.values()), str({k: v for k, v in res.items() if not v}) or "all as expected")
    K.CODEDEF.pinned = lambda root, want: (False, "simulated: not pinned")
    try:
        if os.path.exists(K.OUTCOME):
            os.remove(K.OUTCOME)
        sim = Sim(tmp)
        rc = go(sim)
    finally:
        K.CODEDEF.pinned = lambda root, want: (True, "pinned (simulated)")
    ref = json.load(open(K.OUTCOME + ".refused")) if os.path.exists(K.OUTCOME + ".refused") else {}
    check("B9(x) main refuses an unpinned checkout: rc 2, a .refused file naming it, no stage run, no outcome file",
          rc == 2 and "not pinned" in (ref.get("refused") or "") and not sim.calls and not os.path.exists(K.OUTCOME),
          f"rc {rc}; refused {str(ref.get('refused'))[:60]}; stage calls {len(sim.calls)}")


def c12(tmp):
    """A9: (xii) the checkout ceasing to be pinned DURING the run (pinned at the start, not at the end) stops the lane:
    rc 2, NOT PINNED AT THE END, no reach."""
    n = [0]

    def flip(root, want):
        n[0] += 1
        return (True, "pinned (simulated)") if n[0] == 1 else (False, "simulated: a code commit during the run")
    K.CODEDEF.pinned = flip
    try:
        rc = go(Sim(tmp))
    finally:
        K.CODEDEF.pinned = lambda root, want: (True, "pinned (simulated)")
    out = json.load(open(K.OUTCOME))
    check("B9(xii) the checkout unpinned during the run stops the lane (rc 2, NOT PINNED AT THE END, no reach)",
          rc == 2 and "NOT PINNED AT THE END" in (out.get("stopped") or "") and out.get("reach") is None,
          f"rc {rc}; stopped {str(out.get('stopped'))[:80]}")


def c13(tmp):
    """A10: (xiii) the read-only check on a scratch tree, and main refusing (rc 2, .refused, no stage run) when the code
    is writable at the start, and stopping (no reach) when it becomes writable during the run."""
    real = CODE_READONLY
    root = os.path.join(tmp, "ro")
    for d in ("scripts", "tools"):
        os.makedirs(os.path.join(root, d, "sub"))
        open(os.path.join(root, d, "f.py"), "w").write("x\n")
        open(os.path.join(root, d, "sub", "g.py"), "w").write("y\n")
    res = {"writable code is refused": real(root)[0] is False}
    for base, dirs, files in os.walk(root):
        for f in files:
            os.chmod(os.path.join(base, f), 0o444)
    res["read-only files in writable directories are refused"] = real(root)[0] is False
    for base, dirs, files in sorted(os.walk(root), key=lambda t: -len(t[0])):
        os.chmod(base, 0o555)
    res["all read-only passes"] = real(root)[0] is True
    os.chmod(os.path.join(root, "scripts", "sub"), 0o755)
    res["one writable subdirectory is refused"] = real(root)[0] is False
    for base, dirs, files in os.walk(root):
        os.chmod(base, 0o755)
        for f in files:
            os.chmod(os.path.join(base, f), 0o644)
    res["a missing tools/ is refused"] = real(os.path.join(tmp, "nowhere"))[0] is False
    check("B9(xiii) the read-only check: writable files or directories anywhere in scripts/ or tools/ are refused; "
          "all read-only passes", all(res.values()), str({k: v for k, v in res.items() if not v}) or "all as expected")
    K.CODEDEF.readonly_code = lambda root: (False, "simulated: writable code")
    try:
        if os.path.exists(K.OUTCOME):
            os.remove(K.OUTCOME)
        sim = Sim(tmp)
        rc = go(sim)
    finally:
        K.CODEDEF.readonly_code = lambda root: (True, "read-only (simulated)")
    ref = json.load(open(K.OUTCOME + ".refused")) if os.path.exists(K.OUTCOME + ".refused") else {}
    check("B9(xiii) main refuses writable code: rc 2, a .refused file naming it, no stage run",
          rc == 2 and "not read-only" in (ref.get("refused") or "") and not sim.calls, f"rc {rc}; calls {len(sim.calls)}")
    n = [0]

    def flip(root):
        n[0] += 1
        return (True, "read-only (simulated)") if n[0] == 1 else (False, "simulated: made writable during the run")
    K.CODEDEF.readonly_code = flip
    try:
        rc = go(Sim(tmp))
    finally:
        K.CODEDEF.readonly_code = lambda root: (True, "read-only (simulated)")
    out = json.load(open(K.OUTCOME))
    check("B9(xiii) code made writable during the run stops the lane (rc 2, CODE NOT READ-ONLY AT THE END, no reach)",
          rc == 2 and "CODE NOT READ-ONLY AT THE END" in (out.get("stopped") or "") and out.get("reach") is None,
          f"rc {rc}; stopped {str(out.get('stopped'))[:70]}")


def c11(tmp):
    """A8: fail-fast without a code hash writes a .refused file and never touches the lane's outcome file."""
    import nk_p1_code as CD
    json.dump(dict(marker="an earlier outcome"), open(K.OUTCOME, "w"))
    saved = CD.codehash

    def boom(*a, **k):
        raise RuntimeError("no hash")
    CD.codehash = boom
    try:
        sim = Sim(tmp)
        rc = go(sim)
    finally:
        CD.codehash = saved
    ref = json.load(open(K.OUTCOME + ".refused")) if os.path.exists(K.OUTCOME + ".refused") else {}
    check("B9(xi) no code hash: rc 2, a .refused file, no stage run, the earlier outcome file untouched",
          rc == 2 and "code hash" in (ref.get("refused") or "") and not sim.calls
          and json.load(open(K.OUTCOME)).get("marker") == "an earlier outcome",
          f"rc {rc}; refused {str(ref.get('refused'))[:60]}; stage calls {len(sim.calls)}")


def c4(tmp):
    # the uninterrupted reference, in its own directory
    ref = tempfile.mkdtemp(prefix="nk_b9_ref_")
    try:
        setup(ref)
        go(Sim(ref))
        want_state, want_out = state_wo_sec(ref), json.load(open(K.OUTCOME))
    finally:
        shutil.rmtree(ref)
    setup(tmp)
    sim = Sim(tmp, interrupt=("3/640", "floats", "before"))
    try:
        go(sim)
        interrupted = False
    except KeyboardInterrupt:
        interrupted = True
    sim2 = Sim(tmp)
    rc = go(sim2)
    got_state, got_out = state_wo_sec(tmp), json.load(open(K.OUTCOME))
    rerun1 = [c for c in sim2.calls if c[0] == "3/320" and c[3] != "batch"]
    check("B9(iv) interrupt during segment 2, then resume: same state (without sec) and same outcome file as an "
          "uninterrupted run; segment 1's stages not rerun",
          interrupted and rc == 0 and got_state == want_state and got_out == want_out and not rerun1,
          f"interrupted {interrupted}; rc {rc}; state equal {got_state == want_state}; outcome equal {got_out == want_out}; "
          f"segment 1 stage calls on resume {len(rerun1)}")


def c5(tmp):
    rc = go(Sim(tmp), _plant_top_shift=1)
    out = json.load(open(K.OUTCOME))
    noticed = not reach_ok(out, ["1/640", "1/80"])
    check("B9(v) a planted reach bug (top shifted one segment) is noticed by the reach check", noticed,
          f"planted reach {out.get('reach')} vs the correct [1/640, 1/80]")


if __name__ == "__main__":
    for nm, fn in (("i", c1), ("ii", c2), ("iii", c3), ("iv", c4), ("iv_bcd", c4bc), ("v", c5), ("vi", c6), ("vii", c7),
                   ("viii", c8), ("ix", c9), ("x", c10), ("xi", c11), ("xii", c12),
                   ("xiii", c13)):
        case(nm, fn)
    print("b9 RESULT:", "PASS" if RES and all(RES) else "FAIL", f"({sum(RES)}/{len(RES)})")
    sys.exit(0 if RES and all(RES) else 1)
