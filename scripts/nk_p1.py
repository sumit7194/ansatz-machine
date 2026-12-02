#!/usr/bin/env python3
"""Near-Kerr phase 1 driver (NEARKERR_P1_REGISTRATION.md §1, §3). One LANE: a downward sub-plan of dyadic Fk2 segments
at one spin, at walk orders NK_NT / NK_NW.

REUSED UNCHANGED from the production driver `_nve_route1_production` (imported, not edited): `chain()` with its split
rule (DMAX 2), radius-limited stop, state records and resume (a record from other code is refused), `halves`,
`load_state` / `record` / `say`, `env_for`, `run`, `sha`, and the stage pattern of `Real`.
REPLACED here, and why:
  - the stage object `NkStage` (a subclass of `Real`): the same steps with the commands `nk_v6p1.py` (phase 1's
    stamp, orders from NK_NT / NK_NW) and `nk_gate.py` (T2 and T3 at every node), and the full controls on EVERY
    segment (the Bridge's choice), not only the first per mode;
  - the module paths STATE and LOG, so the lane never touches a production state file;
  - the top level: the production's `main()` plans from k = 0.1 and its `reach()` is anchored at 0.1, which a sub-plan
    starting at 1/80 or 1/320 never reaches. So this file's `main()` runs `chain()` on the lane's own plan and
    computes the reach from the top of that plan, with the production's batch rerun (byte-identical verdict, no new
    evaluation) unchanged in substance.
nk_gate exit 6 (ENGINE-UNRESOLVED) is mapped to the production's radius-limited outcome, so `chain()` stops the chain
there WITHOUT splitting (splitting cannot cure an engine floor), and the reason names ENGINE-UNRESOLVED.
nk_gate exit 2 (a MISS, or a settings read-back mismatch) raises Stop: the whole lane stops.

THE OUTCOME RULE (the Bridge's mechanism). The production v6 verdict files print their own OUTCOME; they are NOT the
phase 1 outcome. This driver writes nk_p1_<lane>_outcome.json, and a segment is CERTIFIED there only if ALL of:
  verdict_certified, gate_pass (every node PASS: T3 inside, |T3 - T2| at least 100x below the smallest radius,
  settings read back), full_controls, rerun_identical, batteries_ok (p1_batteries.json all pass, for THIS code hash),
  nesting_ok (every node ball inside the same node's order-70 ball, where an order-70 record exists; "n/a" otherwise).
Otherwise UNCONTROLLED, with the missing items listed.
Environment: NK_LANE, NK_SEGS ("lo:hi,lo:hi,..." exact fractions), NK_EPS (the lower target), NK_NT, NK_NW, NVE_SPIN,
R1_R0, PY313, PY314.
    PY313=... PY314=... NVE_SPIN=9/10 R1_R0=1.2639 NK_LANE=pb NK_SEGS=1/10240:1/5120 NK_EPS=1e-4 NK_NT=140 NK_NW=250 \\
        .venv313/bin/python -I -u scripts/nk_p1.py
    ... scripts/nk_p1.py reach <spin tag> <top>      the contiguous CERTIFIED reach over every lane's outcome file
"""
import glob
import hashlib
import json
import re
import os
import subprocess
import sys
import time
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _nve_route1_production as P         # noqa: E402  (imported for its driver logic; nothing runs at import)
import nk_p1_code as CODEDEF               # noqa: E402  (A4: the one definition of the code that runs)

ROOT, OUTD = P.ROOT, P.OUTD
NKD = os.path.join(ROOT, "data", "nve", "route1_check", "nk")
LANE = os.environ.get("NK_LANE", "")
NT, NW = os.environ.get("NK_NT", "140"), os.environ.get("NK_NW", "250")
if LANE:
    P.STATE = os.path.join(OUTD, f"nk_p1_{P.TAGS}_{LANE}_state.jsonl")
    P.LOG = os.path.join(OUTD, f"nk_p1_{P.TAGS}_{LANE}.out")
OUTCOME = os.path.join(NKD, f"nk_p1_{P.TAGS}_{LANE}_outcome.json")
BATTERIES = os.path.join(NKD, "p1_batteries.json")
# the gate's registered settings (§1, E1): a gate record certifies only at exactly these (A4, the cold read's finding 4)
REG_SET = {"T2": [110, "0.20", 90, 70], "T3": [140, "0.15", 110, 90]}
REG_READBACK = {"T2": dict(K=[110], dps=[70], step=["0.2"], D=90), "T3": dict(K=[140], dps=[90], step=["0.15"], D=110)}
# order-70 node files from phase 0 (NEARKERR_P0_RESULTS.md), by spin tag and segment, for the nesting check
R70 = {("3_10", "1/640..1/320"): "route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT70_NW190_6caff5c3eceec328.jsonl",
       ("9_10", "1/160..1/80"): "route1_seg_nodes_nk_9_10_kc3o320h1o320_Fk2_NT70_NW190_8719841754d009f9.jsonl"}
ITEMS = ("verdict_certified", "gate_pass", "full_controls", "rerun_identical", "batteries_ok", "nesting_ok")


def codehash():
    """A4: nk_p1_code.codehash, the same definition the nkp1 stamp uses (every file phase 1 runs, both interpreters)."""
    return CODEDEF.codehash()


def floats_name():
    """A4 (the cold read's finding 3): each lane has its OWN floats file, so parallel lanes never write one shared file
    (the floats script reads, computes for minutes, then truncates and rewrites). Phase 1 never writes the production
    file. A7: the name carries the code hash, so each code version starts its own (empty, A6) file and an entry from
    older code (production-seeded or computed before an engine edit) is never reused."""
    if "ch" not in _FLOATS_CH:                  # A8: main() sets it to the run's hash before anything else uses it
        _FLOATS_CH["ch"] = codehash()
    return f"nk_p1_floats_{P.TAGS}_{LANE}_{_FLOATS_CH['ch']}.json"


_FLOATS_CH = {}


def floats_path():
    return os.path.join(OUTD, floats_name())


SEED_FROM_PRODUCTION = False   # A6: lane files start EMPTY, so every entry comes through the guarded nk_floats wrapper


def seed_floats():
    """Create the lane's floats file if the lane has none yet (atomic: write, then rename). A6: EMPTY by default (the
    production file's entries were computed by the production floats process, which has no unhashed-code guard)."""
    dst = floats_path()
    if os.path.exists(dst):
        return "kept"
    src = os.path.join(OUTD, P.FLOATS)
    d = json.load(open(src)) if (SEED_FROM_PRODUCTION and os.path.exists(src)) else {}
    tmp = dst + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(d, fh, indent=1)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, dst)
    return f"created ({len(d)} entries{' from ' + P.FLOATS if SEED_FROM_PRODUCTION else ', empty'})"


def outcome_for(items):
    """The outcome rule: CERTIFIED iff every item is True ("n/a" allowed only for nesting_ok)."""
    missing = [k for k in ITEMS if not (items.get(k) is True or (k == "nesting_ok" and items.get(k) == "n/a"))]
    return ("CERTIFIED" if not missing else "UNCONTROLLED"), missing


def env_nk(lo, hi, mode, fullctl=False):
    e = P.env_for(lo, hi, mode, fullctl)
    e["NK_NT"], e["NK_NW"] = NT, NW
    e["R1_FLOATS"] = floats_name()                           # A4: the lane's own floats file
    e["NK_CODEHASH"] = _FLOATS_CH.get("ch") or codehash()    # A8: every stage process must run exactly this code
    for k in [k for k in e if k.startswith("NKG_")]:         # A4: the gate's battery switches never reach a run
        del e[k]
    return e


class NkStage(P.Real):
    def paths(self, lo, hi, mode):
        out = subprocess.run([os.environ["PY313"], "-I", "-c", "import sys; sys.path.insert(0, 'scripts'); "
                              "import nk_v6p1 as N; print(N.BASE); print(N.S5.MJSON); print(N.S6.NODEF); print(N.S6.VJSON)"],
                             env=env_nk(lo, hi, mode), cwd=ROOT, capture_output=True, text=True)
        if out.returncode != 0:
            raise P.Stop(f"nk_v6p1 import failed: {out.stderr[-300:]}")
        return out.stdout.split()

    def stage(self, lo, hi, mode, want_full):
        env = env_nk(lo, hi, mode)
        kc = env["R1_KC"]
        fl = floats_path()
        if not (os.path.exists(fl) and kc in json.load(open(fl))):
            if P.run([os.environ["PY314"], "-I", "-u", "scripts/nk_floats.py", kc], env, f"floats k_c {kc}"):   # A5
                raise P.Stop(f"floats failed at k_c {kc}")
        ent = json.load(open(fl))[kc]
        if not same_q(ent.get("R0"), env.get("R1_R0")) or not same_q(ent.get("spin"), env.get("NVE_SPIN")):   # A7, A8
            raise P.Stop(f"floats entry at k_c {kc} is for R0 {ent.get('R0')}, spin {ent.get('spin')}; this run has "
                         f"R0 {env.get('R1_R0')}, spin {env.get('NVE_SPIN')}")
        if ent.get("nk_codehash") != env["NK_CODEHASH"]:     # A8: computed by THIS code, through the guarded wrapper
            raise P.Stop(f"floats entry at k_c {kc} was made by code {ent.get('nk_codehash')}, not this run's "
                         f"{env['NK_CODEHASH']}")
        if not ent["geometry_ok"]:
            raise P.Stop(f"floats geometry_ok False at k_c {kc}")
        base, mjson, nodef, vjson = self.paths(lo, hi, mode)
        rc = P.run([os.environ["PY313"], "-I", "-u", "scripts/nk_v6p1.py", "prove"], env, f"prove {base}")
        if rc:
            raise P.Stop(f"prove exited {rc} at {P.segkey(lo, hi)} (a gate fired)")
        J = json.load(open(mjson))
        if J["chosen"] is None:
            return "split", dict(base=base, reason="no admissible row: " + "; ".join(str(r.get("rejected")) for r in J["rows"]
                                                                                 or self.rows(base)))
        for full in (False, True):                       # full controls on EVERY segment (the Bridge's choice)
            rc = P.run([os.environ["PY313"], "-I", "-u", "scripts/nk_v6p1.py", "verdict"],
                       env_nk(lo, hi, mode, full), f"verdict{' (full controls)' if full else ''} {base}")
            if rc == 3:
                raise P.Stop(f"verdict ALARM at {P.segkey(lo, hi)}: {json.load(open(vjson)).get('alarm')}")
            if rc:
                raise P.Stop(f"verdict exited {rc} at {P.segkey(lo, hi)}")
            Vd = json.load(open(vjson))
            if Vd["outcome"] != "certified":
                if full:
                    raise P.Stop(f"the full-controls verdict at {P.segkey(lo, hi)} did not certify a segment the normal one did")
                if Vd.get("radius_limited"):
                    return "radius_limited", dict(base=base, reason=f"not certified; fails even with zero interpolation "
                                                  f"error for {Vd['unsplittable']} (largest node radius "
                                                  f"{Vd['node_radius_max']}, smallest |f| {Vd['node_abs_min']})")
                return "split", dict(base=base, reason=f"not certified: {Vd['conditions']}")
        gate = os.path.join(OUTD, f"nk_gate_{base}.jsonl")
        rc = P.run([os.environ["PY314"], "-I", "-u", "scripts/nk_gate.py"],
                   dict(env, NODES=nodef, FLOATS=fl, OUTJ=gate, R1_CODE=base.rsplit("_", 1)[1]), f"nk gate {base}")
        if rc == 6:
            return "radius_limited", dict(base=base, reason=f"ENGINE-UNRESOLVED (nk gate exit 6): the engine's floor is "
                                          f"not 100x below a node's smallest radius; no verdict for this segment; gate {gate}")
        if rc:
            raise P.Stop(f"nk gate exited {rc} at {P.segkey(lo, hi)} (2 = a MISS or a settings read-back mismatch)")
        return "certified", dict(base=base, n=J["chosen"]["n"], abs_f_ge=Vd["abs_f_ge"], abs_F_ge=Vd.get("abs_F_ge"),
                                 fullctl=True, vjson=vjson, vjson_sha=P.sha(vjson), nodef=nodef,
                                 nodes_sha=P.sha(nodef), mjson=mjson, gate=gate, gate_sha=P.sha(gate))

    def rerun_verdict(self, lo, hi, mode, r):
        base, mjson, nodef, vjson = self.paths(lo, hi, mode)
        if (base, nodef, vjson) != (r["base"], r["nodef"], r["vjson"]):
            return False, "paths differ from the record"
        rc = P.run([os.environ["PY313"], "-I", "-u", "scripts/nk_v6p1.py", "verdict"],
                   env_nk(lo, hi, mode, r["fullctl"]), f"batch rerun {base}")
        if rc:
            return False, f"verdict rerun exited {rc}"
        if P.sha(vjson) != r["vjson_sha"]:
            return False, "verdict JSON differs"
        if P.sha(nodef) != r["nodes_sha"]:
            return False, "node file changed (a new evaluation)"
        return True, "identical"


def gate_all_pass(r):
    g = r.get("gate")
    if not g or not os.path.exists(g) or P.sha(g) != r.get("gate_sha"):
        return False
    recs = [json.loads(l) for l in open(g) if l.strip()]
    nodes = [json.loads(l) for l in open(r["nodef"]) if l.strip() and "|node" in json.loads(l)["key"]]
    return (len(recs) == len(nodes) and {x["key"] for x in recs} == {x["key"] for x in nodes}
            and all(x["cls"] == "PASS" and gate_record_at_registered(x) for x in recs))


def gate_record_at_registered(x):
    """A4: the record was made at the registered T2 and T3, and its read-back from inside the engine says so."""
    if x.get("settings") != REG_SET:
        return False
    for t, want in REG_READBACK.items():
        rb = (x.get("readback") or {}).get(t) or {}
        if any(rb.get(k) != v for k, v in want.items()) or rb.get("NW") != rb.get("NW_expected") or rb.get("NW") is None:
            return False
    return True


def node_id(key):
    """'spin s|k in [lo, hi]|Fk2|n=22|node5' -> ('k in [lo, hi]|Fk2', Fraction(5, 22)): the node's position j/n on the
    segment (k = k_c + half cos(pi j/n)), so nodes of two runs that chose different n are matched where they coincide."""
    body = key.split("|", 1)[1]
    pre, rest = body.split("|n=")
    n, j = rest.split("|node")
    return pre, Q(int(j), int(n))


def nesting(r, info=None):
    """True / False / "n/a" (A4, option (a) of the cold read's finding 5): every phase 1 node ball (F, T0, T1; re, im)
    inside the order-70 ball at the SAME node position j/n. "n/a" only when the segment has no order-70 record. With a
    record, nodes are matched by exact j/n, not by key (keys carry n, and a run at NW 250 may choose another n); the
    end nodes j = 0 and j = n always coincide, so at least two nodes are compared. No common node: False.
    info (a dict), if given, receives `compared`: the number of common nodes compared (None without a record)."""
    info = {} if info is None else info
    info["compared"] = None
    f70 = R70.get((P.TAGS, r["seg"]))
    if not f70:
        return "n/a"
    a = {node_id(x["key"]): x for x in map(json.loads, open(os.path.join(OUTD, f70))) if "|node" in x["key"]}
    b = {node_id(x["key"]): x for x in map(json.loads, open(r["nodef"])) if "|node" in x["key"]}
    common = sorted(set(a) & set(b))
    info["compared"] = len(common)
    if not common:
        return False
    return all(ball_contains(a[k][q][i], b[k][q][i]) for k in common for q in ("F", "T0", "T1") for i in (0, 1))


def same_q(a, b):
    """A8: two decimal or rational strings name the same exact number ("9/10" == "0.9" == "18/20")."""
    try:
        return a is not None and b is not None and Q(str(a).strip()) == Q(str(b).strip())
    except (ValueError, ZeroDivisionError):
        return False


def refuse(msg):
    """A8: a refusal before any stage runs is written to its own file, never over the lane's outcome file."""
    P.say(f"REFUSE: {msg}; nothing run")
    json.dump(dict(lane=LANE, refused=msg, when=time.strftime("%F %T")), open(OUTCOME + ".refused", "w"), indent=1)
    return 2


_DEC = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_UDEC = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_BALL = re.compile(rf"^\[\s*(?P<m>{_DEC})?\s*(?:\+/-\s*(?P<r>{_UDEC}))?\s*\]$")
_POINT = re.compile(rf"^(?P<m>{_DEC})$")


def ball_q(s):
    """A decimal ball string "[m +/- r]" (or "[m]", "[+/- r]", "m") -> its exact endpoints (lo, hi) as Fractions.
    The strings in the node files ARE the certified enclosures, so containment is decided on them exactly. (Parsing
    them as python-flint arbs at its default 53 bits rounded the midpoints and inflated the radii by about 1e-16 of
    the midpoint, which could accept a ball lying just outside; found 2026-12-02 via B5's plant, see A2.)"""
    s0 = s
    s = s.strip()
    # A8: a strict grammar. The only forms are "m", "[m]", "[m +/- r]" and "[+/- r]", with m a signed decimal and r an
    # UNSIGNED decimal ("1/3", "1_0", an unbracketed "m +/- r", an empty or signed radius are all refused)
    mm = _BALL.match(s) or _POINT.match(s)
    if not mm or (s.startswith("[") and not (mm.group("m") or mm.group("r"))):
        raise ValueError(f"malformed ball string {s0!r}")
    m, r = mm.group("m"), mm.groupdict().get("r")
    m, r = Q(m) if m else Q(0), Q(r) if r else Q(0)
    if r < 0:
        raise ValueError(f"negative radius in {s0!r}")
    return m - r, m + r


def ball_contains(outer, inner):
    (a, b), (c, d) = ball_q(outer), ball_q(inner)
    return a <= c and d <= b


def batteries_ok():
    if not os.path.exists(BATTERIES):
        return False
    B = json.load(open(BATTERIES))
    return B.get("codehash") == codehash() and B.get("all_pass") is True


def main(S=None, _plant_top_shift=0):
    """S: the stage object (NkStage by default; battery B9 injects a simulated one). _plant_top_shift: B9's planted reach
    bug ONLY (the plan's top taken that many segments too low); never set in a run.
    Environment: NK_LANE, NK_SEGS, NK_EPS, NK_NT, NK_NW, NVE_SPIN, R1_R0, PY313, PY314, and NK_COMMIT (A8: the
    registered commit; the run refuses to start unless the checkout's code is that commit's and is clean)."""
    assert LANE, "NK_LANE must be set (a lane never writes a production state file)"
    S = S or NkStage()
    segs = sorted(((Q(a), Q(b)) for a, b in (s.split(":") for s in os.environ["NK_SEGS"].split(","))), key=lambda s: -s[1])
    eps, top = Q(os.environ["NK_EPS"]), segs[_plant_top_shift][1]
    st = P.load_state()
    if st.get("RUN", {}).get("outcome") == "stopped":
        P.say(f"REFUSE: lane {LANE} STOPPED on a correctness gate or alarm ({st['RUN']['reason']}); not resumed without a decision")
        return 2
    def safe_start(fn):
        try:
            return fn()
        except Exception as e:                                  # noqa: BLE001
            return f"error: {type(e).__name__}: {str(e)[:160]}"
    pin = safe_start(lambda: CODEDEF.pinned(ROOT, os.environ.get("NK_COMMIT")))   # A8 (the Bridge)
    ok, why = pin if isinstance(pin, tuple) else (False, pin)
    if ok is not True:
        return refuse(f"the checkout is not pinned: {why}")
    ro = safe_start(lambda: CODEDEF.readonly_code(ROOT))         # A10: the code is read-only for the run
    if not (isinstance(ro, tuple) and ro[0] is True):
        return refuse(f"the code is not read-only (run through tools/nk_lane.sh): {ro[1] if isinstance(ro, tuple) else ro}")
    ch = safe_start(codehash)                                   # A6: inside the error handling too
    if str(ch).startswith("error:"):                            # A7: fail fast, never run a chain without a code hash
        return refuse(f"the code hash cannot be computed ({ch})")
    _FLOATS_CH["ch"] = ch                                       # A8: ONE hash per run: the floats name and NK_CODEHASH
    P.say(f"== near-Kerr phase 1, lane {LANE} == spin {P.SPIN}; NT {NT}, NW {NW}; plan {[f'[{a}, {b}]' for a, b in segs]}; "
          f"eps {float(eps):.4e}; code hash {ch}; {why}; batteries for this code: {safe_start(batteries_ok)}; {len(st)} "
          f"outcomes on disk")
    full_done = {}
    P.say(f"  lane floats file: {safe_start(lambda: floats_name() + ': ' + seed_floats())}")
    out = dict(lane=LANE, spin=P.SPIN, NT=NT, NW=NW, codehash=ch, plan=[[str(a), str(b)] for a, b in segs], segments=[])
    try:
        dc, dstop = P.chain("down", segs, "Fk2", st, S, full_done)
    except P.Stop as e:
        P.say(f"STOPPED (correctness gate or alarm): {e}")
        P.record(dict(seg="RUN", outcome="stopped", reason=str(e)))
        out.update(stopped=str(e), reach=None)
        json.dump(out, open(OUTCOME, "w"), indent=1)
        return 2
    def safe0(fn, *a):
        try:
            return fn(*a)
        except Exception as e:                                  # noqa: BLE001
            return f"error: {type(e).__name__}: {str(e)[:160]}"
    bok = safe0(batteries_ok)                                   # A5: inside the error handling too
    good = []
    def safe(fn, *a):
        """A4 (finding 8): an error in a post-chain check makes that item fail, with the reason; the outcome file is
        always written."""
        try:
            return fn(*a)
        except Exception as e:                                  # noqa: BLE001
            return f"error: {type(e).__name__}: {str(e)[:160]}"
    for r in dc:
        rv = safe(S.rerun_verdict, Q(r["lo"]), Q(r["hi"]), r["mode"], r)
        same, why = rv if isinstance(rv, tuple) else (rv, rv)
        ninfo = {}
        items = dict(verdict_certified=r["outcome"] == "certified", gate_pass=safe(gate_all_pass, r),
                     full_controls=r.get("fullctl") is True, rerun_identical=same, batteries_ok=bok,
                     nesting_ok=safe(nesting, r, ninfo))
        oc, missing = outcome_for(items)
        out["segments"].append(dict(seg=r["seg"], lo=r["lo"], hi=r["hi"], outcome=oc, missing=missing, items=items,
                                    rerun=why, nesting_compared=ninfo.get("compared"), n=r.get("n"), abs_f_ge=r.get("abs_f_ge"), base=r["base"]))
        P.say(f"  [{r['lo']}, {r['hi']}]: {oc}{' (missing ' + ', '.join(missing) + ')' if missing else ''}; rerun {why}")
        if oc == "CERTIFIED":
            good.append((Q(r["lo"]), Q(r["hi"])))
    for k, r in st.items():
        if r.get("outcome") == "chain_stopped":
            out["segments"].append(dict(seg=k, lo=r["lo"], hi=r["hi"], outcome="UNCONTROLLED", missing=["verdict_or_gate"],
                                        reason=r.get("reason")))
    lo = top
    for a, b in sorted(good, key=lambda s: -s[1]):
        if b == lo:
            lo = a
    extra = CODEDEF.unhashed()
    ch_end = safe0(codehash)
    pin_end = safe0(lambda: CODEDEF.pinned(ROOT, os.environ.get("NK_COMMIT")))      # A8: still pinned at the end
    pin_ok = isinstance(pin_end, tuple) and pin_end[0] is True
    ro_end = safe0(lambda: CODEDEF.readonly_code(ROOT))         # A10: still read-only at the end
    ro_ok = isinstance(ro_end, tuple) and ro_end[0] is True
    if extra or ch_end != ch or not pin_ok or not ro_ok:        # A4 / A5 / A8 / A10
        msg = (f"UNHASHED CODE: the driver loaded {extra}, outside nk_p1_code.FILES" if extra else
               f"CODE CHANGED DURING THE RUN: code hash {ch} at the start, {ch_end} at the end" if ch_end != ch else
               f"NOT PINNED AT THE END: {pin_end[1] if isinstance(pin_end, tuple) else pin_end}" if not pin_ok else
               f"CODE NOT READ-ONLY AT THE END: {ro_end[1] if isinstance(ro_end, tuple) else ro_end}")
        P.say(f"STOPPED: {msg}")
        P.record(dict(seg="RUN", outcome="stopped", reason=msg))
        out.update(stopped=msg, reach=None)
        json.dump(out, open(OUTCOME, "w"), indent=1)
        return 2
    out.update(stopped=None, chain_stopped=dstop, reach=[str(lo), str(top)], covers=bool(lo <= eps and lo < top))
    json.dump(out, open(OUTCOME, "w"), indent=1)
    P.say(f"LANE {LANE} REACH (CERTIFIED in phase 1's sense only): [{lo}, {top}] = [{float(lo):.4e}, {float(top):.4e}]; "
          f"reaches eps {float(eps):.4e}: {out['covers']}")
    P.record(dict(seg="RUN", outcome="done", reach=[str(lo), str(top)], covers=out["covers"]))
    return 0


def reach_all(tag, top):
    """The contiguous CERTIFIED reach from `top` downward over every lane's outcome file of this spin tag."""
    good, ch = [], codehash()
    for f in sorted(glob.glob(os.path.join(NKD, f"nk_p1_{tag}_*_outcome.json"))):
        O = json.load(open(f))
        if O.get("codehash") != ch or O.get("stopped") or str(O.get("NT")) != NT or str(O.get("NW")) != NW:
            print(f"  REFUSED {os.path.basename(f)}: code {O.get('codehash')} (running {ch}), NT {O.get('NT')}, "
                  f"NW {O.get('NW')} (want {NT}, {NW}), stopped {O.get('stopped')}")      # A4 (finding 9)
            continue
        for s in O["segments"]:
            if s["outcome"] == "CERTIFIED":
                good.append((Q(s["lo"]), Q(s["hi"])))
    lo = Q(top)
    for a, b in sorted(good, key=lambda s: -s[1]):
        if b == lo:
            lo = a
    print(f"spin {tag}: contiguous CERTIFIED reach [{lo}, {top}] = [{float(lo):.6e}, {float(Q(top)):.6e}] from "
          f"{len(good)} certified segments")
    return 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["reach"]:
        sys.exit(reach_all(sys.argv[2], sys.argv[3]))
    if sys.argv[1:2] == ["codehash"]:
        print(codehash())
        sys.exit(0)
    sys.exit(main())
