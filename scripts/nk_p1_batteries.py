#!/usr/bin/env python3
"""Near-Kerr phase 1 batteries B1-B10 (NEARKERR_P1_REGISTRATION.md §2; B9 by amendment A2, the exact plants and B7e
by A3, B5t/B5u, B6f, B7f, B9 (iv b-d, vi, vii) and B10 by A4), on the committed phase 1 code, at the new
order. Every battery states its pass criterion and can fail. Each runs as its own subcommand (its own process, so no
module state leaks between them); `all` runs them in order and writes data/nve/route1_check/nk/p1_batteries.json with
the phase 1 code hash (nk_p1.codehash()). nk_p1 accepts a segment as CERTIFIED only if that file says all_pass for the
same code hash.

  b1   (u3) Fk2 known answer on [1, 1.1] at spin 3/5, through nk_v6p1 at NT 140 (NW 190), full controls: prove and
       verdict run here; then T6's u3 on those files: CERTIFIED, derived |F| <= min node |F|, controls true, tol_F as
       its formula.
  b2   (u6) T6's u6 on b1's files: a foreign-code record in the rows file stops prove, in the node file stops verdict
       ("F2 gate", nothing written); the untampered verdict rerun is byte-identical and evaluates nothing new.
  b3   F2 on the dq checkpoint (prove) and on the proof JSON (verdict); F3: the chosen row's circle pair count + 1 and
       lasso bound count + 1 each make the verdict exit with "F3 gate", the node file unchanged; F1 in-process at
       NT 140: a point with Re(1 - k phi) <= 0 raises AssertionError "F1 gate" in v2's safe_step and v4's dq-series,
       and a point on the reference circle passes.
  b4   T6's fk2files on b1's files (bounds >= errF/d^2, M_F/d^2), and T6's synth (n = 2 NOT certified, n = 8 certified),
       both through nk_v6p1.
  b5   nk_gate on phase 0's S1 R140 node file: 23/23 PASS. On copies with node 1's F real part shifted by 10x and by
       1.5x its half-width (away from the engine's value, so the true value is outside): exit 2, "MISS at ...node1".
       The plants are built in exact decimal arithmetic and self-checked (radius unchanged; the engine value at least
       (factor - 1) radii outside) before the gate runs.
       With NKG_LOW=base (A1's base setting standing in for T2): exit 6, ENGINE-UNRESOLVED at node 0.
       B5t: B5a's gate file with a torn last line resumes (line cut, 23/23 PASS, nothing recomputed). B5u: with one
       engine file taken out of nk_p1_code.FILES, the same resume ends UNHASHED CODE, exit 2.
  b6   nk_p1.outcome_for: all items true -> CERTIFIED; each single item false -> UNCONTROLLED naming exactly that item;
       nesting "n/a" -> CERTIFIED. batteries_ok() is False without the file and for a wrong code hash. And the
       production driver's simulated test (U5), unchanged: rc 0. B6f: gate_record_at_registered is True on all 23 of
       pass 1's real gate records and False on a record at the base setting, with a different read-back K, with NW
       not the implied order, and with no read-back.
  b7   nk_p1.nesting: phase 0's R140 node balls lie inside the R70 balls at S1 (3/10) and at S2 (9/10): True; a copy
       of the S1 R140 file with one node's F ball moved outside its R70 ball: False; and (B7e) one moved just outside,
       by 10 R140 radii: False, while the former 53-bit float-ball containment accepts it.
       B7f: nodes are matched by exact j/n: renumbered to n=44 (same positions) and to n=11 (even nodes): True; no
       common position: False (not n/a); the B7b plant renumbered to n=44: False.
  b9   the simulated test of nk_p1's top level, scripts/nk_p1_b9.py (cases (i)-(vii)): every case PASS.
  b10  the code definition (nk_p1_code): codehash is the one definition; an edit to ANY listed file changes it; the
       nk_v6p1 stamp is sha256(nk_v6's stamp, codehash); every local module that nk_v6p1, nk_p1, nk_gate and the
       floats engine load is listed; nk_v6p1's exit guard exits 4 when a loaded file is not listed.
  b8   nk_gate's read-back: on node 0 alone, the records' read-back equals the requested T2 and T3 (Taylor orders, dps,
       step factor, Laurent digits, NW = the order the digit target implies). Other direction: NKG_SABOTAGE=keepK
       (T3 requested, the step's order left at 50) exits 2 with "READBACK REFUSED".
    PY313=<.venv313 python> PY314=<.venv python> <.venv313 python> -I -u scripts/nk_p1_batteries.py all
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = os.path.join(ROOT, "data", "nve", "eps")
NKD = os.path.join(ROOT, "data", "nve", "route1_check", "nk")
BD = os.path.join(NKD, "p1_batteries")
PY313, PY314 = os.environ["PY313"], os.environ["PY314"]
RES = []
ENV35 = dict(NVE_SPIN="3/5", R1_R0="1.35", R1_KC="21/20", R1_HALF="1/20", R1_FLOATS="route1_floats.json", R1_RHOS="4",
             R1_MODE="Fk2", R1_TOLMODE="rel", R1_FULLCTL="1", NK_NT="140", NK_NW="190")
ENVS1 = dict(NVE_SPIN="3/10", R1_R0="1.1492", R1_KC="3/1280", R1_HALF="1/1280")
S1_R140 = os.path.join(E, "route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT140_NW190_d1818de00eb5fb14.jsonl")
S1_R70 = os.path.join(E, "route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT70_NW190_6caff5c3eceec328.jsonl")
S2_R140 = os.path.join(E, "route1_seg_nodes_nk_9_10_kc3o320h1o320_Fk2_NT140_NW190_5d7f68404151642a.jsonl")
A1 = os.path.join(NKD, "engine_floor_S1.jsonl")


def check(name, ok, note=""):
    ok = bool(ok)
    RES.append(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  ({note})", flush=True)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.exists(p) else None


def lines(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def run(cmd, env):
    p = subprocess.run(cmd, env=env, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def env35(**kw):
    return dict(os.environ, **ENV35, **kw)


def t6():
    """T6's module with v6() and its subprocess target pointed at nk_v6p1 (phase 1's stamp, NT/NW from NK_NT/NK_NW)."""
    sys.path.insert(0, HERE)
    import _nve_route1_t6 as T

    def v6():
        import nk_v6p1 as N
        return N.S6
    T.v6, T.V6, T.PY313 = v6, os.path.join(HERE, "nk_v6p1.py"), PY313
    return T


# ------------------------------------------------------------------------------------------------------------ B1-B4
def b1():
    for stage in ("prove", "verdict"):
        rc, out = run([PY313, "-I", "-u", "scripts/nk_v6p1.py", stage], env35())
        open(os.path.join(BD, f"b1_{stage}.log"), "w").write(out)
        check(f"B1 nk_v6p1 {stage} at NT 140 (spin 3/5, [1, 1.1], full controls) exits 0", rc == 0, f"rc {rc}")
        if rc:
            return
    os.environ.update(ENV35)
    T = t6()
    T.u3()
    RES.extend(T.RES)


def b2():
    os.environ.update(ENV35)
    T = t6()
    T.u6()
    RES.extend(T.RES)


def planted(name, path, mutate, stage, gate, watch):
    bak = path + ".p1bak"
    shutil.copy2(path, bak)
    h0 = sha(path)
    before = {p: sha(p) for p in watch if p != path}
    try:
        mutate(path)
        assert sha(path) != h0, "the plant changed nothing"
        rc, out = run([PY313, "-I", "-u", "scripts/nk_v6p1.py", stage], env35())
        same = all(sha(p) == h for p, h in before.items())
        line = next((l for l in out.splitlines() if gate in l), out.strip().splitlines()[-1] if out.strip() else "")
        check(name, rc != 0 and gate in out and same, f"rc {rc}; other files unchanged {same}; {line.strip()[:150]}")
    finally:
        shutil.move(bak, path)
        assert sha(path) == h0, f"restore of {path} failed"


def b3():
    os.environ.update(ENV35)
    sys.path.insert(0, HERE)
    import nk_v6p1 as N
    S6, S5, S4, V = N.S6, N.S5, N.S4, N.V
    assert V.NT == 140 and V.NW == 190, (V.NT, V.NW)
    watch = [S4.CKFILE, S5.ROWS, S5.MJSON, S6.NODEF, S6.VJSON]
    for p in watch:
        assert os.path.exists(p), f"b1's output missing: {p}"
    FOREIGN = "0" * 16

    def foreign_line(path):
        recs = [l for l in open(path, "rb").read().split(b"\n") if l.strip()]
        r = json.loads(recs[0])
        if "key" in r and "|code=" in r["key"]:
            head, tail = r["key"].split("|code=", 1)
            r["key"] = head + "|code=" + FOREIGN + tail[16:]
        if "code" in r:
            r["code"] = FOREIGN
        with open(path, "ab") as fh:
            fh.write((json.dumps(r) + "\n").encode())

    def edit_json(fn):
        def f(path):
            J = json.load(open(path))
            fn(J)
            json.dump(J, open(path, "w"), indent=1)
        return f

    def bump(loop, field):
        def fn(J):
            J["chosen"]["coverage"][loop][field] += 1
        return fn

    planted("B3a F2: foreign record in the dq checkpoint stops prove", S4.CKFILE, foreign_line, "prove", "F2 gate", watch)
    planted("B3b F2: foreign code in the proof JSON stops verdict", S5.MJSON,
            edit_json(lambda J: J.__setitem__("code", FOREIGN)), "verdict", "F2 gate", watch)
    planted("B3c F3: circle pair count + 1 refused", S5.MJSON, edit_json(bump("circle", "pairs")), "verdict", "F3 gate", watch)
    planted("B3d F3: lasso bound count + 1 refused", S5.MJSON, edit_json(bump("lasso", "bounds")), "verdict", "F3 gate", watch)
    from flint import acb, arb
    kb = acb(S6.KC)
    zbad = V.A * acb(arb(1) / 3, arb("0.1")).sqrt()
    vbad = S5.one_minus_kphi(zbad, kb)
    for nm, call in (("B3e F1: v2 step via safe_step raises at a bad point", lambda: V.safe_step(zbad, None, kb, None, None)),
                     ("B3f F1: v4 dq-series raises at a bad point", lambda: S4.series_from_init(zbad, kb, None))):
        try:
            call()
            check(nm, False, "no exception")
        except AssertionError as e:
            check(nm, "F1 gate" in str(e) and not (vbad.real > 0), f"AssertionError: {str(e)[:100]}")
        except Exception as e:
            check(nm, False, f"{type(e).__name__}: {str(e)[:100]}")
    cv = V.circle_vertices()
    zgood, znext = acb(cv[0].real, cv[0].imag), acb(cv[1].real, cv[1].imag)
    n0 = S5.F1_COUNT["step"]
    try:
        r = V.safe_step(zgood, (znext - zgood) / 8, kb, V.laurent(kb), 0.05)
        check("B3g F1 control: the gate passes on the reference circle at NT 140", r is not None
              and S5.F1_COUNT["step"] == n0 + 1, f"F1 step checks {n0} -> {S5.F1_COUNT['step']}")
    except AssertionError as e:
        check("B3g F1 control: the gate passes on the reference circle at NT 140", False, str(e)[:120])


def b4():
    os.environ.update(ENV35)
    T = t6()
    T.fk2files()
    RES.extend(T.RES)


def b4synth():
    os.environ.update(NVE_SPIN="3/5", R1_R0="1.35", NK_NT="140", NK_NW="190")
    T = t6()
    T.synth()
    RES.extend(T.RES)


# ------------------------------------------------------------------------------------------------------------ B5, B8
def gate_env(nodes, outj, **kw):
    e = dict(os.environ, **ENVS1, R1_CODE="b5", NODES=nodes, FLOATS=os.path.join(E, "route1_floats_prod_3_10.json"),
             OUTJ=outj, **kw)
    for k in ("NKG_LOW", "NKG_SABOTAGE"):
        if k not in kw:
            e.pop(k, None)
    return e


def fresh(p):
    if os.path.exists(p):
        os.remove(p)
    return p


def qdec(x):
    """An exact Fraction whose denominator divides a power of ten -> its exact decimal string."""
    from decimal import Decimal, localcontext
    with localcontext() as c:
        c.prec = 400
        d = Decimal(x.numerator) / Decimal(x.denominator)
    assert Q(str(d)) == x, f"{x} has no exact short decimal form"
    return str(d)


def plant_shift(src, dst, j, factor):
    """Copy src with node j's F real part moved by factor x its half-width, AWAY from the engine's value (A1's T2
    record), so the true value lies outside the planted ball. Done in exact decimal arithmetic: the planted ball keeps
    the original radius string, and its midpoint is the original plus or minus factor x radius, exactly. (The first
    version did this in python-flint at its default 53 bits, which rounded the midpoint and inflated the radius to
    about 8e-23, a million times the shift, so the 1.5x plant still contained the true value and B5 failed. A2.)
    Self-check, before the gate runs: the planted radius equals the original, and the engine value lies outside the
    planted ball by at least (factor - 1) x radius, exactly. -> the margin, as a multiple of the radius."""
    eng = Q({r["j"]: r for r in lines(A1)}[j]["values"]["T2"]["F"][0])
    recs, margin = lines(src), None
    for r in recs:
        if r["key"].endswith(f"|node{j}"):
            body = r["F"][0].strip()[1:-1]
            m, rs = (t.strip() for t in body.split("+/-"))
            m, rad, f = Q(m), Q(rs), Q(str(factor))
            assert m - rad <= eng <= m + rad, "the engine value is not inside the original ball: the plant is moot"
            sgn = -1 if eng > m else 1
            r["F"][0] = f"[{qdec(m + sgn * f * rad)} +/- {rs}]"
            lo, hi = K_ball_q(r["F"][0])
            assert hi - lo == 2 * rad, "the planted radius differs from the original"
            margin = (lo - eng if sgn > 0 else eng - hi) / rad
            assert margin >= f - 1, f"the engine value is only {float(margin)} radii outside the planted ball"
    assert margin is not None, f"node{j} not found"
    open(dst, "w").write("".join(json.dumps(r) + "\n" for r in recs))
    return margin


def K_ball_q(s):
    sys.path.insert(0, HERE)
    import nk_p1 as K
    return K.ball_q(s)


def b5():
    out = fresh(os.path.join(BD, "b5_pass.jsonl"))
    rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(S1_R140, out))
    open(os.path.join(BD, "b5_pass.log"), "w").write(o)
    recs = lines(out) if os.path.exists(out) else []
    check("B5a nk gate passes on S1's R140 nodes (23/23 PASS)", rc == 0 and "NK GATE: 23/23 nodes PASS" in o
          and len(recs) == 23 and all(r["cls"] == "PASS" for r in recs), f"rc {rc}; {o.strip().splitlines()[-1][:120]}")
    # A4 (finding 6): a torn last line is cut on resume, the 23 complete records are kept, nothing is recomputed
    torn = os.path.join(BD, "b5_torn.jsonl")
    open(torn, "wb").write(open(out, "rb").read() + b'{"key": "torn')
    t0 = time.time()
    rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(S1_R140, torn))
    open(os.path.join(BD, "b5_torn.log"), "w").write(o)
    check("B5t a torn last line is truncated and the run resumes to 23/23 PASS without recomputing",
          rc == 0 and "torn last line" in o and "NK GATE: 23/23 nodes PASS" in o and open(torn, "rb").read() == open(out, "rb").read()
          and time.time() - t0 < 300, f"rc {rc}; {time.time() - t0:.0f} s; {o.strip().splitlines()[-1][:100]}")
    # A4: the gate's unhashed-code guard can fail: with one engine file taken out of the code definition, the same
    # resume (all nodes done) must end with UNHASHED CODE, exit 2, not a PASS
    g = ("import sys, runpy; sys.path.insert(0, 'scripts'); import nk_p1_code as C; "
         "C.FILES = tuple(f for f in C.FILES if f != '_nve_lower.py'); sys.argv = ['nk_gate.py']; "
         "runpy.run_path('scripts/nk_gate.py', run_name='__main__')")
    rc, o = run([PY314, "-I", "-u", "-c", g], gate_env(S1_R140, out))
    check("B5u the gate's unhashed-code guard: an engine file outside the definition gives exit 2, UNHASHED CODE",
          rc == 2 and "UNHASHED CODE" in o, f"rc {rc}; {o.strip().splitlines()[-1][:100]}")
    for factor, tag in ((10, "10x"), (1.5, "1.5x")):
        tam = os.path.join(BD, f"b5_nodes_{tag}.jsonl")
        margin = plant_shift(S1_R140, tam, 1, factor)
        print(f"  plant {tag}: the engine value lies {float(margin):.4f} radii outside the planted ball (exact)", flush=True)
        outj = fresh(os.path.join(BD, f"b5_{tag}.jsonl"))
        rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(tam, outj))
        open(os.path.join(BD, f"b5_{tag}.log"), "w").write(o)
        check(f"B5 plant {tag}: node 1's F shifted {tag} its radius is a MISS (exit 2)", rc == 2 and "MISS at" in o
              and o.count("|node1") >= 1, f"rc {rc}; {o.strip().splitlines()[-1][:140]}")
    outj = fresh(os.path.join(BD, "b5_low.jsonl"))
    rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(S1_R140, outj, NKG_LOW="base"))
    open(os.path.join(BD, "b5_low.log"), "w").write(o)
    check("B5 floor check can fail: base standing in for T2 reads ENGINE-UNRESOLVED (exit 6) at node 0", rc == 6
          and "ENGINE-UNRESOLVED at" in o and "|node0" in o, f"rc {rc}; {o.strip().splitlines()[-1][:140]}")


def b9():
    """The simulated test of nk_p1's top level (A2): scripts/nk_p1_b9.py, cases (i)-(v); each of its checks is
    carried over here, and its own RESULT line must read PASS."""
    rc, o = run([PY313, "-I", "-u", os.path.join(HERE, "nk_p1_b9.py")], dict(os.environ, NVE_SPIN="9/10"))
    open(os.path.join(BD, "b9.log"), "w").write(o)
    import re
    for ln in o.splitlines():
        m = re.match(r"^(B9\(.*): (PASS|FAIL)  \((.*)\)$", ln)     # the name itself may contain ": "
        if m:
            check(m.group(1), m.group(2) == "PASS", m.group(3)[:160])
    check("B9 RESULT PASS, rc 0", rc == 0 and "b9 RESULT: PASS" in o, f"rc {rc}; {o.strip().splitlines()[-1][:80] if o.strip() else ''}")


def b10():
    """A4 (findings 1, 2): ONE definition of the code that runs, used by the stamp and the code hash."""
    sys.path.insert(0, HERE)
    import nk_p1_code as C
    import nk_p1 as K
    base = C.codehash()
    check("B10a nk_p1.codehash is nk_p1_code.codehash", K.codehash() == base, base)
    tmp = os.path.join(BD, "b10_tree")
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    for f in C.FILES:
        shutil.copy2(os.path.join(HERE, f), tmp)
    same = C.codehash(tmp) == base
    changed = []
    for f in C.FILES:
        p = os.path.join(tmp, f)
        b0 = open(p, "rb").read()
        open(p, "wb").write(b0 + b"\n# b10\n")
        changed.append(C.codehash(tmp) != base)
        open(p, "wb").write(b0)
    shutil.rmtree(tmp)
    check(f"B10b an edit to ANY of the {len(C.FILES)} files changes the code hash (and an unedited copy does not)",
          same and all(changed), f"copy equal {same}; changed {sum(changed)}/{len(changed)}")
    env = dict(os.environ, **ENVS1, R1_FLOATS="route1_floats_prod_3_10.json", R1_RHOS="4", R1_MODE="Fk2",
               R1_TOLMODE="rel", NK_NT="140", NK_NW="190")
    rc1, o1 = run([PY313, "-I", "-u", "scripts/nk_v6.py", "stamp"], env)
    rc2, o2 = run([PY313, "-I", "-u", "scripts/nk_v6p1.py", "stamp"], env)
    nk, p1 = (o1.split() or ["?"])[0], (o2.split() or ["?"])[0]
    want = hashlib.sha256(nk.encode() + base.encode()).hexdigest()[:16]
    check("B10c nk_v6p1's stamp = sha256(nk_v6's stamp, the code hash): the stamp moves with every listed file",
          rc1 == 0 and rc2 == 0 and p1 == want, f"stamp {p1}, recomputed {want}")
    probes = {"nk_v6p1 (PY313)": (PY313, "import nk_v6p1"), "nk_p1 (PY313)": (PY313, "import nk_p1"),
              "nk_gate (PY314)": (PY314, "import nk_gate"), "floats (PY314)": (PY314, "import _nve_spin_scan")}
    for nm, (py, imp) in probes.items():
        rc, o = run([py, "-I", "-c", f"import sys; sys.path.insert(0, 'scripts'); {imp}; import nk_p1_code as C; "
                     "print('EXTRA', C.unhashed())"], dict(env, NODES="x", FLOATS="x", OUTJ="x", R1_CODE="x"))
        check(f"B10d {nm}: every local module it loads is in the definition", rc == 0 and "EXTRA []" in o,
              o.strip().splitlines()[-1][:120] if o.strip() else f"rc {rc}")
    g = ("import sys, runpy; sys.path.insert(0, 'scripts'); import nk_p1_code as C; "
         "C.FILES = tuple(f for f in C.FILES if f != '_nve_route1_proto.py'); sys.argv = ['nk_v6p1.py', 'stamp']; "
         "runpy.run_path('scripts/nk_v6p1.py', run_name='__main__')")
    rc, o = run([PY313, "-I", "-u", "-c", g], env)
    check("B10e nk_v6p1's exit guard can fail: the Arb arithmetic outside the definition gives exit 4, UNHASHED CODE",
          rc == 4 and "UNHASHED CODE" in o, f"rc {rc}; {o.strip().splitlines()[-1][:100] if o.strip() else ''}")


def b8():
    one = os.path.join(BD, "b8_node0.jsonl")
    open(one, "w").write(json.dumps(next(r for r in lines(S1_R140) if r["key"].endswith("|node0"))) + "\n")
    outj = fresh(os.path.join(BD, "b8.jsonl"))
    rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(one, outj))
    open(os.path.join(BD, "b8.log"), "w").write(o)
    r = lines(outj)[0] if os.path.exists(outj) and lines(outj) else {}
    rb, rq = r.get("readback", {}), r.get("requested", {})
    want = {"T2": dict(K=[110], dps=[70], step=["0.2"], D=90), "T3": dict(K=[140], dps=[90], step=["0.15"], D=110)}
    ok = rc == 0 and r.get("cls") == "PASS" and all(
        rb[s]["K"] == want[s]["K"] and rb[s]["dps"] == want[s]["dps"] and rb[s]["step"] == want[s]["step"]
        and rb[s]["D"] == want[s]["D"] and rb[s]["NW"] == rb[s]["NW_expected"] and rq[s] == want[s] for s in ("T2", "T3"))
    check("B8a settings read back from inside the engine equal T2 and T3", ok, f"rc {rc}; read-back {rb}")
    outj = fresh(os.path.join(BD, "b8_sabotage.jsonl"))
    rc, o = run([PY314, "-I", "-u", "scripts/nk_gate.py"], gate_env(one, outj, NKG_SABOTAGE="keepK"))
    open(os.path.join(BD, "b8_sabotage.log"), "w").write(o)
    check("B8b a mismatched request (T3 asked, step order left at 50) is refused", rc == 2 and "READBACK REFUSED" in o,
          f"rc {rc}; {o.strip().splitlines()[-1][:140]}")


# ------------------------------------------------------------------------------------------------------------ B6, B7
def b6():
    sys.path.insert(0, HERE)
    import nk_p1 as K
    allt = {k: True for k in K.ITEMS}
    oc, miss = K.outcome_for(allt)
    check("B6a all items present -> CERTIFIED", oc == "CERTIFIED" and miss == [], f"{oc} {miss}")
    for k in K.ITEMS:
        oc, miss = K.outcome_for(dict(allt, **{k: False}))
        check(f"B6 missing {k} -> UNCONTROLLED naming it", oc == "UNCONTROLLED" and miss == [k], f"{oc} {miss}")
    oc, miss = K.outcome_for(dict(allt, nesting_ok="n/a"))
    check("B6b nesting n/a -> CERTIFIED", oc == "CERTIFIED", f"{oc} {miss}")
    oc, miss = K.outcome_for(dict(allt, gate_pass="n/a"))
    check("B6c n/a is accepted only for nesting", oc == "UNCONTROLLED" and miss == ["gate_pass"], f"{oc} {miss}")
    saved = K.BATTERIES
    K.BATTERIES = os.path.join(BD, "no_such_file.json")
    a = K.batteries_ok()
    K.BATTERIES = os.path.join(BD, "wrong_hash.json")
    json.dump(dict(codehash="0" * 16, all_pass=True), open(K.BATTERIES, "w"))
    b = K.batteries_ok()
    K.BATTERIES = saved
    check("B6d batteries_ok False without the file and for a wrong code hash", a is False and b is False, f"{a} {b}")
    rc, o = run([sys.executable, "-I", "scripts/_nve_route1_production_test.py"], dict(os.environ))
    open(os.path.join(BD, "b6_u5.log"), "w").write(o)
    check("B6e the production driver's simulated test (U5), unchanged", rc == 0, f"rc {rc}; {o.strip().splitlines()[-1][:120]}")
    # B6f (A4, finding 4): a gate record certifies only at the registered T2 / T3 with a matching read-back. The real
    # records are pass 1's B5a gate output (committed in ddafe78, made at the registered settings).
    real = lines(os.path.join(NKD, "p1_batteries_pass1_703a800", "b5_pass.jsonl"))
    check("B6f every real gate record (pass 1, B5a, 23) passes the registered-settings check",
          len(real) == 23 and all(K.gate_record_at_registered(x) for x in real), f"{len(real)} records")
    x = real[0]
    bad = {"T2 at the base setting": dict(x, settings=dict(x["settings"], T2=[50, "0.35", 50, 50])),
           "read-back K differs": dict(x, readback=dict(x["readback"], T3=dict(x["readback"]["T3"], K=[50]))),
           "read-back NW not the implied order": dict(x, readback=dict(x["readback"], T2=dict(x["readback"]["T2"], NW=1))),
           "no read-back": {k: v for k, v in x.items() if k != "readback"}}
    for nm, rec in bad.items():
        check(f"B6f a gate record with {nm} fails the check", K.gate_record_at_registered(rec) is False)


def b7(spin):
    os.environ["NVE_SPIN"] = spin
    sys.path.insert(0, HERE)
    import nk_p1 as K
    if spin == "3/10":
        check("B7a S1: phase 0's R140 balls inside the R70 balls", K.nesting(dict(seg="1/640..1/320", nodef=S1_R140)) is True)
        r70 = {r["key"]: r for r in lines(S1_R70)}

        def plant(name, edge_off):
            """node5's F real part replaced by the point (R70 ball's upper edge + edge_off(R70 radius, R140 radius))."""
            recs = lines(S1_R140)
            for r in recs:
                if r["key"].endswith("|node5"):
                    lo70, hi70 = K.ball_q(r70[r["key"]]["F"][0])
                    lo, hi = K.ball_q(r["F"][0])
                    r["F"][0] = qdec(hi70 + edge_off((hi70 - lo70) / 2, (hi - lo) / 2))
            bad = os.path.join(BD, name)
            open(bad, "w").write("".join(json.dumps(r) + "\n" for r in recs))
            return bad
        bad = plant("b7_planted.jsonl", lambda r70rad, rad: 2 * r70rad)     # mid + 3 R70 radii, as before
        check("B7b a ball moved outside its R70 ball is caught", K.nesting(dict(seg="1/640..1/320", nodef=bad)) is False)
        # B7e (A2): containment must be exact. A point just outside the R70 ball, by 10 of the node's R140 radii
        # (about 4e-28, against R70 radii near 6e-9), must be refused. The former float-ball test (python-flint arb at
        # its default 53 bits) accepted it; that is checked too, so this test is shown to discriminate.
        near = plant("b7_planted_near.jsonl", lambda r70rad, rad: 10 * rad)
        check("B7e a point 10 R140 radii outside its R70 ball is caught (exact containment)",
              K.nesting(dict(seg="1/640..1/320", nodef=near)) is False)
        from flint import arb
        a = next(r for r in lines(S1_R70) if r["key"].endswith("|node5"))["F"][0]
        b = next(r for r in lines(near) if r["key"].endswith("|node5"))["F"][0]
        check("B7e control: the former 53-bit arb containment accepts that point (so B7e discriminates)",
              arb(a).contains(arb(b)), f"arb({a}).contains(arb({b[:40]}...))")
        check("B7c no order-70 record -> n/a", K.nesting(dict(seg="1/320..1/160", nodef=S1_R140)) == "n/a")

        # B7f (A4, finding 5, option (a)): nodes are matched by exact position j/n, not by key.
        def renumber(name, f, src=S1_R140):
            """A copy of src (n=22) with node j renamed by f(j) -> (n', j') or None (dropped)."""
            out = []
            for r in lines(src):
                if "|node" in r["key"]:
                    pre, rest = r["key"].split("|n=")
                    m = f(int(rest.split("|node")[1]))
                    if m is None:
                        continue
                    r = dict(r, key=f"{pre}|n={m[0]}|node{m[1]}")
                out.append(r)
            p = os.path.join(BD, name)
            open(p, "w").write("".join(json.dumps(r) + "\n" for r in out))
            return p
        for nm, f, want, wantn in (("n=44 with node 2j (the same positions)", lambda j: (44, 2 * j), True, 23),
                                   ("n=11 with the even nodes only (positions j/22 = (j/2)/11)",
                                    lambda j: (11, j // 2) if j % 2 == 0 else None, True, 12),
                                   ("no node at a common position (inner nodes renamed onto n=23)",
                                    lambda j: (23, j) if 0 < j < 22 else None, False, 0)):
            info = {}
            got = K.nesting(dict(seg="1/640..1/320", nodef=renumber(f"b7_{nm.split()[0]}.jsonl", f)), info)
            check(f"B7f {nm}: {want}{', not n/a' if want is False else ''}, {wantn} nodes compared",
                  got is want and info.get("compared") == wantn, f"{got}; compared {info.get('compared')}")
        info = {}
        check("B7f no order-70 record: n/a, compared None",
              K.nesting(dict(seg="1/320..1/160", nodef=S1_R140), info) == "n/a" and info.get("compared") is None)
        p44 = renumber("b7_n44_planted.jsonl", lambda j: (44, 2 * j), src=bad)
        check("B7f the B7b plant, renumbered to n=44, is still caught", K.nesting(dict(seg="1/640..1/320", nodef=p44)) is False)
    else:
        check("B7d S2: phase 0's R140 balls inside the R70 balls", K.nesting(dict(seg="1/160..1/80", nodef=S2_R140)) is True)


# ------------------------------------------------------------------------------------------------------------ all
def all_():
    os.makedirs(BD, exist_ok=True)
    sys.path.insert(0, HERE)
    import nk_p1 as K
    ch = K.codehash()
    res, t0 = {}, time.time()
    for name in ("b6", "b7_3_10", "b7_9_10", "b9", "b10", "b8", "b1", "b2", "b3", "b4", "b4synth", "b5"):
        t = time.time()
        rc, o = run([PY313, "-I", "-u", os.path.abspath(__file__), name], dict(os.environ))
        open(os.path.join(BD, f"{name}.out"), "w").write(o)
        res[name] = rc == 0
        print(f"== {name}: {'PASS' if rc == 0 else 'FAIL'} (rc {rc}, {time.time() - t:.0f} s)", flush=True)
        print("\n".join("   " + l for l in o.strip().splitlines() if ": PASS" in l or ": FAIL" in l), flush=True)
    allp = all(res.values())
    json.dump(dict(codehash=ch, all_pass=allp, results=res, sec=round(time.time() - t0),
                   when=time.strftime("%F %T")), open(K.BATTERIES, "w"), indent=1)
    print(f"BATTERIES B1-B10: {'ALL PASS' if allp else 'FAIL'} {res}; code hash {ch}", flush=True)
    return 0 if allp else 1


if __name__ == "__main__":
    os.makedirs(BD, exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "all":
        sys.exit(all_())
    if cmd.startswith("b7_"):
        b7(cmd[3:].replace("_", "/"))
    else:
        dict(b1=b1, b2=b2, b3=b3, b4=b4, b4synth=b4synth, b5=b5, b6=b6, b8=b8, b9=b9, b10=b10)[cmd]()
    print(f"{cmd} RESULT:", "PASS" if RES and all(RES) else "FAIL", f"({sum(RES)}/{len(RES)})")
    sys.exit(0 if RES and all(RES) else 1)
