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
P = K.P

RES = []
PLAN = "1/160:1/80,1/320:1/160,1/640:1/320"


def check(name, ok, note=""):
    ok = bool(ok)
    RES.append(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  ({note})", flush=True)


class Sim:
    """The scenario: gate exit codes and an interrupt, keyed by k_c; records every simulated command."""
    def __init__(self, tmp, gate_rc=None, interrupt_kc=None):
        self.tmp, self.gate_rc, self.interrupt_kc, self.calls = tmp, gate_rc or {}, interrupt_kc, []

    def files(self, kc):
        b = "sim_" + kc.replace("/", "o")
        return (f"nkp1sim_{b}_0123456789abcdef", os.path.join(self.tmp, b + "_M.json"),
                os.path.join(self.tmp, b + "_nodes.jsonl"), os.path.join(self.tmp, b + "_v.json"))

    def run(self, cmd, env, label):
        kc = env["R1_KC"]
        what = "gate" if cmd[-1].endswith("nk_gate.py") else "floats" if "floats" in cmd[-2] else cmd[-1]
        self.calls.append((kc, what, env.get("R1_FULLCTL") == "1", label.split(" ")[0]))
        if self.interrupt_kc == kc:
            raise KeyboardInterrupt("simulated interrupt")
        base, mjson, nodef, vjson = self.files(kc)
        if what == "floats":
            fl = os.path.join(K.OUTD, P.FLOATS)
            d = json.load(open(fl)) if os.path.exists(fl) else {}
            d[kc] = dict(geometry_ok=True)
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
            open(env["OUTJ"], "w").write("".join(json.dumps(dict(key=f"node{j}", cls="PASS")) + "\n" for j in range(5))
                                         if rc == 0 else "")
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
    os.environ.update(NK_SEGS=PLAN, NK_EPS="1e-4")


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
    sim = Sim(tmp, interrupt_kc="3/640")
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
    for nm, fn in (("i", c1), ("ii", c2), ("iii", c3), ("iv", c4), ("v", c5)):
        case(nm, fn)
    print("b9 RESULT:", "PASS" if RES and all(RES) else "FAIL", f"({sum(RES)}/{len(RES)})")
    sys.exit(0 if RES and all(RES) else 1)
