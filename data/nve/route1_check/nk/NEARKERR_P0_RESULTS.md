# Near-Kerr phase 0: results (2026-12-02; graded against NEARKERR_P0_REGISTRATION.md, committed before any run)

A diagnosis only. **Nothing here is a certificate.** The two R140 verdicts print "OUTCOME: CERTIFIED", but they were
run without the full controls and without the verify batteries at order 140, and S1's engine gate missed. Phase 1
needs its own registration and the Bridge's go.

**Environment:** the Mac, Python 3.13.12, python-flint 0.9.0 (the `b2fix` tree's .venv313). The engine gate and its
error estimate ran under the main tree's .venv (mpmath). Launched through `tools/guarded_launch.sh` and the niced-CPU
gate. Stage A started 2026-12-01 23:55:35 (niced fleet CPU 4.77 + 4 ≤ 9) and stage B finished 2026-12-02 04:01:54.
The probe rerun ran 04:03:23–04:37:24 (7.86 + 1 ≤ 9). Every run finished before the 06:00 stop.

**A runner error, and its fix.** `nk_p0.sh` read the worst node's index with `awk '{print $3}'`. That field is the
literal word "j", so every single-node probe and the gate-error estimate exited on `int('j')`. The failures are in
`logs/probes_S*.log`. Stage A, both engine gates and C2 were unaffected.
- The fix, `nk_p0b.sh`, was committed before its launch. It reads field 4 and reruns only the probe lines, adding the
  (70, 190) and (140, 190) single-node baselines. Its logs are `logs/probesB_S*.log`.

## Controls
| control | registered test | measured | grade |
|---|---|---|---|
| C1 reproduce, S1 | 3.027e-02 / 4.183e-02 / ['f'] / NOT_CERTIFIED, exact | 3.027e-02 / 4.183e-02 / ['f'] / not_certified (VJSON) | **PASS** |
| C1 reproduce, S2 | 2.676e-03 / 1.285e-02 / ['f'] / NOT_CERTIFIED, exact | 2.676e-03 / 1.285e-02 / ['f'] / not_certified | **PASS** |
| C2 must-shrink (E19 L0_0) | 6.38e-7 at order 70; fall ≥ 1e15 by 140 | 6.38e-7 → 3.85e-28 (fall 1.66e21) | **PASS** |
| C3 must-not-shrink (S1 worst node j 19) | validity: r(70, NW 40) ≥ 10 × r(70, NW 190) | r(70, 40) = r(70, 190) = 3.0109e-02 (ratio 1) | **COULD NOT BE BUILT** (validity fails) |

- C3's ratio is not read, per the registration. NW = 40 at S2 refused ("no admissible disc at 1.2639"); C3 was
  registered at S1 only.
- **The Laurent share takes C3's role.**
  - S1: r(140, NW 190) = r(140, NW 250) = 1.5486e-23. The Laurent order is not the limit at 140.
  - S2: r(140, NW 190) = 8.2433e-06 and r(140, NW 250) = 5.3761e-12, a 1.5e6× shrink. **The Laurent order co-limits at
    140 at S2.** Phase 1 there needs NW raised as well.

No control misbehaved, so phase 0 has a reading.

## Readings (r = the verdict's "largest radius of F/k²")
| segment | r(70) | r(140) | r(70)/r(140) | reading |
|---|---|---|---|---|
| S1 = 3/10, [1/640, 1/320] | 3.027e-02 | 2.737e-23 | 1.11e21 | **PASS** |
| S2 = 9/10, [1/160, 1/80] | 2.676e-03 | 1.340e-05 | 199.7 | **PASS** (≥ 100), with the Laurent caveat |

- **Three-point scaling at the worst node** (N100: order 70 / 100 / 140, NW 190):
  - S1, j 19: 3.0109e-02 / 1.3236e-11 / 1.5486e-23.
  - S2, j 20: 2.0326e-03 / 8.2433e-06 / 8.2433e-06. The radius is identical at 100 and 140, so from about order 100
    the floor at S2 is the Laurent order NW = 190, not the Taylor order. With NW 250 at order 140 it is 5.3761e-12.
- **Reported, not used to move a reading:**
  - The smallest |F/k²| is 5.384e-02 (S1) and 1.578e-02 (S2) at order 140.
  - The e = 0 test fails on no condition at order 140, against ['f'] at order 70, for both segments.
- **Coverage:** S1 spans the whole 3/10 gap (2.79e-3, 1/320). S2 is only the top of the 9/10 gap, which runs from
  Statement A's ε_0.9 up to 1/80. Closing that gap needs a downward chain of segments, not one.

## The gate check
| segment | engine gate on the R140 nodes | reading |
|---|---|---|
| S1 | node0 misses (F, tr M1); the gate stops at its first miss | **GATE-CAPPED** |
| S2 | 21/21 inside (F radii about 1e-10, NW-limited) | **holds** |

**The registered error estimate (dps 50 against dps 80) does not explain S1's miss.** It reads F 3.7e-50, tr M0
1.6e-51 and tr M1 8.7e-50 at S1 j 19, and similar at S2 j 20. The miss at S1 node0, measured from the gate's record
against the R140 ball, is:

| quantity | \|engine − Arb midpoint\| | Arb radius |
|---|---|---|
| F, imaginary part | 4.65e-29 | 3.48e-29 |
| F, real part (inside) | 6.1e-30 | 4.44e-29 |
| tr M1, real part | 9.98e-23 | 4.64e-33 |
| tr M1, imaginary part | 4.42e-23 | 4.27e-33 |

(The gate record stores engine values to 30 significant digits, so distances near 1e-30 relative are print limits.)

- The disagreement is about 1e-22 relative in both F and tr M1. A change of working precision does not move it, so it
  is not rounding.
- **Two explanations are open:**
  1. **A method-error floor in the 50-digit engine** (truncation or step tolerance in `LauA`, which a dps change does
     not touch). This fits B2-5's finding that the region-B 50-digit engine is good to about 1e-23.
  2. **An Arb enclosure that excludes the true value at the 1e-22 level.**
- **Evidence for (1), which is not a proof:**
  - Every order-140 ball, at all 23 S1 nodes (F, tr M0, tr M1), lies inside its order-70 ball.
  - The engine's values lie inside the order-70 balls.
  - The relative size is the same across quantities.
- **Not decided here.** Deciding it means tightening the engine's method knobs, which is new work for the Bridge to
  rule on. The registered dps 50 against 80 estimate was the wrong instrument for an engine's method error; that is
  recorded as a lesson.

## Prediction against outcome
- **PASS:** predicted 65% per segment. Both segments PASS. At S2 the margin is small (199.7 against a threshold of
  100), and the floor moves to the Laurent order.
- **The gate holding at order 140:** predicted about 50%. It held at S2, where the balls stayed wide, and missed at S1.

## Files
- **Verdicts:** `data/nve/eps/route1_seg_verdict_nk_*` (4).
- **Node records:** `route1_seg_nodes_nk_*`.
- **Other records:** `route1_seg_nk_*` (.out, rows, dqck), `route1_seg_M_nk_*`.
- **Gate records:** `nk/gate_R140_S*.jsonl`.
- **Logs:** `nk/logs/`, force-added because `*.log` is ignored.

## Amendment A1 result: the S1 engine floor (2026-12-02; registered in 1decdf0, code d21568a, both committed before the run)

**READING: METHOD-FLOOR**, reading (a). The S1 gate miss came from the 50-digit engine's own method floor, not from
the Arb enclosures.
- **Run:** 1 core, launched 04:43:41 (niced fleet CPU 7.87 + 1 ≤ 9) through the launch guard; finished 05:22:45.
  Environment: the main tree's .venv (mpmath). Log: `logs/a1.log`. Records: `engine_floor_S1.jsonl`.
- **Control 1 (node 0), PASS:** d1 = |T1 − base| = 4.796e−23 (≥ 1e−24), and d2 = |T2 − T1| = 1.763e−48 < d1.
- **Control 2, PASS:** the T2 engine lies inside every R70 ball (F, tr M0, tr M1) at all 23 nodes.
- **Per node (T2 against R140):** INSIDE 23, CONVERGED-OUTSIDE 0, UNCONVERGED 0.
  - d1 runs from 4.796e−23 to 4.808e−23 across the nodes, and d2 from 1.763e−48 to 1.772e−48.
- **Also printed:** the base engine (the gate as it ran) lies outside the R140 ball at every one of the 23 nodes. Had
  the gate not stopped at its first miss, it would have missed everywhere at order 140.
- **Prediction:** METHOD-FLOOR at 85%. Observed. Base's floor of about 4.8e−23 matches the registered estimate of
  the per-step truncation (0.35^50 ≈ 1.6e−23). T1's change of about 1.8e−48 matches its predicted 7e−49 in order of
  magnitude.
- **What it means for phase 1:**
  - At order 140, the two-implementation gate needs the engine at T2-like settings: Taylor order per step 110, step
    0.20, Laurent target 90 digits, dps 70. This is the same engine code, with only its method settings changed.
  - Its independence from the Arb path is unchanged: they share only the c0'' formula and the lasso vertices, as the
    gate's docstring states.
  - Whether the gate may run at these settings is the Bridge's ruling, in the phase 1 registration.
