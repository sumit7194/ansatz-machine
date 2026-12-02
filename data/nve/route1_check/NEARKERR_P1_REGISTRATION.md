# Near-Kerr gaps, phase 1: certify the two small-k gaps at Taylor order 140 (2026-12-02; the Bridge's GO for §6 steps 1–5, with edits E1–E6 folded in; committed BEFORE any phase 1 code)

**Status: registered.** The chain launch (§6, after P-b) needs the Bridge's separate word.

**Goal.** Close the two small-k gaps that preprint v2's theorem leaves open:
- **spin 0.3:** (2.79e−3, 1/320), covered by one segment, S1 = [1/640, 1/320];
- **spin 0.9:** (ε_0.9, 1/80), covered by the downward dyadic chain [0.1/2^m, 0.1/2^(m−1)] for m = 4, …, 10. Its
  bottom segment [1/10240, 1/5120] reaches below Statement A's ε_0.9.
  - **ε_0.9 (E4)** is the certified radius at spin 9/10, rounded down to three significant figures. Its sources:
    - `data/nve/EPS_OFFICE_CHECK.md` line 109 (the certifier's r and the rounded value);
    - `data/nve/CLAIM_FAMILY_II.md` line 72;
    - as published, `paper/main.tex` line 157 (the table of the theorem's constants).

    The literal digits are not repeated in this file only because they collide with an active blinding-check string
    of an unrelated comparison. The cold reader checks them at those lines.
  - The bottom end is 1/10240 = 9.765625e−5. This is below ε_0.9 (the tabulated value exceeds 1.0e−4), so the chain
    overlaps Statement A with no gap.

**Grounds.**
- Phase 0 (`NEARKERR_P0_RESULTS.md`): both stops are cured by the walk's Taylor order (S1 1.1e21×, S2 200×). At 0.9 the
  Laurent order co-limits from about order 100.
- A1: the S1 gate miss was the 50-digit engine's own floor, and at T2 settings the engine lies inside all 23 order-140
  balls.

**Not here:**
- No change to published coverage. If phase 1 succeeds, the coverage changes only in a preprint version 3, on Sumit's
  go through the Bridge.
- No release.
- The production v6 code, the production driver and the gate script stay byte-for-byte untouched.

## 1. What runs

**Arb side (first implementation).** The production's own v6 `prove`/`verdict`, through `scripts/nk_v6.py` as in
phase 0, at these orders:

| target | segments | walk Taylor order NT | Laurent order NW |
|---|---|---|---|
| spin 0.3 | S1 = [1/640, 1/320] (k_c 3/1280) | 140 | 190 (phase 0: NW not limiting at 140) |
| spin 0.9 | m = 4…10: [1/160, 1/80], [1/320, 1/160], …, [1/10240, 1/5120] | 140 | 250 |

- **Why NW 250 at 0.9.** In phase 0, the worst node of S2 at NW 190 gave a radius of F of 3.2e−10. That radius comes from
  the Laurent tail and does not shrink with k. The F/k² radius therefore grows like 1/k², to about 3e−2 at k ≈ 1e−4,
  against |f| ≈ 0.01. NW 250 gave a radius of F of 2.1e−16, which projects to about 2e−8 for F/k² at the bottom
  segment. The pilot (§3) measures this instead of assuming it.
- **Settings as the productions ran them:** mode Fk2, R1_RHOS=4, R1_TOLMODE=rel, R0 1.1492 (spin 0.3) and 1.2639
  (spin 0.9).
- **The floats files:**
  - 0.9's production floats file already holds k_c = 3/320, 3/2560 and 3/20480.
  - Missing k_c (3/640, 3/1280, 3/5120, 3/10240) are added by the production's floats stage, as the productions did.
    That stage uses the 50-digit engine at its registered settings; it supplies geometry and F(k_c) to steer n, not a
    bound.

**Gate (second implementation).** The same `_nve_spin_scan.LauA` engine (mpmath), at A1's T2 settings and a tighter
T3 (both given below). The per-node floor check is what licenses each node's verdict.
- They are applied by wrapping, exactly as in `nk_engine_floor.py`, in a new `scripts/nk_gate.py`. That script imports
  the gate's `parse_ball`/`inside` and keeps its rule: every node's F, tr M0 and tr M1 must lie inside the node ball,
  with zero tolerance; the first miss gives exit 2, which STOPS the run.
- **Why it stays independent of the Arb path.**
  - It is the same engine the productions used as the second implementation. Only its method settings change; no
    line of its code does.
  - It shares no code with the Arb evaluator. Shared, as the gate's docstring already states, are only the formula for
    c0'' and the lasso vertices.
  - A1 showed that at base settings it cannot resolve order-140 balls (a floor of about 4.8e−23), and that at T2 it
    converges, with T1 → T2 changes of about 1.8e−48. So T2 is the setting at which it can still check.
- **The engine's floor is measured inside phase 1, at EVERY gate node, not assumed from A1** (the Bridge,
  2026-12-02).
  - At each node the engine runs at two method settings: T2, and a tighter T3.
    - T2: Taylor order per step 110, step 0.20, Laurent target 90 digits, dps 70.
    - T3: Taylor order per step 140, step 0.15, Laurent target 110 digits, dps 90.
  - T3 is tighter than T2 in all three method settings: order, step and Laurent target (E1).
  - **The change condition (E1):** the largest change |T3 − T2| over F, tr M0 and tr M1 (real and imaginary parts)
    must be at least 100× below that node's SMALLEST ball radius. That is the smallest real or imaginary half-width
    of the three balls (the R-ball, at the segment's order), as the gate's `parse_ball` reads it.
  - **Per node:**
    - **PASS:** the change condition holds for all three, and the T3 values lie inside the ball for all three. T3 is
      the gate's value.
    - **ENGINE-UNRESOLVED:** the change condition fails. This is not a pass. It means **NO VERDICT for the segment**:
      nk_p1 records it as UNCONTROLLED with "ENGINE-UNRESOLVED at node j". The chain stops at that segment for a
      decision, without splitting, since splitting cannot cure an engine floor.
    - **MISS:** the change condition holds, but a T3 value lies outside its ball. Exit 2, the run STOPS, and it is
      reported to the Bridge at once as a possible enclosure fault (A1's ENCLOSURE-SUSPECT).
  - **What A1 does and does not say.** A1 measured |T2 − T1| ≈ 1.8e−48. That bounds T1's error, not T2's. T2's own
    error is expected to be smaller, but only the per-node T3 comparison measures it. That matters most at 0.9, whose
    circle walk is about 10× longer than 0.3's and which A1 never ran.
  - **Settings reach (E3).** Wrapping by monkeypatch can silently miss, so every gate record carries the engine settings
    read back from inside the engine at run time:
    - the Taylor order K actually received by the step routine (every call, recorded as the set of values seen);
    - the step factor of the Walker instance actually used;
    - the Laurent order NW actually used by the problem, and the digit target that produced it;
    - mp.dps at evaluation time.

    Battery B8 asserts that they equal T2 and T3. The gate itself refuses (exit 2) any node whose read-back differs
    from the setting it asked for.

**Driver.** A new `scripts/nk_p1.py`. It imports `_nve_route1_production` and passes its own stage object to
`main(S=…)`; the production supports this injection, and its simulated test uses it.
- The stage object is a subclass of the production's real stage. It changes only the commands (`nk_v6.py` in place
  of `_nve_route1_segment_v6.py`, `nk_gate.py` in place of `_nve_route1_engine_gate.py`) and the environment
  (NK_NT, NK_NW).
- The production's chain logic is used unchanged: the split rule (DMAX 2), the radius-limited stop, state and resume,
  S1/S2 (code base per record, one full-controls pass per mode), and the batch rerun with byte-identical verdicts.
- Its own plan replaces `plan()`: the segments in the table above.
- **The Bridge's mechanism.** nk_p1 writes its outcome to its own file, `nk_p1_outcome.json`. It writes CERTIFIED for
  a segment only if all of these hold:
  - the v6 verdict certified;
  - the gate PASSED at every node (T3 inside, with |T3 − T2| ≤ radius/100; no ENGINE-UNRESOLVED node);
  - the segment's mode had its full-controls pass;
  - the batch rerun was byte-identical;
  - the batteries of §2 passed on this code.

  Otherwise it writes UNCONTROLLED, with the missing items named. The verdict files' own OUTCOME lines are not
  changed, since that is production code. The README in data/nve/eps gains a phase 1 section: read `nk_p1_outcome.json`,
  not the verdict files.
- **A stronger rule than the productions.** Full controls (R1_FULLCTL=1) run on EVERY phase 1 segment, not only the
  first per mode (the Bridge's choice). The cost is in §4.

## 2. Batteries at the new order (all on the committed phase 1 code, before the production launch; each can fail)
Run through the wrappers at NT 140 (and NW 250 where the target uses it):

| id | from | test at the new order |
|---|---|---|
| B1 | u3 | Fk2 known answer on [1, 1.1] at spin 3/5 (rel tolerance, rho 4, full controls): CERTIFIED; the derived \|F\| bound ≤ min_j \|F(node_j)\| |
| B2 | u6 | F2 at the new stamps: a foreign-code record planted in the rows file and in the node file stops prove and verdict, with "F2 gate" and nothing new written; the untampered rerun is byte-identical and evaluates nothing new |
| B3 | T2–T4 | F2 on the dq checkpoint and proof JSON, F1 (a bad expansion point raises), F3 (coverage count + 1 refused before any node) through nk_v6 |
| B4 | fk2files, synth | the Fk2 bound logic (order-independent; rerun as is): n = 2 must not certify on F = c k², n = 8 must |
| B5 | gate | `nk_gate.py` passes on S1's R140 node file (23/23 PASS). It exits 2 (MISS) on a copy with one node's F shifted by 10 × its radius, and also on a near-boundary copy shifted by 1.5 × its radius (E2: zero tolerance). It reads ENGINE-UNRESOLVED, not PASS, when T2 is replaced by A1's base setting (whose change to T3 is about 4.8e−23, far above the order-140 radii): the per-node floor check must be able to fail |
| B6 | U5 | the production driver's simulated test, unchanged; plus a new simulated test of nk_p1's outcome rule: each missing item in §1's list must turn CERTIFIED into UNCONTROLLED, and all present must give CERTIFIED |
| B7 | nesting | every phase 1 node ball must lie inside the same node's order-70 ball, wherever an order-70 record exists (S1 and S2 from phase 0) |

| B8 | settings reach (E3) | for one node at each of T2 and T3, the settings read back from inside the engine (the step's K set, the Walker's step factor, the problem's NW and digit target, dps) equal the requested settings. Other direction: the read-back check refuses a deliberately mismatched request (a wrapper that requests T3 but leaves K at 50) |

A failure in any battery stops the launch. It is reported, and nothing is patched without a new commit and a rerun of
the whole battery set.

## 3. Pilot first (the bottom segment of the 0.9 chain), then the chain
- **P-a (about 25 min, 1 core).** A single-node probe at the worst node of [1/10240, 1/5120], at (NT 140, NW 250) and
  (NT 140, NW 300).
  - PASS if the radius of F/k² is ≤ 1e−3 × the node's |F/k²| at NW 250.
  - **The 1e−3 is a judgment margin, not a derived one (E5).** The Fk2 certificate needs the node radius plus the proved
    interpolation bound below |f|. At S2 that bound was 1.1e−4 against |f| ≥ 0.0158, about 7e−3 of |f|. A node radius
    100× smaller than that does not move the verdict, and 1e−3 is close to that level.
  - Otherwise NW is raised to the smallest value that passes, at most 300, and that NW is used for the whole chain.
  - If NW 300 does not pass, stop and report.
- **P-b (about 6 h, 1 core).** The full nk_p1 run of that one segment (prove, verdict with full controls, gate).
  - The chain launches only if P-b is CERTIFIED in nk_p1's sense.
  - P-b also measures the real cost per segment, which replaces §4's projection. If that projection grows by more than
    2×, I report it before the chain launches.
- **The chain.** The other six 0.9 segments and S1, at up to 4 lanes in parallel (one segment per lane). The production
  driver handles one chain at a time, so each lane runs its own nk_p1 state over a sub-plan. The final reach is
  computed over all of them.

## 4. Cost projection (from phase 0's measured times, on this Mac)

| item | per unit | units | core-hours |
|---|---|---|---|
| S1: prove + verdict (with full controls, about 2× the evaluations) + gate at T2 and T3 (about 65 s + 145 s per node × 23) | about 2.2 h | 1 | 2.2 |
| 0.9 segment: prove (about 35 min) + verdict (24 evaluations × about 670 s at NW 250 ≈ 4.5 h; full controls about 2×) + gate at T2 and T3 (21 × about 2 + 4.5 min) | about 11.5 h | 7 | 80 |
| batteries B1–B8 | | | about 5 |
| pilot P-a | | | 0.4 |
| **total** | | | **about 88 core-hours** |

- **T3's cost:** about 2.2× T2's, scaled from A1's timing, (140/110)² for the order and 0.20/0.15 for the step.
- **Wall time on 4 lanes:** about 23 h after the pilot; with P-b first, about 30 h.
- **Memory:** about 50 MB per process, measured.
- **Load:** every launch runs through `tools/guarded_launch.sh` and the niced-CPU gate (summed niced CPU + lanes ≤ 9;
  the office-day value when the Bridge relays it). Pause-only; no caps.
- This is over 12 h, so the value gate (§5) applies.

## 5. Value gate (over 12 h)

**Value.** It closes both small-k gaps that the published theorem names. After it:
- K_0.3 contains all of (0, 3];
- K_0.9 contains all of (0, 2].

The theorem's remaining "not covered" list then shrinks to (4, 30/7 − δ_a], which v1.4.1 already certifies at 0.6, and
the D_a. Nothing else in the repo's current plan buys coverage this cheaply.

**Outside view.** Reference class: route (i) production segments that were not radius-limited.
- At 0.9, 22 of 23 segments certified at depth 0. The one failure was the radius-limited S2, which phase 0 now shows is
  curable.
- At 0.6 and 0.8, the downward chains certified to below ε_a with no gap.
- Base rate for a segment certifying once its floor is lifted: high, about 90% or more. The new risks are the higher
  orders (cost) and the T2 gate. Both were measured in phase 0 and A1, but only at 0.3 for T2.

**Premortem: "phase 1 failed; why?"**
1. NW 250 is not enough at the bottom of the 0.9 chain, where k² ≈ 1e−8 amplifies the Laurent tail. Caught by P-a.
   NW ≤ 300 is allowed; beyond that, stop.
2. The gate engine at T2 and T3 is too slow on 0.9's long circle walk (about 21,000 steps against 2,000 at 0.3). P-b
   measures it. If one node takes more than 20 min for both settings together, report before the chain.
3. The interpolation bound fails at small k. In Fk2 mode, the proved bound at S2 was 1.1e−4 against |f| ≥ 0.0158. The
   ratio should hold down the chain, since |f| ≈ 0.011–0.015 across the certified segments, but this is unmeasured
   below 1/160. P-b measures it at the bottom.
4. A wrapper error: the order not reaching a stage, or stamps colliding. B2, B3 and B7 catch these, and nk_v6 asserts
   the orders before and after.
5. The batch rerun is not byte-identical at the higher orders (nondeterminism). The production's rerun check catches
   it, and the segment is then not CERTIFIED.
6. The office day starts and the core budget falls to 2 lanes. Wall time doubles; pause-only, nothing lost.

**Prediction:**
- 75%: both gaps fully CERTIFIED in nk_p1's sense;
- 15%: S1 certified, the 0.9 chain stopped partway (reach reported);
- 10%: a battery or pilot stop before the chain.

## Practices: check-ins and kill criteria (E6)
- **Check-ins with the Bridge:**
  - after P-b's report (the chain needs the Bridge's word);
  - when 25% of the chain's projected core-hours are spent (about 20 of 80). There the reach so far and the measured
    cost per segment are reported, against §4.
- **Kill (pause-only) date:** Sun 6 Dec 2026 23:59 IST, unless the Bridge re-approves. At that time every phase 1
  process of mine is paused, not killed, and reported.
- **Other stops:**
  - a battery failure stops the launch;
  - ENGINE-UNRESOLVED stops that chain for a decision;
  - a MISS stops everything and goes to the Bridge at once;
  - P-b's cost above 2× the projection is reported before the chain.
- **STATUS.md** is updated when phase 1 starts, in the first phase 1 commit that launches anything.
- **Lanes:** up to 4, on the Mac only, through the niced gate (summed niced CPU + lanes ≤ 9). When the Bridge relays
  Sumit's office day, the fleet limit is 8 cores in total and the gate absorbs it; nothing is killed. The Air is
  Cuspis's until Thu 3 Dec.
- **Full controls on every segment:** YES (the Bridge's choice (1)).

## 6. Before launch, after the Bridge's go
1. This registration is committed (with any edits the Bridge asks for).
2. The code is committed: `nk_p1.py`, `nk_gate.py`, the B6 test, and the README section.
3. B1–B8 are run and reported.
4. A cold non-author read of the registration and the code, by one reader.
5. P-a, then P-b, each reported. The chain launches after P-b is CERTIFIED and the Bridge has seen P-b's cost.

Anything that changes published coverage, or makes a release, goes to Sumit through the Bridge.

---

## Amendment A2 (2026-12-02, the Bridge's ruling; append-only; committed BEFORE B9's code and before the counting battery pass)

**Two deviations from §1's wording, both accepted by the Bridge, recorded here.**
1. **`scripts/nk_v6p1.py`, a file §1 does not name.** Phase 1's S1 runs at the same orders as phase 0's R140(S1).
   Under `nk_v6.py` it would get the identical stamp, so it would resume phase 0's records and overwrite phase 0's
   committed verdict file.
   - `nk_v6p1.py` imports `nk_v6.py` unchanged and re-stamps every path: STAMP = sha256(nk_v6's stamp, its own bytes),
     with the prefix `nkp1_`.
   - Phase 0 and phase 1 never share a record.
2. **`nk_p1.py` has its own top level instead of the production's `main()`.** §1 said the driver "passes its own stage
   object to main(S=…)". The production's `main()` plans from k = 0.1 and anchors its `reach()` there, and a sub-plan
   starting at 1/80 or 1/320 never reaches 0.1.
   - `nk_p1.main()` runs the production's `chain()` unchanged on the lane's own plan.
   - It then applies the same batch-rerun test, computes the reach from the top of the plan, and writes the outcome
     file.
   - It maps nk_gate's exit 6 (ENGINE-UNRESOLVED) to the production's radius-limited outcome, so `chain()` stops
     without splitting. Exit 2 raises Stop.
   - `main()` takes the stage object as an argument (S), for B9.

**B9, a new battery** (the Bridge: deviation 2 is new logic that no battery covered; U5 tests the production's main(),
not this one). It is a simulated test of `nk_p1.main()`, in `scripts/nk_p1_b9.py`, with no real evaluation.
- **What is real:** `nk_p1.main`, `NkStage.stage` and `rerun_verdict` (with the exit-code mapping), `gate_all_pass`,
  `batteries_ok`, and the production's `chain` / `record` / `load_state` / `say`.
- **What is simulated:** `NkStage.paths` and the production's `run()`. The mock writes the files the real stages would
  read, and returns the scenario's exit codes.
- **The plan:** [1/160, 1/80], [1/320, 1/160], [1/640, 1/320]. Each case can fail:
  - **(i)** All certify: reach [1/640, 1/80], all three CERTIFIED, and the full controls ran on every segment.
  - **(ii)** The gate exits 6 on segment 2: the chain stops without a split record or any half segment, and the reach
    is [1/160, 1/80]. Segment 2 is UNCONTROLLED with ENGINE-UNRESOLVED named, and segment 3 never runs.
  - **(iii)** The gate exits 2 on segment 2: rc 2, the outcome's `stopped` names gate exit 2 (a MISS), the RUN record
    reads "stopped", there is no split, and segment 3 never runs.
  - **(iv)** An interrupt during segment 2, then a resume: the final state (records without `sec`, with the temporary
    directory normalised) and the outcome file equal an uninterrupted run's. Segment 1's stages are not rerun.
  - **(v)** A planted reach bug (`main(_plant_top_shift=1)`, the plan's top one segment too low): the reach check of
    (i) must notice it.
- **A development note.** B9 was run once while being written. It is simulated and writes only to temporary
  directories. That run found two bugs in the test itself, none in `nk_p1`:
  - (i) counted the batch reruns as full-controls stage verdicts;
  - (iv) compared state records that carry the run's temporary directory.

  Both are fixed in the committed B9.

**The counting battery pass** is B1–B9, run by `nk_p1_batteries.py all` at B9's commit. The battery pass started at
703a800 runs to its end and is reported, but it does not count: its code hash differs, because `nk_p1.py` changed to
take S.

**The cold non-author read** must look at both deviations specifically: the re-stamp, and `nk_p1`'s reach and stop
logic.

## Amendment A3 (2026-12-02; append-only; committed BEFORE the code it describes and before the counting battery pass)

**The non-counting pass at 703a800: B1–B4, B6–B8 PASS; B5 FAIL (3/4).** Its records are kept in
`data/nve/route1_check/nk/p1_batteries_pass1_703a800/`. B5a (23/23 PASS), the 10× plant and the floor check passed.
The 1.5× plant did **not** exit 2: the gate read node 1 as PASS.

**The cause is in the battery, not the gate.** `plant_shift` built the planted ball in python-flint at its default
precision of 53 bits.
- Adding the shift rounded the midpoint, and the radius was inflated from 3.71e−29 to about 8e−23. That is a million
  times the intended shift, so the planted ball still contained the engine value.
- The 10× plant was caught only because the same rounding happened to move its midpoint far enough. **Neither plant
  tested what it claimed to.**
- The gate itself parses balls with mpmath at 90 digits and is not affected: its T3 value lay inside the inflated ball,
  as it should have.

**The same precision fault was in a production check.** `nk_p1.nesting` (the outcome rule's `nesting_ok`) also parsed
the node-file balls as 53-bit arbs, and arb also rounds the radius up to 30 bits. A ball lying outside its order-70
ball by less than about 1e−16 of the midpoint, or 1e−9 of the radius, would have passed the check.
At S1 the order-70
radii are about 6e−9, so phase 0's B7a reading is not in question, but the check was looser than its statement.

**Three changes, all in the phase 1 code commit that follows this amendment:**
1. **`nk_p1.nesting` decides containment exactly.** The decimal ball strings in the node files are the certified
   enclosures, so `ball_q` parses each one to exact Fraction endpoints, and `ball_contains` compares them exactly.
   This tightens the check; it can only turn a True into a False.
2. **B5's plants are built in exact decimal arithmetic and self-checked before the gate runs.** The planted radius
   string is the original. The midpoint moves by exactly factor × radius, away from A1's T2 engine value. An assertion
   requires the engine value to lie at least (factor − 1) radii outside the planted ball. Measured on the development
   run: 9.75 radii outside for 10×, and 1.25 radii for 1.5×. The radius is unchanged in both.
3. **B7e, a new check that discriminates on precision.** Node 5's F is replaced by a point lying 10 of its R140 radii
   outside the order-70 ball (about 4e−28, against an order-70 radius near 6e−9). `nesting` must return False. A
   control check records that the former 53-bit arb containment accepts this point, so B7e is shown to tell the two
   apart.

**B9 is wired into `nk_p1_batteries.py`** (`b9` subcommand, and in `all`), which runs `scripts/nk_p1_b9.py` and
carries over each case's line. A development run of B6, B7 (both spins) and B9 on the new code passed: 11/11, 5/5,
1/1 and 7/7. It also found one bug in the carry-over parser, which split the case names at their own ": "; that is
fixed. The B5 plants were built and self-checked in that run; the gate itself was not run.

**The counting pass is still B1–B9 at the code commit that follows this amendment**, as A2 states.

## Amendment A4 (2026-12-02; the cold read at 22a3564 and the Bridge's GO on it; append-only; committed BEFORE the code it describes)

**The cold read.** One non-author reader (Opus), briefed with the registration and the code but not with the author's
view, read the code at 22a3564. It found no path to a wrong CERTIFIED and no route to phase 0's records with the code
as it runs. It did find four major gaps. Each was confirmed by the author at source before this amendment.

**The Bridge's item F: no change needed.** The gate parses ball strings with mpmath at 90 digits. The longest string in
any order-140 node file has 33 significant digits in its midpoint and 3 in its radius. mpmath rounds to nearest, which
is about 1e−91 off, against radii of 1e−29 or larger. The gate now decides exactly anyway (change 6).

**The changes:**
1. **One definition of the code that runs: `scripts/nk_p1_code.py`** (findings 1 and 2).
   - `FILES` lists 25 files: the 22 local modules the phase 1 processes load (measured at run time), nk_p1_code itself, and the two battery files. The
     hash also includes the python, python-flint and mpmath versions of both interpreters.
   - The nkp1 stamp is now sha256(nk_v6's stamp, `codehash()`), and `nk_p1.codehash()` is the same function.
   - So a change to the gate, the driver, the gate's engine or the Arb arithmetic gives fresh records. A resume refuses
     the old ones, and the battery file must be remade.
   - Before A4 the stamp covered production v6, nk_v6 and nk_v6p1 only. The code hash missed `_nve_route1_proto`,
     `_nve_monodromy`, `_nve_lower_hp`, `_nve_lower_k307`, `_ts_edge*` and the versions.
   - **Guards, so the list is not trusted as measured.** nk_v6p1 exits 4 at exit, nk_gate exits 2 before its verdict,
     and nk_p1 stops before writing a reach, if the process loaded a local module outside `FILES`.
2. **Per-lane floats files** (finding 3). Any new k_c that phase 1 computes stays in its lane file; merging into the
   production file is a separate, later decision. Each lane runs against its own `nk_p1_floats_<tag>_<lane>.json`, seeded
   read-only from the production floats file at lane start by an atomic write and rename. Phase 1 never writes the
   production floats file. Before A4, parallel lanes shared one file, which the floats script truncates and rewrites.
3. **The gate's battery switches cannot reach a run** (finding 4). The driver strips every `NKG_*` variable from each
   stage's environment. `gate_all_pass` also requires, for every node record:
   - the registered settings T2 (110, 0.20, 90, 70) and T3 (140, 0.15, 110, 90);
   - a read-back equal to them, with NW equal to the order the digit target implies;
   - the gate's node keys equal to the node file's keys.
4. **Post-chain errors are reported, not crashed on** (finding 8). An exception in the rerun, the gate check or the
   nesting check makes that item fail with its reason; the segment is then UNCONTROLLED and the outcome file is
   always written. **`reach_all` refuses lane files** from another code hash, with other NT or NW, or that stopped
   (finding 9).
5. **nk_gate cuts a torn last line on resume**, as the production gate does (finding 6).
6. **nk_gate decides exactly.** Ball strings are parsed to exact Fraction endpoints, and the T3 values (mpf) are
   converted exactly, for the inside test and the radius in the floor test.
7. **Nesting: a changed bar, option (a), the Bridge's choice** (finding 5). Before A4, nodes were matched by key, and
   keys carry n. A run that chose another n than the order-70 file (possible at 0.9 at NW 250) matched nothing and read
   "n/a", which the outcome rule accepts, so nesting silently did not run. Now:
   - nodes are matched by exact position j/n (k = k_c + half cos(π j/n));
   - the end nodes j = 0 and j = n always coincide, so at least two nodes are compared;
   - False if any common node fails, and False if there is no common node;
   - "n/a" only when the segment has no order-70 record;
   - the outcome file records, per segment, the number of common nodes compared (`nesting_compared`).
   This can only turn a pass into a fail.

**New and extended batteries** (each can fail; the counting pass is B1–B10 at the code commit that follows):
- **B5t:** B5a's gate file with a torn last line resumes: the line is cut, 23/23 PASS, nothing recomputed.
- **B5u:** with one engine file taken out of `FILES`, the same resume ends UNHASHED CODE, exit 2.
- **B6f:** the settings check is True on all 23 of pass 1's real gate records, and False on a record at the base
  setting, with another read-back K, with NW not the implied order, and with no read-back.
- **B7f:** nodes renumbered to n=44 (the same positions; 23 compared) and to n=11 (the even nodes; 12 compared) read
  True. No common position reads False, not n/a, with 0 compared. No order-70 record reads n/a, with none compared.
  The B7b plant renumbered to n=44 reads False.
- **B9 (iv b–d):** interrupts after the gate writes, and before and after the full-controls verdict, each resume to the
  uninterrupted result.
- **B9 (vi):** two lanes run in turn. The production floats file is unchanged, each lane's file holds only its own
  k_c, and every stage ran against its own lane's file. An exported NKG_LOW reaches no stage.
- **B9 (vii):** a loaded module outside `FILES` stops the lane, with rc 2 and no reach.
- **B10:** codehash is the one definition. An edit to any of the 25 files changes it. The stamp equals sha256(nk_v6's
  stamp, codehash). Everything nk_v6p1, nk_p1, nk_gate and the floats engine load is listed. nk_v6p1's guard exits 4
  when the Arb arithmetic is taken out of the list.

**Mutation checks during development.** With the shared production floats file restored, B9 (vi) failed. With the
`NKG_*` stripping removed, B9 (vi)'s switch check failed. A development run of B6, B7, B9 and B10 on the new code
passed: 16/16, 10/10, 1/1, 13/13 and 8/8. B5t and B5u ran against a scratch copy of pass 1's B5a records and behaved as
stated.

**Not changed (finding 10):** the read-back of D is the attribute the wrapper set. The independent part of that check
is NW against the order the digit target implies, recomputed in the gate.

**The pass at 22a3564** (B1–B9) runs to its end and is reported, but it does not count: its code hash is not A4's.
Its records are kept and labelled non-counting, like pass 1's.

**A fresh cold read of the A4 diff only**, by a new non-author reader, goes with the counting pass (the Bridge).

## Amendment A5 (2026-12-02; the cold read of the A4 diff; append-only; committed BEFORE the code it describes)

**The cold read of the A4 diff** (a new non-author reader, Opus, reading only 22a3564..903fdc4) **found a blocker in
A4's own code.** It was confirmed at source, and the counting pass at 903fdc4 showed it.
- A4's exact gate parse `qf()` built its Fraction from mpmath's `mpf.man_exp`, which drops the sign: qf(−1.25) = +5/4.
  inf and nan map to 0.
- So a sign-flipped engine value would test as inside a ball around +x, and an overflowed |T3 − T2| would pass the
  floor test as 0.
- On the real data it failed the other way. T1's real part is about −1.744 at every S1 node, so the gate read its own
  correct value as outside: node 0 MISS, with T1 inside False.
- The counting pass at 903fdc4 failed B8a this way. Its records are kept in
  `data/nve/route1_check/nk/p1_batteries_pass3_903fdc4_stopped/` (B8 and the log). Its B6, B7, B9 and B10 outputs were
  overwritten by A5 development runs and are not kept.
- The pass was stopped at B1 (my processes, argv-checked).
- **Why development did not see it:** B5t and B5u resumed already-finished gate files, so the inside test never ran,
  and every plant shifted a positive component. B5 and B8 were not in the development run.

**Changes (no registered bar changes; all tighten):**
1. **`qf` from `mpf._mpf_` = (sign, mantissa, exponent, bitcount), with the sign.** Zero is exact. inf, −inf and nan
   raise `NonFinite`, and the node reads ENGINE-UNRESOLVED (no verdict). |T3 − T2| is computed exactly from the two
   Fractions.
2. **Sign plants in B5.** T1's real part (negative) is shifted 1.5× its radius away from the engine value, and T1's real
   ball is mirrored to +1.744, the direct sign test. Each must MISS at node 1, with T1 inside False. B5a's 23/23 PASS is
   itself a sign test now, because every node has negative components.
   - **B5q** checks, in the gate's interpreter, that `qf` keeps signs, is exact at 0 and refuses inf and nan, and that
     containment tells −1.744 from +1.744.
   - B5's node matches are exact (`|node1:`); `|node1` also matched node10–19.
3. **The code definition grows** (A4 cold read, findings 3, 4 and 7).
   - `FILES` adds the batteries' helpers (`_nve_route1_t6`, `_nve_route1_production_test`) and the new floats
     wrapper.
   - The environment part of the hash adds mpmath's arithmetic backend and the sympy, numpy, numba and gmpy2 versions
     ("absent" if not installed), for both interpreters.
   - Every battery subcommand ends with the unhashed check.
4. **Floats run through `scripts/nk_floats.py`** (findings 4 and 8). It runs the production floats script unchanged,
   on a `.partial` copy of the lane file, and only a clean finish replaces the lane file (fsync, then rename). It ends
   with the unhashed check (exit 4).
   - **B10f** runs it for S1's k_c into a battery-only file. Measured in development: rc 0, no partial file left, and
     the entry equal to the production entry apart from its timing field. So the floats path is deterministic, and its
     lazy imports are covered.
   - **B10g:** its guard exits 4 when an engine file is taken out of the list.
5. **nk_gate runs the unhashed check on every exit path** (finding 5). A REFUSE, an exit 6 or a MISS with unhashed
   code becomes exit 2.
6. **B9 (vi) also requires the gate's `FLOATS` variable to be the lane's file** (finding 2). The gate reads `FLOATS`,
   not `R1_FLOATS`.
7. **The driver** (finding 6) puts `batteries_ok` inside the error handling, and compares the code hash at the end of
   the run with the start. If it differs, the lane stops with CODE CHANGED and no reach.
   - **B9 (viii):** a hash that drifts during the run stops the lane.
8. **B6f** also plants T3 settings, a T3 step, a T2 dps and a T3 D mismatch (finding 9).

**Two mechanisms for this class of slip (the Bridge's additions to A5):**
9. **B11, a property test of every exact parser** (`scripts/nk_p1_props.py`). It covers `nk_p1.ball_q`,
   `ball_contains` and `node_id`, the plant builder's `qdec` (PY313), and `nk_gate.qf`, `ball_q` and `inside_exact`
   (PY314).
   - Inputs: a few thousand random values each, with random signs, magnitudes 1e−40 to 1e40, 1 to 40 significant
     digits, exact zeros, −0 and −0.0, values straddling zero, and mirrored signs for containment.
   - Reference: the independent `Fraction(Decimal(s))` of the same string.
   - inf and nan must be refused. Both containment outcomes must each make up at least 10% of cases, so the test is
     not one-sided.
   - **Its control:** A4's sign-dropping `qf` must FAIL the same test. In development it failed on 1975 of 4006 values
     and on all three non-finite inputs.
10. **Batteries never resume (B0).**
   - `all` starts only from an absent or empty battery directory.
   - Each subcommand runs in its own new directory and refuses an existing one.
   - `fresh()` refuses an existing file instead of deleting it.
   - B1 refuses if any stage record of this code's stamp already exists.
   - Checked at the end of `all`: a rerun of a finished subcommand, and a second `all`, must both refuse (exit 3).
   - This is what let B5t and B5u pass in A4 without ever running the inside test.

**Development runs on the A5 code:** B6 21/21, B7 11/11 and 2/2, B9 15/15, B10 12/12, B11 15/15, and a second b7_9_10 refused. And the sign fix on real data: the mirror plant run against
the real gate (400 s) gave **node 0 PASS**, with T3 inside for F, T0 and T1 even though T1's real part is negative, and
**node 1 MISS** with T1 inside False, exit 2. That is what A4's gate got wrong at node 0.

**Not changed:** finding 10 is addressed by change 1 (the change is now exact).

**The counting pass is B1–B10 at the code commit that follows.** A cold read of the A5 diff by a new non-author reader
goes with it.

## Amendment A6 (2026-12-02; the cold read of the A5 diff; append-only; committed BEFORE the code it describes)

**The cold read of the A5 diff** (a third non-author reader, Opus, reading only 903fdc4..3efd971) found no path to a
wrong CERTIFIED. It found two major gaps and several minor ones; each was confirmed at source.

**Major, fixed:**
1. **`nk_floats.py` replaced the lane file before its own unhashed-code check.** A guarded run (exit 4) still left its
   entry in the lane file, which carries no code stamp. Because the driver skips floats for a k_c already present,
   that entry would be reused unguarded on a restart. **Now the check runs first; on unhashed code nothing is
   replaced.** B10g now also requires the lane file's hash to be unchanged after a guarded failure.
2. **B11's control could pass on its non-finite subtest alone**, because A4's `qf` maps inf and nan to 0. If the
   value/sign comparison had been vacuous, B11 would still have passed. **Now the control checks each subtest
   separately:** A4's `qf` must fail the value/sign subtest on its own (at least 100 mismatches; 1975 in development)
   and the non-finite subtest on its own.

**Minor, fixed:**
- **B0 in both directions.** `fresh()` is shown to refuse an existing file. B1 is shown to refuse when its own stage
  records exist: B1 has run earlier in the pass, so a fresh `b1()` must refuse at the end.
- **`all` sets `all_pass` false in `p1_batteries.json` at its start**, so a killed re-pass never leaves an older pass
  standing. At its end, the code hash must equal the start's.
- **nk_gate:** an exception in `main` also passes through the unhashed check. **B5u2:** resuming B5's own exit-6 file
  with unhashed code gives exit 2.
- **B5r:** this pass's B5a gate records (A5 gate format) pass `gate_record_at_registered` (23/23) and `gate_all_pass`.
- **`ball_q`** (both modules) refuses a string with a bracket on only one side; before, it silently stripped the first
  and last characters. B11 adds those malformed-string refusals.
- **The driver's start-of-run code hash and `batteries_ok`** are inside the error handling.
- **The environment probe adds the FLINT C library version.**
- **Wording:** `qf` is exact for the mpf the engine holds, which is already rounded to the working precision.

**Tightening an earlier ruling, the Bridge's YES:** lane floats files start **empty**, not seeded from the production floats
file. That file's entries were computed by the production floats process, which has no unhashed-code guard. Now every
entry a lane uses comes through the guarded wrapper, at the cost of one floats computation per k_c. B10f already shows
the recomputed entry equals production's apart from its timing field. B9 (vi) checks that each lane file holds only
its own k_c.

**Not changed (noted):**
- The drift check reuses the start-of-run interpreter probe (cached per process).
- An edit reverted before the end of a run is invisible to the hash.
- B4synth's synthetic floats file is written by the t6 helper outside `fresh()`.

**Development runs on the A6 code:**
- The fast batteries: B6 21/21, B7 11/11 and 2/2, B9 15/15, B10 12/12 (B10g's lane file unchanged), B11 18/18. The
  control fails the value/sign subtest with 1975 mismatches, and the non-finite subtest, each on its own.
- `fresh()` refused an existing file.
- B5r's code path passed 23/23 on pass 1's records, with `gate_all_pass` True.
- B5u2: a low-setting gate run gave exit 6 in 143 s. Resuming it with unhashed code gave exit 2 (REFUSE plus UNHASHED
  CODE); a plain resume gave 6.
- B1 refused with a planted record of its own stamp. The probe file was removed.

**The two non-counting passes, stopped on the Bridge's word** (cores for this pass). Both were stopped by exact PID
after argv checks; their partial records are kept, labelled non-counting.
- **Pass 2 at 22a3564** (`p1_batteries_pass2_22a3564_stopped/`): B1–B4, B6–B9 PASS, stopped in B5.
  - **Its B1 took 72 s against pass 1's 1849 s.** `nk_v6p1` was unchanged between 703a800 and 22a3564, so both passes
    wrote under the same stamp (e77f47d325765d36), and pass 2's B1 RESUMED pass 1's records instead of computing.
  - That is the hazard B0 now forbids, observed in our own history. Both passes' B1 records are kept together under
    `eps_partial/`.
- **Pass 4 at 3efd971** (`p1_batteries_pass4_3efd971_stopped/`): B6 21/21, B7 11/11 and 2/2, B9 15/15, B10 12/12,
  B11 15/15, and **B8 3/3 under the real gate (the A5 sign fix on real data)**. Stopped in B1; its B1 records are kept
  under `eps_partial/`.

**The counting pass is B0–B11 at the code commit that follows; a cold read of the A6 diff goes with it.** The A5 pass
(3efd971, PID 31862) runs on as non-counting.

## Amendment A7 (2026-12-02; the cold read of the A6 diff; append-only; committed BEFORE the code it describes)

**The cold read of the A6 diff** (a fourth non-author reader, Opus, reading only 3efd971..6b0ae9e) found no path to a
wrong CERTIFIED. It found two major gaps and four minor ones; each was confirmed at source. **The A6 pass (6b0ae9e) was
stopped** in B1 because it could no longer count (my PIDs, argv-checked). It had passed B6–B11 and B8. Its records are
kept in `p1_batteries_pass5_6b0ae9e_stopped/`.

**Major, fixed:**
1. **B10g's lane-unchanged check was vacuous.** The guarded rerun recomputes the same entry, and its timing field
   rounds to the same 0.1 s. In the live pass, the lane file and the `.partial` were byte-identical, so A5's order
   (replace first, guard after) would also have passed.
   - **Now B10g also requires the lane file's inode to be unchanged and the `.partial` to be left in place.** A replace
     is a rename: it gives a new inode and consumes the `.partial`.
   - **Shown to discriminate:** a scratch copy of the wrapper with A5's order failed all three tests (bytes, inode and
     `.partial`).
2. **"Every entry a lane uses comes through the guarded wrapper" was not enforced.** The lane file name had no code
   hash and was kept whenever it existed, so a file from older code would be reused silently, production-seeded A4/A5
   files included.
   - **Now the lane file name carries the code hash**, so each code version starts its own empty file.
   - **Each entry's R0 and spin must equal the run's, or the stage stops.**
   - **B9 (ix):** a planted lane file without the hash is ignored (all three k_c computed), and an entry for another R0
     stops the lane (rc 2, the R0 named).

**Minor, fixed:**
- **B0's B1 subtest** requires the reported list of existing records to be non-empty; a failed stamp also prints FAIL.
- **`ball_q`** (both modules) refuses "", "[]", "[ ]", "+/-", "[+/-]", "[1.25 +/- ]" and "1.25 +/-", which used to read
  as exact points (nesting could have accepted "[]" inside a ball straddling 0). The legitimate python-flint forms
  still parse. B11 checks 14 malformed forms in each module.
- **nk_gate** runs the unhashed check before writing each node record. Before, it wrote PASS records first, the same
  shape as the floats bug.
- **The driver fails fast** if the code hash cannot be computed at the start, instead of running the chain under an
  error string.

**Development runs on the A7 code:** B6 21/21, B7 11/11 and 2/2, B9 17/17, B10 12/12, B11 18/18, and the B10g
mutation above.

**The counting pass is B0–B11 at the code commit that follows; a cold read of the A7 diff goes with it.**

## Amendment A8 (2026-12-02; the cold read of the A7 diff; the Bridge's GO; append-only; committed BEFORE the code it describes)

**The cold read of the A7 diff** (a fifth non-author reader, Opus, reading only 6b0ae9e..085b542) found no change that
certifies on its own. It found two majors and four minors, each confirmed at source. **The Bridge's ruling:** major 1
is a real certify path even though it needs a forbidden event, so the same reader reads the WHOLE A8 diff, and P-b
follows only if that read finds no major.

**Major 1 (a certify path):** the floats code hash was enforced only by the lane file's NAME. A floats run started
during a mid-run code edit could put an entry made by other code into the file named for the run's hash. If the code
was reverted before prove, the end hash matched and the segment would certify on that entry.
**Fixed in three layers, plus the Bridge's structural rule:**
1. **One code identity per run.** The driver passes its hash to every stage as `NK_CODEHASH`. nk_v6p1 (at import and
   at exit), nk_gate (at start and before every node record) and nk_floats (at start and before the replace) each
   compare the code they actually loaded with it, and exit 4 on a mismatch.
2. **Floats provenance.** nk_floats refuses unless its own code hash equals the hash in the lane file's name. It
   stamps every entry it computes with that hash (`nk_codehash`), and `NkStage.stage` stops unless the entry's stamp
   equals the run's hash.
3. **The floats name reuses the run's hash:** one hash per run, set by `main` before anything uses it.
4. **The Bridge: pinned checkouts.** The driver refuses to start (a `.refused` file, rc 2, nothing run) unless HEAD is
   the registered commit (`NK_COMMIT`) and `scripts/` and `tools/` have no uncommitted change. It re-checks at the end
   of the run (a change stops the lane, no reach). A counting pass (`all`) refuses an unpinned checkout and re-checks
   at its end. Every phase 1 job runs from its own worktree pinned at its commit. **That makes "no mid-run code change"
   a property, not a rule.**

**Major 2 (test-hardening):** B10g caught a rename, but not an in-place overwrite (same inode, identical bytes, the
`.partial` left). **Now B10g runs on a k_c NOT yet in the lane file**, so any write changes the bytes. It also compares
`st_mtime_ns` and `st_ctime_ns`, and plants an unhashed module directly, so the code hash is unchanged and it is the
unhashed guard that must stop the write.

**Minors, fixed:**
- R0 and spin are compared as exact numbers ("0.9" = "9/10" = "18/20"; "1.10" = "1.1"). The simulator writes spin the
  way the real floats script does. New B9 (ix c–e): another spin stops; an entry stamped by other code stops; "0.9"
  for 9/10 does not stop.
- `ball_q` (both modules) uses a strict grammar: only "m", "[m]", "[m +/- r]" and "[+/- r]", with m a signed decimal
  and r an unsigned one. "1/3", "1_0", an unbracketed "m +/- r", and a signed or empty radius are refused. A negative
  radius raises ValueError, not an assert. B11 checks 23 malformed forms in each module.
- Every driver call after fail-fast is inside the error handling. A refusal (fail-fast or unpinned) writes
  `<outcome>.refused` and never overwrites the lane's outcome file (B9 (xi)).
- The floats name never reads the hash a third time.

**New and extended checks:**
- **B9 (x):** the pinned-checkout check on a scratch git repository. Clean at its commit passes. Another commit, no
  commit, a modified or untracked script, a modified tool and a non-checkout are refused; a data change is allowed.
  `main` refuses an unpinned checkout.
- **B9 (ix c–e)** and **B9 (xi):** as above.
- **B10f:** the entry is stamped with this code's hash.
- **B10g:** as above.
- **B10h:** nk_v6p1 refuses a run hash that is not its code's and accepts its own; nk_gate refuses one (exit 4, no
  record); nk_floats refuses a lane file named for other code (exit 4, nothing written).
- **B11:** the strict grammar.
- **`all`:** pinned at its start and its end.
- B10's floats paths are absolute.

**Revert tests (the Bridge's rule), `scripts/nk_p1_reverts_a8.py`:** each new or changed check above, run against a
scratch copy with ONLY its fix reverted, must FAIL there and PASS on the fix. The checks covered are R1–R13 (see the
script). **Development run on the uncommitted A8 code: 13/13 shown.** Notable:
- R5: the reverted gate wrote a record under a wrong run hash, and the fix wrote none.
- R6: an in-place overwrite before the guard is now caught.
- R10: the reverted `all` was still running batteries after 60 s, while the fix refused at once.
The record that counts is the same run against the committed A8 code, committed next to the A8 counting pass.

**Development runs on the A8 code:** B6 21/21, B7 11/11 and 2/2, B9 23/23, B10 15/15, B11 18/18.

**Sequence (the Bridge):** let the A7 pass at 085b542 finish; run P-a on its green result (P-a is diagnostic); then the
A8 counting pass in its own pinned worktree (nk4), not in parallel; the same fifth reader reads the whole A8 diff;
P-b only if that read finds no major.

## Amendment A9 (2026-12-02; the whole-A8-diff read; the Bridge's GO; append-only; committed BEFORE the code it describes)

**The whole-A8-diff read** (the fifth reader, reading 562ed7d..4af06ad in full) found no certify path. All six of its
A7 findings are closed. Its strict-grammar check found no false stop on 120,045 python-flint 0.9.0 strings, and it
confirmed that R1, R2, R3, R6, R7, R8, R11, R12 and R13 each revert exactly what they name.

**One major (a test gap), confirmed:** the four MID-RUN checks were never made to fail. These are nk_floats's check
before the replace, nk_v6p1's check at exit, nk_gate's check before each record, and the driver's pin check at the
end. The tests set a wrong hash from the start, so the START check always fired first, and R4/R5 reverted start and
later checks together.
**A8's text overclaimed. Corrected here:** A8's revert tests showed the start checks, not the mid-run ones; and "no
mid-run code change" is a property only with the code read-only (below), not from the pin alone.

**Changes (every new or changed check with its own revert test, each reverted ALONE):**
1. **Mid-run tests (B10i).** A planted code hash returns the real value for the first call or calls, then another.
   - nk_floats stops before the replace (exit 4; the lane file untouched on a new k_c).
   - nk_v6p1 at exit quarantines and exits 4.
   - nk_gate stops before writing a record (exit 4; no record; one node).
   - The driver's end pin stops the lane: B9 (xii), NOT PINNED AT THE END, no reach.
   - The START checks are identified by where they fire: B10h requires "(import)" and "(start)".
2. **Quarantine.** nk_v6p1's exit guard renames the records its process may have written (rows, proof JSON, dq
   checkpoint, nodes, verdict) with a ".codechanged" suffix before exit 4, on unhashed code or a code change, so no
   resume can reuse them. B10i covers both directions: quarantined on a change, kept when the code is unchanged.
3. **The pin, pinned exactly (the Bridge).** HEAD may move by data-only commits (records are committed next to runs)
   ONLY if `git diff --quiet <registered> HEAD -- scripts tools` holds, and `scripts/` and `tools/` must have no
   uncommitted change. The registered commit must resolve in the checkout.
   - B9 (x) adds two cases: a data-only commit after the pin passes, and a later commit changing ONE character of code
     (x = 1 to x = 3) is refused.
   - Revert tests V8 (the old HEAD comparison refuses the data-only commit) and V8b (with the code comparison removed,
     the one-character code commit is no longer refused).
4. **Read-only code: the lane runner `data/nve/route1_check/nk/nk_lane.sh`**, for P-b and the chain.
   - It makes `scripts/` and `tools/` read-only for the run.
   - The restore is unconditional: a trap on EXIT, and on INT, TERM and HUP. Each signal trap first sends the job a
     TERM (a background job of a non-interactive shell ignores INT) and waits for it, so the code is never writable
     while a stage runs. A pause (SIGSTOP) leaves it read-only.
   - It refuses to start (exit 3, nothing run) if any file or directory in `scripts/` or `tools/` is already read-only:
     stale state from a crashed run is not a pass.
   - **B12**, on scratch trees with the job line replaced by a probe, checks: read-only during the run and restored
     after a normal end; after TERM, HUP and INT, the job ended and the code restored; a stale read-only file refuses
     the start; missing arguments refuse.
   - Revert tests W1–W5: the TERM trap, the stale refusal, the read-only step, the EXIT trap, and the forwarding to the
     job.
5. **Revert-test hardening.** R5 requires the reverted gate to have WRITTEN a record. R9/T4 require the reverted run
   to have COMPLETED. R10's scratch eps is a real directory of per-file links, and its reverted `all` is stopped as soon
   as a battery starts.
6. **The battery runner takes the registered commit as an argument** (`nk_p1_bat.sh <commit>`) and refuses without
   one (V9). The driver's docstring lists NK_COMMIT.

**Revert tests, `scripts/nk_p1_reverts_a9.py`:** V1 (floats before replace), V2 (nk_v6p1 exit check), V7 (the
quarantine), V3 (gate before record), V5 (nk_v6p1 at import), V6 (gate at start), V4 (driver end pin), V8, V8b, V9 and
W1–W5. A8's R1–R13 are rerun on the A9 code. **Development runs on the uncommitted A9 code: V1–V9 9/9, then V4, V8, V8b and W1–W5 8/8
shown.** The record that counts is the full run (A8's R1–R13 and A9's V and W tests) against the committed A9 code,
committed next to the A9 counting pass.

**Development runs on the A9 code:** B9 24/24, B10 19/19, B12 7/7 (after one harness fix: a background-launched test
left SIGINT ignored, and the runner's job ignored a forwarded INT, so the runner now forwards TERM for every signal).

**From here (the Bridge's stopping rule):** the same reader reads the whole A9 diff. If it finds no certify path and
only test-hardening items, those are fixed with revert tests and a re-read of just those lines, then P-b. A new full
round follows only for a real certify path.

## Amendment A10 (2026-12-02; the whole-A9-diff read; a test-hardening round under the Bridge's stopping rule; append-only; committed BEFORE the code it describes)

**The whole-A9-diff read** (the fifth reader) found **no new certify path**. Its A8-round findings are closed, except
the mid-process window, which this round closes. Under the Bridge's stopping rule, this is a test-hardening round: the
fixes come with revert tests, the same reader re-reads just these lines, and then P-b.

**The main finding (test-hardening, major, reproduced by the reader):** the lane runner's promise was false. On INT,
TERM or HUP it signalled only the driver's own process. The stage processes (prove, verdict, gate, floats) survived,
the trap made the code writable again, and a stage kept running with writable code. B12 and W5 missed it because they
watched only the probe's own process. It is not a certify path: the stray stage still runs its own hash checks.

**Changes, each with its own revert test (each reverted alone):**
1. **The job runs in its own process group** (perl setpgrp, then exec), so every stage it starts is in that group.
   - On EXIT, INT, TERM and HUP, the restore first sends TERM to the WHOLE group and waits until the group is EMPTY.
   - A normal end also sends TERM to any straggler and waits for the group to empty.
   - B12's probe starts a long-lived child of its own, and B12 requires both the probe and its child to be gone
     before the code is writable.
   - Revert tests: W5 (only the job's own process is signalled) and W7 (the restore does not wait for the group).
2. **A worktree lock**, `.nk_lane.lock`, taken by an atomic mkdir and shared by the lane runner and the battery runner.
   - It refuses a second runner (B12: refused with exit 3, while the first keeps its read-only code) and a stale lock
     (B12). Revert test W6.
   - The refusal messages say to check for a running lane, not to chmod.
3. **The code must be read-only.** `nk_p1_code.readonly_code` checks that `scripts/`, `tools/` and everything in them
   are not writable.
   - The driver refuses at its start (a `.refused` file, nothing run) and stops at its end (CODE NOT READ-ONLY AT THE
     END, no reach) unless the code is read-only.
   - `all` refuses unless the code is read-only, and records it again at its end.
   - B9 (xiii) tests the real check on a scratch tree, the driver's refusal, and the stop at the end.
   - Revert tests X1 (driver start), X1b (driver end) and X2 (`all`, with the pin stubbed so only this check stands in
     the way).
   - The battery runner uses the same lock, read-only code and process group. The batteries that copy and edit scripts
     (B10b, the revert trees) make their copies writable.
4. **The quarantine takes every file carrying the stamp** in the records directory, not a hand list. B10i plants three
   stamp files (one of a kind no list named) and one other file that must stay. Revert test X3 (the hand list).
   - **Stated limit:** a stage killed by a signal never runs its exit guard. That case is covered by the lane stop: a
     resume needs the Bridge's decision.
5. **R10's evidence.** The reverted `all` must get PAST the pin check: it is stopped as soon as it writes its
   "running" battery file, before any battery runs. A crash no longer counts as "fails on revert". Its scratch code is
   read-only, so the read-only check does not stop it first.
6. **Both runners move into `tools/`** (`tools/nk_lane.sh`, `tools/nk_p1_bat.sh`), inside the pin and the read-only
   set, so they cannot change during a run either. V9 moves with them.
7. **Wording:** V2 removes the whole code-changed branch; V7 tests the quarantine alone.
8. **The Bridge's addition: a process leaving the group.** A grandchild that calls setsid, setpgid or setpgrp, or
   starts a new session, would escape the group stop. Our stages do not, so this is a static check rather than
   machinery. **B10j:** no phase 1 stage file (the 24 non-battery files of the code definition) names setsid, setpgid,
   setpgrp, start_new_session or process_group, and the check flags a planted call. Revert test X4 plants
   `os.setsid` in nk_gate.py.
   - **Stated limit:** a third-party library doing this at run time would not be seen. Our stages use mpmath,
     python-flint, sympy and numpy, which do not.

**Development runs on the A10 code:** B6 21/21, B7 11/11 and 2/2, B9 27/27, B10 20/20 (with B10j), B11 18/18, B12
9/9. Revert tests: W1–W7, X1, X1b, X2 and X3 11/11; V9 and X4 2/2. V9 first failed twice on its own harness: an anchor
still named the A9 runner text, then the scratch tree lacked tools/. Both were fixed in the harness, not in the check.
**A process note:** B10j and X4 were added while that development revert run was reading nk4, which breaks my own rule
against editing scripts under a running process. Its X3 therefore ran B10 with B10j already in it. It was a
development run only; the record that counts is the full run against the committed A10 code.

**Next (the Bridge's stopping rule):** the same reader re-reads just these lines. If that read finds no certify path,
P-b follows once the A10 counting pass is green. Before that: the A7 pass ends, then T7, then P-a.

**A10, appended (the Bridge's ruling): the registered commit is c0bf2a0** for the A10 counting pass and for P-b. Its
code hash equals d14ae14's; it differs from d14ae14 only in the revert-harness files `scripts/nk_p1_reverts_a8.py`
and `scripts/nk_p1_reverts_a9.py`, which are outside the code definition. They fixed three harness faults found by
the revert record at d14ae14: R4's anchor still named A8's exit line, R10 read a text pipe without blocking, and V4's
anchor predated A10's end check. The complete revert record, A8's R1–R13 13/13 and A9/A10's 22/22 at one code hash, is
`data/nve/route1_check/nk/p1_reverts_A8_A10_c0bf2a0.json`.
