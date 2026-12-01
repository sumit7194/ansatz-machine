# Near-Kerr gaps, phase 0: is the "evaluator's floor" the walk's Taylor order? (2026-12-01; the Bridge's GO; committed BEFORE any code or run)

**Why.** These are the two small-k gaps stated in the published theorem's coverage:
- spin 3/10: (2.79e−3, 3.125e−3);
- spin 9/10: (ε_a, 1.25e−2).

Both route-(i) downward chains stopped on the **radius-limited rule**:
- 3/10, [1/640, 1/320]: the largest node radius of F/k² was 3.027e−02 against a smallest |F/k²| of 4.183e−02
  (`air_prod_3_10/.../route1_prod_3_10.out`, state record);
- 9/10, [1/160, 1/80]: 2.676e−03 against 1.285e−02 (`air_prod_9_10/.../route1_prod_9_10.out`).

The records called this "the Arb evaluator's floor". In region B, B2-4 measured that this evaluator's ball width is
Taylor truncation (order NT = 70), falling as 2^−(NT−70). **Phase 0 tests whether the same is true in region A at
these two segments.** It is a diagnosis only. Nothing here is a certificate, and phase 1 needs its own registration
and go.

**What runs** (the Mac, 1 core per process, at most 4 at once, through the launch guard and the load gate). A new
wrapper, `scripts/nk_v6.py`, runs the PRODUCTION's own v6 `prove` and `verdict`, unchanged, for a stated segment:
- It sets only `V.NT`, and for one control `V.NW`; both are v2 module globals read at call time.
- It writes every record under its own stamp, sha256(production CODE, the wrapper's bytes, NT, NW)[:16], so no
  production record is read or overwritten.
- Segments and environment, exactly as the productions ran them (`_nve_route1_production.py`):

| segment | NVE_SPIN | R1_R0 | R1_KC | R1_HALF | R1_MODE | R1_FLOATS |
|---|---|---|---|---|---|---|
| S1 = [1/640, 1/320] | 3/10 | 1.1492 | 3/1280 | 1/1280 | Fk2 | route1_floats_prod_3_10.json |
| S2 = [1/160, 1/80] | 9/10 | 1.2639 | 3/320 | 1/320 | Fk2 | route1_floats_prod_9_10.json |

  Common to both: R1_RHOS=4, R1_TOLMODE=rel, no R1_FULLCTL (as the production's chain verdicts ran).
- The two floats files are copied from `air_prod_*/data/nve/eps/` into `data/nve/eps/`, byte-identical (checked).
- **Code identity:** the route-(i) files (proto, v2–v6, engine gate, production, floats) are byte-identical between the
  3/10 production's commit 8d94f79 and this registration's parent (`git diff` empty).
- **Interpreter:** this Mac's Python 3.13.12 with python-flint 0.9.0, the same python-flint as the productions'
  (Python 3.13.18). Python's version does not enter the Arb arithmetic, but it does enter v6's CODE stamp, so that
  stamp will differ from the production's. Code identity is checked by git instead.

**Runs:**
- **R70(S1), R70(S2):** NT = 70, NW = 190, the production setting. These are the reproduce control.
- **R140(S1), R140(S2):** NT = 140, NW = 190. These are the measurement.
- **N100:** NT = 100, NW = 190, at the worst node only (the node with the largest radius of F/k² in R70), per
  segment. This gives a three-point scaling.

**The measured quantity:** r(NT) = the verdict's "node balls: largest radius of F/k²" line, which v6 prints and
which is exactly the stop rule's quantity. Also reported, never used to move a reading: the smallest |F/k²|, the e = 0
test (`conditions failing even at e = 0`), and the OUTCOME.

## Readings, per segment, stated before any data
- **PASS:** r(70) / r(140) ≥ 100.
- **PARTIAL:** 10 ≤ r(70) / r(140) < 100. It is reported, and the choice goes to the Bridge.
- **KILL:** r(70) / r(140) < 10. Stop, report what the floor is (from the controls and the Laurent share), and no phase 1
  for that segment.
- **NO READING:** if any control below misbehaves, phase 0 as a whole has no reading.

Phase 1 is proposed only for a segment that PASSES, and only with a separate go.

## Controls (each can fail)
- **C1, reproduce (NO READING if it fails).** R70 must reproduce the recorded figures, at the precision they were
  recorded:
  - S1: largest node radius of F/k² **3.027e-02**, smallest |F/k²| **4.183e-02**, e = 0 failing ['f'], NOT_CERTIFIED;
  - S2: **2.676e-03**, **1.285e-02**, ['f'], NOT_CERTIFIED.
  - **Tolerance: exact at the recorded 4 significant digits.** The run is deterministic (Arb at 256 bits, identical
    code bytes, the same python-flint), so the method predicts bit-identical balls. The recorded digits must match
    exactly, and any difference means NO READING.
- **C2, must-shrink.** At region-B node E19 L0_0 (centre; spin 3/5), B2-4 measured the F ball's real-part radius
  as 6.38e−7 at NT = 70 and 3.85e−28 at NT = 140 (`m1hp/diag/m1_radius_probe_E19_L0_0.out`).
  - Rerun with `m1hp/diag/m1_radius_probe.py` at NT = 70 and 140. It must reproduce 6.38e−7 at 70 (exactly, at the
    printed digits) and fall at least 1e15× by 140.
  - This shows the harness reads ball widths correctly. A failure means NO READING.
- **C3, must-not-shrink.** At S1's worst node, set the Laurent order low, NW = 40, so that the field's Laurent tail,
  not the Taylor order, should set the width. Then:
  - r(NT 70, NW 40) / r(NT 140, NW 40) must be **< 3**: the radius stays put when only NT rises.
  - **Validity condition** (decided before the ratio is read): r(NT 70, NW 40) ≥ 10 × r(NT 70, NW 190), i.e. NW = 40
    really is Laurent-limited.
  - If NW = 40 refuses or errors, or the validity condition fails, then **C3 could not be built honestly.** That is
    reported as such, and the Laurent-share printout below takes its role.
  - If C3 is valid and the ratio is ≥ 3, the harness is reading the wrong knob: NO READING.
- **The Laurent share** (always printed; it is C3's stand-in if C3 cannot be built). At each segment's worst node,
  compare r(NT 140, NW 190) with r(NT 140, NW 250).
  - **How it is read:** if raising NW to 250 shrinks r(140) by ≥ 2×, the Laurent order co-limits at NT = 140. Phase 1
    would then need NW raised too, which is reported.
  - If it shrinks by < 2×, the Laurent order is not the limit at 140.

## The gate check, stated numerically
The region-A engine gate (`_nve_route1_engine_gate.py`, mp.dps 50, its own engine, unchanged) runs on each R140
node file.
- **"The gate holds"** means its own criterion: every node's 50-digit value lies INSIDE the Arb ball for F, tr M0 and
  tr M1 (zero tolerance). At NT = 140 the balls may be around 1e−28 wide, so the gate holds only if the 50-digit
  engine's own error is below that.
- To read a miss, the gate's value at the worst node is also computed at mp.dps 80. The difference between dps 50 and
  80 estimates the engine's error.
- **If the gate misses at NT = 140:** the reading is **GATE-CAPPED**. It is reported, together with the engine-error
  estimate.
  - Unlike B2-5, here the node balls themselves must be tight, so B2-5's split (nodes at order 70) cannot help.
  - Phase 1 would need the gate's engine at higher precision, which changes the two-implementation rule's second
    implementation. That needs a ruling; the choice goes to the Bridge.

## Prediction, cost, stop
- **Prediction:**
  - 65% PASS for S1 and for S2: the radius falls ≥ 100×.
  - 35% the floor is elsewhere: the Laurent order, the start integrals, or the cancellation in F itself.
  - Separately, about 50% that the gate holds at NT = 140 without change.
- **Cost:** 4 verdict runs (R70 × 2 at about 15 min, R140 × 2 at about 30 min on the Mac), 6–8 single-node
  evaluations, 2 gate runs. About 1 h wall on at most 4 Mac cores, at under 200 MB each (route-(i) footprint 33 MB).
- **Stop:** pause-only, Wed 2 Dec 2026 06:00 IST.
- **Not here:** no certificate, no release, no change to the published coverage. Phase 1 has its own registration, the
  same verify batteries and gates passing at the new order, a cold non-author read, and the Bridge's go.

---

## Amendment A1 (2026-12-02, the Bridge's GO on ask 1; appended and committed BEFORE any code or run): the S1 engine floor

**The question.** At S1, the gate's 50-digit engine (`_nve_spin_scan.LauA`) and the R140 Arb balls disagree by about
1e−22 relative, at F and at tr M1. Rerunning the engine at dps 80 instead of 50 moved its values by only about 1e−50.
Two explanations are open:
- **(a)** a method floor in the engine;
- **(b)** an Arb enclosure that excludes the true value.

**A candidate cause, stated before any run.** The engine's walker (`_nve_lower.Walker` / `step`) has three method
settings:
- a Taylor order per step of KSER = 50;
- a step of 0.35 × the distance to the nearest singularity, so the per-step truncation is about 0.35^50 ≈ 1.6e−23;
- a Laurent order for c0 set by `LauA.problem` for 50 digits at |z| = R0 − 0.05.

The first two put the engine's floor near the observed disagreement. This is a prediction, not a reading.

**The three engine settings** (nothing else changes: the same loops, the same lasso from the floats file, the same
node k, the same walk from Kerr):

| setting | Taylor order per step (KSER) | step factor | Laurent target (digits at R0 − 0.05) | mp.dps |
|---|---|---|---|---|
| base (the gate as it ran) | 50 | 0.35 | 50 | 50 |
| T1 | 80 (×1.6) | 0.25 (×0.71) | 70 | 70 |
| T2 | 110 (×2.2) | 0.20 (×0.57) | 90 | 70 |

- Predicted per-step truncation: base about 1.6e−23, T1 about 7e−49, T2 below 1e−70. So T2 is limited by dps 70 rounding, and
  dps 50 against 80 already bounded the rounding at about 1e−50.
- Raising the precision at T1 and T2 keeps rounding below the method error being measured. Base-level rounding is
  already measured, so it does not confuse the base → T1 change.

**Runs.** All 23 S1 node records of R140 at base, T1 and T2, through a new script, `scripts/nk_engine_floor.py`:
- It imports the gate's own engine and its own `parse_ball` / `inside` criterion.
- It sets the three settings by wrapping, not by editing: `_nve_lower.step`'s Taylor order, the `evaluate` step
  argument, and a `LauA.problem` override with the digit target.
- The production files and the gate's code are untouched.
- Each node's values are compared with its R140 ball (the target) and its R70 ball (the control).
- 1 core, niced, through `tools/guarded_launch.sh` and the niced-CPU gate (summed niced CPU + 1 ≤ 9). Estimated
  1.5–2 h. Pause-only; no cap.

**Readings, fixed in code** (the script prints them; this text and the code must agree). Notation: for node j,
d1 = |T1 − base| and d2 = |T2 − T1|, taken as the maximum over F, tr M0 and tr M1, relative to max(1, |value|).

1. **Can-it-fail control (node 0).** It needs both:
   - d1 at node 0 ≥ 1e−24, so T1 moves the engine;
   - d2 < d1 at node 0, so the changes shrink.

   If either fails, the knobs do not reach the floor: the reading is **UNRESOLVED**, it is reported, and nothing more
   is run. The script still records all nodes, because it runs node 0 first and stops at that point if this control
   fails.
2. **Second control.** The T2 engine must lie inside every node's **R70** ball for F, tr M0 and tr M1. Any miss means
   **NO READING**.
3. **Per node, at T2 against the R140 ball:**
   - **INSIDE** for all of F, tr M0 and tr M1;
   - **CONVERGED-OUTSIDE** if any quantity lies outside, with d2 < d1 for that node and the distance outside the ball
     greater than 10 × d2 (absolute);
   - otherwise **UNCONVERGED**.
4. **Overall:**
   - **METHOD-FLOOR**, reading (a): controls 1 and 2 pass, and all 23 nodes are INSIDE.
   - **ENCLOSURE-SUSPECT**, reading (b): any node is CONVERGED-OUTSIDE. Mixed cases count here, for those nodes. On
     this reading I **STOP and report to the Bridge at once**: it is a possible soundness fault in the Arb path, and it
     outranks phase 1.
   - **UNRESOLVED:** otherwise, for example some node UNCONVERGED.

**Prediction.** 85% METHOD-FLOOR, 10% UNRESOLVED (a further knob such as the Laurent order or the lasso matters),
5% ENCLOSURE-SUSPECT.

**Also in this amendment's commit**, the Bridge's mechanism for misreadable outcomes:
- `data/nve/eps/README_NEARKERR_P0.md` names the 4 phase 0 verdict files as uncontrolled diagnosis records, whatever
  their OUTCOME line says.
- Phase 1's runner will write CERTIFIED only when the batteries and controls ran and passed, and UNCONTROLLED
  otherwise. The production v6 code stays untouched.
