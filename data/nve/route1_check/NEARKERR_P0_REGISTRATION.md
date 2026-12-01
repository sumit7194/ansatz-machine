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
