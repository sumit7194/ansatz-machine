"""Grading of Fable's c3 answer (brief fable_briefs/2026-12-02_ansatz.md, sha256 1f3228cf...0afa, approved by the
Bridge; grading plan data/nve/fable_c3/GRADING.md): the 50-digit monodromy engine's side.
For one spin (NVE_SPIN, E = 4/5) and circle radius C3_R0: F(k) = tr[M1, M0] - 2 by the same region-A pipeline as
scripts/_nve_c2_engine_check.py (circle R0, capsule lasso round r+, p+, based at R0; 50 digits), at the NP points
k_j = rho exp(2 pi i j / NP) for each rho in C3_RADII (comma-separated, exact rationals or decimals).
Per radius: the Cauchy means c2 ~ mean F/k^2, c3 ~ mean F/k^3, c4 ~ mean F/k^4 (aliases c_{n+NP} rho^NP), and every
F(k_j) at full precision (for the remainder test 3). One jsonl row per point, one per radius summary, appended to
data/nve/fable_c3/engine_<spin>.jsonl. Declared peak < 300 MB; guard 1.5 GB (pause, not abort); 1 core, nice 10.
    NVE_SPIN=9/10 C3_R0=1.26391 C3_RADII=1/50,1/200,1/80,0.0236 C3_NP=16 python -I -u scripts/fable_c3_engine.py"""
import json
import os
import resource
import signal
import sys
import time

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _nve_spin_scan as S      # noqa: E402  (sets mp.dps = 50, E = 4/5, spin from NVE_SPIN)

R0 = mp.mpf(os.environ["C3_R0"])
RADII = [mp.mpf(int(r.split("/")[0])) / int(r.split("/")[1]) if "/" in r else mp.mpf(r)
         for r in os.environ["C3_RADII"].split(",")]
NP = int(os.environ.get("C3_NP", "16"))
OUTD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nve", "fable_c3")
OUT = os.path.join(OUTD, f"engine_{S.TAG}.jsonl")


def guard():
    """No job-ending caps (standing rule): over the declared guard the job PAUSES itself (SIGSTOP) and says so."""
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 1.5 * 1024**3:
        print("PAUSE: memory over the 1.5 GB guard; stopping myself (SIGCONT resumes)", flush=True)
        os.kill(os.getpid(), signal.SIGSTOP)


def s(x):
    return mp.nstr(x, 45)


def emit(row):
    with open(OUT, "a") as fh:
        fh.write(json.dumps(row) + "\n")


t0 = time.time()
lau = S.LauA(R0)
st = S.kerr_points()


def one(k, step="0.35"):
    pr, outer, extras = lau.state(k, st)
    lasso, g = lau.loops(pr, outer, extras)
    r = lau.evaluate(pr, outer, extras, lasso, step=step)
    return r, g


emit(dict(kind="start", spin=S.SPIN, R0=s(R0), radii=[s(r) for r in RADII], NP=NP, dps=mp.mp.dps,
          time=time.strftime("%F %T")))
for rho in RADII:
    Fs, ks = [], []
    for j in range(NP):
        k = rho * mp.expj(2 * mp.pi * j / NP)
        r, g = one(k)
        Fs.append(r["F"]); ks.append(k)
        emit(dict(kind="point", spin=S.SPIN, rho=s(rho), j=j, k=[s(k.real), s(k.imag)],
                  F=[s(r["F"].real), s(r["F"].imag)], geometry_ok=g["ok"], t=round(time.time() - t0, 1)))
        print(f"  rho={mp.nstr(rho, 6)} j={j} F={mp.nstr(r['F'], 15)} geo {g['ok']} ({time.time() - t0:.0f}s)", flush=True)
        guard()
    rs, _ = one(ks[1], step="0.2")
    cn = {n: mp.fsum(F / k**n for F, k in zip(Fs, ks)) / NP for n in (1, 2, 3, 4)}
    row = dict(kind="radius", spin=S.SPIN, rho=s(rho), NP=NP,
               c1=[s(cn[1].real), s(cn[1].imag)], c2=[s(cn[2].real), s(cn[2].imag)],
               c3=[s(cn[3].real), s(cn[3].imag)], c4=[s(cn[4].real), s(cn[4].imag)],
               step_control=mp.nstr(abs(Fs[1] - rs["F"]) / abs(Fs[1]), 3), t=round(time.time() - t0, 1),
               peak_MB=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
    emit(row)
    print(f"RADIUS rho={mp.nstr(rho, 6)}: c2 {mp.nstr(cn[2], 15)} c3 {mp.nstr(cn[3], 15)} step {row['step_control']}",
          flush=True)
emit(dict(kind="done", spin=S.SPIN, t=round(time.time() - t0, 1)))
print(f"DONE {time.time() - t0:.0f}s", flush=True)
