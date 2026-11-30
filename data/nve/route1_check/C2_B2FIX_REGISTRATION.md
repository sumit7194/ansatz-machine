# C2 ruling (B): the base2 fix, a NEW mechanism, and the 20 dyadic segments it opens. Committed BEFORE the read and any run
**Office ansatz-machine, 2026-11-29.** The Bridge's ruling (B): GO for the base2 fix as a new mechanism. The order:
1. the code;
2. a non-author read, including d2kc0_B's other s-ball loops;
3. the controls (P3 still certifies with the changed code; the old squaring refuses at 5e−6);
4. then the sliver segments, after production (A), or alongside if cores free up.

Branch `personal/2026-11-29-base2-fix`, worktree `conjecture_machine-b2fix`. It is kept apart so that production (A), which re-imports v7B at every segment, never sees the change.

## The mechanism (`scripts/_nve_route1_segment_v7B.py`, `base2` only)
`base2(K)` encloses d²c0/dk² and d²c0′/dk² at the base point over a k-set K. It is the integral over s ∈ [0, 1/bB] of d²√P/dk² = −P_k²/(4 P^{3/2}), with P = (90 − 21k) − (60 − 18k)a²s² + (10 − k)a⁴s⁴, under weights (C2-M's H1 guard). Three changes:
1. **Endpoint squares.**
   - s ≥ 0 on the domain, so a²s² and a⁴s⁴ are enclosed from each piece's endpoints (they are monotone there).
   - The old midpoint-radius s·s had a negative lower bound on the first cell. With −(60 − 18k) about +17 near 30/7, Re P > 0 failed for 30/7 − k below 7.08e−6 (measured; predicted 7.1e−6). That was probe Pend's refusal.
2. **P^(−3/2) = exp(−(3/2) log P),** on the principal branch; Re P > 0 is certified first.
   - The old 1/(P √P) is a midpoint-radius product of two balls. Near 30/7, P varies several-fold over a cell, the product's ball contains 0, and the old code returned NaN instead of refusing.
   - This happened at d = 1e−5, and on P3's own cells L0_21 and L0_23. There the NaN crashed the glue's exact-binary writer, so no record was written, the cell was refused and refined: fail-closed by accident, not by design.
3. **Adaptive and geometric pieces.**
   - The first cell [0, 1/SM] is split into geometric pieces [2^−(m+1), 2^−m]/SM, for m < 60, plus [0, 2^−60/SM]. The integrand peaks at s = 0 like (90 − 21k)^(−3/2).
   - Any piece whose Re P > 0 or finiteness is not certified is halved, down to 40 levels, with at most 4096 pieces per call. Beyond either limit the call is refused (None).
   - Each piece contributes its enclosure times its exact width.

## Controls B1–B4 (`scripts/_nve_base2_fix_controls.py`; development runs, recorded in `c2/b2fix_controls.json`; re-run after the read)
- **B1, must-fail:** the OLD base2, exec'd from git at 408b56e, refuses at 30/7 − 5e−6 and is non-finite at 30/7 − 1e−5. The new one is finite at both.
- **B2, truth:** at 30/7 − d, for d ∈ {1e−3, 1e−5, 1e−6, 1e−9, 1e−11, 7e−15}, the new enclosures contain an independent Arb quadrature.
  - The over-estimates are 0.1–2.8 times |value|.
  - Before change 3 they reached about 1e8 at d = 1e−11, which was still a valid enclosure.
- **B3, agreement:** wherever the old code is finite (d = 1e−3 and P3's 25 R/5 cells), the old and new enclosures overlap. The old code is non-finite exactly on P3's refined cells L0_21 and L0_23.
- **B4, cells:** the worst R/5 cell (nearest 30/7, on and off the real axis) of every dyadic segment j = 1..27 gives a finite enclosure.
- **Status of the development run:** B1–B4 PASS.

## Control B5: P3 certifies with the changed code (a full C2-M segment run)
- `air/c2m_segment.sh P3B2 59979/14000 1/2000`, from this worktree, once, after the read.
- **PASS** means the same bar as P3: CERTIFIED with no ALARM, M1, the M2 plants ALARM, M4 trips, the engine gate.
- Expected: L0_21 and L0_23 are now accepted at R/5, with no refinement.

## The segments: D8–D27 (`C2_B2FIX_MANIFEST.txt`)
- **The segments:** [30/7 − 2d, 30/7 − d], with d = 1/(1000·2^j), j = 8..27, and half d/2. That is 20 segments, two lanes, run with `C2_MANIFEST=… air/c2m_prod.sh`.
- **Where the chain ends:** D27 ends at 30/7 − 7.45e−12, inside the 3/5 end sliver (30/7 − 1.37e−11, 30/7] (erratum E-δ0). The chain from P3 = D0 through D27 then meets it.
- **Floats entries:** from the committed geometry rule, generated before any run and committed before any segment runs; geometry_ok is enforced by the runner.
- **Reading:** as production (A). Each certificate stands alone; a failure is recorded with its reason, and no retry runs without a ruling.

## Predictions
- B5 (P3) certifies: 90%.
- D8–D27 all certify: 50%. Node precision against |F| and the outer branch point are untested below d = 1e−3, and tr M0 (tr Gamma) is about −0.0031 near the end, small against its error bound at that size.
- At least 15 of 20 certify: 75%.

## Addendum B-AIR (2026-11-29, before any Air run): a second lane on the Air, by the Bridge's ruling
**The ruling (relayed from Sumit by the Bridge, 11:4x):** the Air is the fleet's until the current work is done. Run a
second (B) lane there in parallel with B5 on the Mac, same scripts and commit, nice 10, pause-only guard, engine gate;
split the manifest so no segment runs twice, and state the split in the run log. One lane on the Air (Planetes's O-2
has priority there). If B5 fails, the Air lane stops at its next segment boundary.

- **The split.** The manifest's own lanes: the **Air runs lane A** (D8, D10, …, D26) and the **Mac runs lane B**
  (D9, D11, …, D27) once B5 has passed. Each segment runs exactly once. The Air lane starts before B5's verdict; the
  stop rule below covers a B5 failure.
- **The code is unchanged.** The Air directory `~/GitHub/ansatz-air-b2fix` gets the tracked files of this commit
  (`git archive`), plus the CAPD driver binary `scripts/c2_capd/build/c2_driver_v2`, byte-identical to the Mac's
  (sha256 bb511d44…; it is in C2-M's CODE hash). Every deployed file is hashed against the worktree, not against the
  deploy pipe, and the empty-file hash is rejected (rule 125).
- **Three Air-only environment differences, stated in advance:**
  1. **Two shared libraries.** The binary links Homebrew mpfr and gmp, which the Air does not have. The Mac's own
     `libmpfr.6.dylib` (sha256 3bcf49b4…) and `libgmp.10.dylib` (14123464…) ship in `lib/`, found through
     `DYLD_LIBRARY_PATH`, exported inside the segment runner (macOS strips DYLD_* at `/bin/zsh`'s launch). Same bytes,
     so the same arithmetic. A smoke test on the Air must show the driver loads them before launch.
  2. **Python 3.13.18** (the Air's `.venv313`; the Mac's is 3.13.12), python-flint 0.9.0 in both. ENVSTR carries the
     Python version, so the Air segments' CODE hash differs from the Mac's by that string only.
  3. **The engine gate's mpmath** runs under the Air's `.venv` (Python 3.14.10, mpmath 1.3.0).
- **Runners** (`air/b2air/`, new files; nothing that a running process executes is edited):
  - `job_air.sh`: the pause-only guard, PAUSE below 25% free memory (or 5 GB free disk), RESUME at 27% or more. That
    is above Planetes's ~20% line, so we pause first. Nothing is killed.
  - `c2m_segment_air.sh`: `air/c2m_segment.sh` with the Air's paths, the DYLD export and the deploy commit in the
    header in place of `git rev-parse`. Otherwise identical (diff in this commit).
  - `c2m_lane_air.sh`: `air/c2m_prod.sh` with the split stated in its first log line, and a `STOP_LANE` file checked
    before each segment.
- **The B5 rule.** If B5 on the Mac does not PASS, I create `STOP_LANE` on the Air at once. The lane finishes the
  segment it is in and stops, and I report.
- **Reading and predictions:** as the registration above, unchanged. The Air is slower and shared: per-segment wall
  time there is expected 1.5–2.5 h. The report trigger at 120 min applies to Mac segments; on the Air it is 240 min.

## Addendum B2-2 (2026-11-29, before any rerun): the self-test step scales with the distance to 30/7
**Why.** D8 (Air) ended NOT_CERTIFIED although every certificate condition held (|F| ≥ 2.847, |tr M0| ≥ 3.10e−3,
|Im tr M1| ≥ 0.702) and every control behaved: the verdict ANDs in the proof file's self-test, which uses a FIXED
central-difference step of 1e−6 in k. At D8 (about 3.9e−6 from 30/7, where the coefficient is singular) the finite
difference's own truncation error is 1.7e−5 (threshold 1e−8) and the ratio |FD dq/dk| / sup reads 1.00002
(threshold ≤ 1.0000001). A development diagnostic at D8 shows the error falling exactly as step² (1.7e−5, 1.7e−7,
1.7e−9 at steps 1e−6, 1e−7, 1e−8) and the ratio tending to 1: the proved sup is not breached; the gate is too coarse.
D9 (Mac) shows the same (5.0e−5; 1.00006). From D11 on, k_c + 1e−6 > 30/7 and the c0 constructor refuses.
Production (A)'s D1–D7 carry the same gate. **The Bridge's ruling (2026-11-29):** checkpoint-stop both (B) lanes
(Air after D10, Mac after D9) and production (A) after U28; record D8 and D9 as NOT_CERTIFIED for this reason and do
not count them; move (A)'s D1–D7 into this rerun; GO to draft this addendum.

**Records of the stopped run (not counted):** D8 NOT_CERTIFIED (self-test; conditions held); D9 NOT_CERTIFIED
(self-test; Mac, 12:45–13:47; its conditions held); D10 (Air) runs to its end and is recorded the
same way. Production (A)'s D1–D7 were **moved, not run**.

**1. The step.** In `selftest_B` (v7B), the central-difference step becomes
`step = min(1e−6, (30/7 − k_hi)/1024)`, computed exactly (`fmpq`, then `arb`), with k_hi = k_c + half. The thresholds
are unchanged: |D0 − FD| < 1e−8, |D1 − FD| < 1e−8, 0.5 < ratio ≤ 1.0000001, and the second-derivative overlap with
tolerance 1e−8. The divisor 1024 was chosen in development: /64 fails at D8 (6.4e−8), /256 fails at D1, D3, D5
(1.1–2.2e−8, where the 1e−6 cap or the step is too coarse); /1024 passes at every segment with margin ≥ 2.8×.

**2. Precision.** The self-test runs in Arb at 256 bits (`ctx.prec = 256`), and Arb encloses roundoff in each ball's
radius, which the thresholds see (`abs_upper`). Measured in development at all 28 segments (P3 and D1–D27; one Γ point,
`c2/b22_dev_step_scan.out`): truncation |D0 − FD| ≤ 3.54e−9 (largest at P3), falling to 3.49e−13 at D27; the
finite difference's ball radius (the roundoff) ≤ 3.2e−59 (at D27, step 7.3e−15). With all five Γ points, e1, and the
second-derivative overlap (`c2/b22_dev_fullgate.out`, at P3, D1, D7, D8, D16, D27): every self-test passes; worst
e0 3.54e−9, worst e1 2.70e−10. Both truncation (∝ step²) and roundoff (∝ 2^−256/step) are below 1e−8 at every
segment; double precision is not used, so no Richardson step is needed.

**3. Controls (must-fail and no-regression).**
- `B22_OLDSTEP=1` restores the fixed 1e−6 step: the self-test must FAIL at D8 (development: e0 1.74e−5, ratio
  1.0000204, FAIL).
- No regression: with the scaled step the self-test must PASS at P3/B5, where the old step passed (development: PASS,
  e0 3.54e−9).
- Both are run before the segments, as `c2m_selftest_ctl.py` (no cover, no certificate; the self-test alone).
- The registered segment controls (M1, M2F, M2T0, M2T1, M3, M4, engine gate B) are unchanged.

**4. Refusal is a stop.** If a segment's log shows the c0 constructor's refusal ("k outside (0, 30/7]") or any
Traceback other than M4's planted one, the lane STOPS before its next segment and I report. Implemented in the lane
runners (`air/c2m_prod_b22.sh`, `air/b2air/c2m_lane_air_b22.sh`), which also keep the STOP_LANE file.

**5. Code hash.** The change alters `_nve_route1_segment_v7B.py`, which is in C2-M's CODE files, so the code hash
changes and every node and cover record is recomputed (no reuse of D8/D9/D10 records). New labels `E1`–`E27`
(E_j = the old D_j segment), so no log or record collides with the stopped run's.

**6. Manifest and projection.** `C2_B2FIX2_MANIFEST.txt`: E1–E27 (the old D1–D27), split between the Mac and the
Air. Measured segment times: Mac 75 min (B5) to about 95 min (production U segments under load); Air about 107 min
(D8). With two lanes (Mac, Air) that is 14 rounds, about 22–25 h. Once production (A) has stopped (after U28), its
two Mac lanes are free, so a second Mac lane can run if the load stays under 8 (three lanes, about 15–17 h). The
three-lane option is for your GO.

**Development smoke test (isolated copy, before this commit):** `c2m_selftest_ctl.py` with the edited v7B gives
SELFTEST FAIL (rc 3) at E8 with `B22_OLDSTEP=1`, SELFTEST PASS (rc 0) at P3 and SELFTEST PASS at E8 with the scaled step.

**Predictions.**
- Both self-test controls behave as stated: 95%.
- E1–E27: at least 24 of 27 CERTIFIED, 70%; all 27, 50% (the registration's original 50%, for the same untested reasons
  near the end: node precision against |F| and tr M0 ≈ −0.0031).
- No segment stops on a constructor refusal: 90%.

### B2-2 amendment 1 (2026-11-29, after Neon's read: PASS WITH FIXES; before any rerun)
Neon found real, mostly pre-existing weaknesses in the self-test; the Bridge ruled them fixed before the rerun.
1. **The second-derivative check.** Neon asked to replace `overlaps` by |e2 − FD| < 1e−8. Measured in development
   (`c2/b22_dev_e2_radii.out`): e2 = `d2kc0` is a loose enclosure **by design** (radius 7 at P3, 1.3e3 at E8, 1.4e6 at
   E27; it is a bound used elsewhere), so |e2 − FD| < 1e−8 would fail at every segment. **Changed to containment:** e2
   must be finite and must CONTAIN the FD value widened by 1e−8 (`e2.contains(f2 + 1e−8·UNIT)`, both components).
   Containment is strictly stronger than the old overlap and cannot pass on an indeterminate ball. **This departs from
   Neon's wording, for the measured reason above; flagged for the Bridge.**
2. **The ratio tests in Arb.** `dq_sup` returns a point arb (radius 0). Now: |FD dq/dk| lower > sup upper / 2, and
   |FD dq/dk| upper ≤ 1.0000001 × sup lower; e0 and e1 compared in Arb (`abs_upper() < 1/10^8`), no float casts.
3. `assert ctx.prec >= 256` at the start of `selftest_B`.
4. **Controls, exact exit codes** (3 = FAIL, 0 = PASS; a crash's 1 satisfies nothing): old step at E8 → 3; scaled at
   P3 → 0; scaled at E27 → 0; planted D0 (+1e−6) at E8 → 3 and at E27 → 3; planted sup (×0.999) at E27 → 3; planted e2
   (shifted by 10·radius + 1) at E8 → 3. `B22_PLANT` acts in the control processes only. The Mac lane runs all seven
   before any segment and stops unless every code is exact.
5. **Disclosure** (in `selftest_B`'s docstring and here): 1024 was calibrated on the target segments, so the self-test
   is a calibrated internal-consistency gate, not an out-of-sample test. A step proportional to (30/7 − k_hi) only
   reduces the finite difference's truncation error; it cannot make a wrong derivative pass.
6. **Minor.** `selftest_step(kc)` asserts R1_KC agrees with the k_c it is called with. Float scan of the call chain
   (`q_ball`, `dq_sup`, `d2kc0_B`, `c0_at`, `laurent`/FieldB): `fieldB_for`'s two float uses are an assertion and a
   cache key; `FieldB.at` uses float midpoints only to pick the nearest cached centre; `FieldB.box` converts a box
   radius to float with a ×1.0000001 inflation (relative rounding ≤ 1.1e−16, so outward) and bounds over the square
   z + [−r, r]² (`sup_box`), which contains the box. No unsound cast found. M4's planted Traceback is now matched by
   its exact site (`scripts/c2m_log_check.py`: one Traceback, inside the `=== control M4` section, ending in the
   node-precision AssertionError from `_nve_c2m.py` `node_precision`); any other Traceback or the constructor refusal
   stops the lane. Checked on the D9 and U08 logs (pass) and a planted bad log (stop, rc 4).

**Amendment 1, item 1 corrected (2026-11-29, before any segment):** the first control run (02f357d) gave rc 3 for the
scaled step at P3 and at E27 (required 0). Cause: the containment widened the FD value by 1e−8·UNIT, a complex box,
while at the two Γ points on the real axis e2's imaginary part is a point (radius 0), so no widened box fits inside
it. Corrected to contain the whole FD ball in e2 widened by 1e−8 (`(e2 + 1e−8·UNIT).contains(f2)`), with every ball
finite. This still rejects an indeterminate FD ball (Neon's concern) and is valid where e2 is thin. The controls are
rerun at the corrected commit; the failed run is kept in `v7/b22_ctl.log`.

## Addendum B2-3 (DRAFT, 2026-11-29; for the Bridge's read; no code changed, nothing deployed)
**What was seen (production (A), check worktree, code d0cab6c, which is NOT changed).** In U27 and U28, the segments
nearest 30/7, 20 cells' glue (`_nve_c2_capd.py drive`) crashed with a Traceback instead of refusing. In U1–U26 there
were none. They follow two paths, classified from every `rc None` cell's output (`scratchpad classify_crash.py`):
- **(P1) 11 cells:** `initial()` returned an initial set whose radius vector `r` holds a non-exact or non-finite ball.
  `write_input` → `me()` → `arb.man_exp` then raises `ValueError: man_exp requires an exact, finite value`
  (`_nve_c2_capd.py:202 → :105`).
- **(P2) 9 cells:** `V7.C0.start()` raises `AssertionError("start: the d/dk start integrals are not finite")`
  (`_nve_v7_c0.py:117`). `initial()` lets it escape (`_nve_c2_capd.py:137`) because `drive()` catches only RuntimeError.

**Why no crash can count toward a certificate (checked in b2fix 664aa5d, `scripts/_nve_c2m.py`, the same file as at
d0cab6c).**
- `run_cells` deletes any earlier record before it launches a cell (l. 179), and it reads the record only if the file
  exists, else `None` (l. 191).
- `accept(None)` returns `ok=False, "no record (the glue crashed)"` (l. 122–123). A record from another run fails the
  nonce check (l. 124–125).
- `cover` makes a leaf only when `acc["ok"]` (l. 220–221). Any other cell is split while its level is below 2, and at
  level 2 the cover STOPS (l. 222–226).
- `cover_gate` asserts `stop is None` (l. 339) and asserts `ok` and H1–H4 for every leaf (l. 346). l. 270 also asserts
  `stop is None`.
- So a crash can only cost a segment, never certify one. The cost is real: near 30/7 a crash at level 2 stops the
  cover, and in the B2-2 lanes any unexpected Traceback stops the LANE (`c2m_log_check.py`).

**Fix (b2fix only).** In `scripts/_nve_c2_capd.py` `initial()`:
1. (P2) Around `c.start(acb(ZB))`, catch `AssertionError` ONLY when its message is exactly the named start message, and
   re-raise it as `RuntimeError("start: the d/dk start integrals are not finite")`. Every other AssertionError still
   propagates unchanged.
2. (P1) Before `initial()` returns, if any component of `x`, `C` or `r` is not finite or not exact, raise
   `RuntimeError("initial set not finite/exact: <which vector, index>")`.
3. `drive()` already turns RuntimeError into `rc 2`, `refused = ["REFUSED start: …"]`, with no Traceback (l. 278–284).
   Nothing else changes. Note: b2fix already has `d2kc0`'s finiteness refusal (l. 145–146, base2 read item 7), which
   d0cab6c lacks, so some (P1) cells may already be refused under b2fix. The new check covers every component anyway.

**Controls.**
- **Must-fail (2):** with `C2_PLANT=R_INF` (r[0] set to +inf just before the check) and `C2_PLANT=START_NF` (the named
  AssertionError raised in place of `start()`), one cell's `drive` must end with:
  - rc 2,
  - `refused` holding the named message,
  - and NO "Traceback" in its output.
  The harness `scripts/c2m_initial_ctl.py` exits 0 PASS or 3 FAIL. `C2_PLANT` cannot reach a cover cell, because
  `base_env()` pops it (`_nve_c2m.py` l. 103).
- **No-regression:** E1 (CERTIFIED under 664aa5d) is rerun under the new code. Its cover JSON (cells, accept records,
  leaves, M), its verdict JSONs and its outcome lines must be identical. The comparison excludes only `code`, `base`,
  file names, `run_id`/nonces, `t_capd`, `wall` and timestamps, and it is a full-record diff (rule 127).
- `c2m_log_check.py` is unchanged: any OTHER Traceback still stops the lane.

**Deploy.** Commit before any run, then run the controls, then the no-regression rerun. Then deploy at a segment
boundary for each lane:
- Mac lane M: pause its loop while a segment runs; after `C2M_SEGMENT_DONE`, update the files; resume.
- Air lane A: the same, with a hash-checked copy from git objects.
The code hash (F2) changes, so later E-segments carry a new code hash. Segments already certified keep theirs.

**Stop rules.** Any control fails, or the no-regression diff is not empty: halt. No lane gets the new code.

**B2-3, approved by the Bridge (2026-11-29), with one addition: real-case replays.** One actual crashed U28 cell of each
path is replayed with the cover's own geometry and environment, under the new code, in the b23 worktree (branch
`personal/2026-11-29-b23-fix`), outside both production trees (`scripts/c2m_initial_ctl.py`,
`data/nve/route1_check/b23_run_ctl.sh`).

**Baseline before the fix (code 664aa5d unchanged; the harness was not yet committed; diagnostic only;
`v7/b23_ctl.log` [before-fix-664aa5d]).**
- Both plants were ignored by the old code (rc 0, a full CAPD run). So the plant controls can fail.
- P2 replay (U28 L0_21): CRASHES under b2fix too, with `AssertionError: start: the d/dk start integrals are not finite`.
- P1 replay (U28 L0_11): does NOT crash under b2fix. The glue completes, with rc 0 and F ≈ ±8e11, which is not
  certifiable and is judged by accept(). b2fix's earlier base2 fix (2469380, d2kc0 and the glue refuse non-finite)
  already keeps r finite there. So the P1 path is not reproducible in b2fix. Its guard is checked by the R_INF plant,
  and the P1 replay under the new code must give the SAME rc 0 record as the baseline: no new refusal, no crash.

**Required after the fix:**
- plant R_INF: rc 2, "initial set not finite/exact", no Traceback;
- plant START_NF: rc 2, the named start message, no Traceback;
- P2 replay: rc 2, the named start message, no Traceback;
- P1 replay: rc 0, as in the baseline, no Traceback.

## Addendum B2-4 (2026-11-30, the Bridge's GO for option 1; committed BEFORE the new M1 is written or run): M1 at a resolved reference precision
**What was seen.** Mac lane M, E19 (code ca7326772a48a891, HEAD 993c9e6): OUTCOME CERTIFIED, M2F/M2T0/M2T1 ALARM, M4 rc 1,
engine gate B 5/5, but control M1 FAILED. In 14 of 25 cells (L0_0–3, L0_5–14), F's point value is not contained in the
cell's F enclosure. T0 and T1 are contained everywhere. Under this registration's bar (Control B5: "CERTIFIED with no
ALARM, M1, …"), **E19 is NOT PASSED (M1)**, and so is every later segment until the new M1 below passes on it. Every
earlier segment passed M1 (Mac E1–E17, Air E2–E12).

**Diagnosis (read-only; `m1hp/diag/`).**
- `e19_m1_diag_*.out`: all 14 failing cells were recomputed. In every one the reference ball and the enclosure
  OVERLAP. None is disjoint, so the failure contradicts no enclosure: the control lacked the resolution to decide.
- `enc_radii.out`: the narrowest enclosure over F/T0/T1 and the leaves, per segment, is ALWAYS T0. It shrinks by
  11.6, 10.6, 8.7, 7.5, 7.1, 6.8, 6.2, 5.6 and 5.0 per two segments (Mac E1→E19). Measured: E17 5.61e-10, E19 1.13e-10.
  The old reference's F ball stays at about 6e-7, so containment was bound to fail once the F enclosure came near it
  (F: E17 6.62e-6 passed, E19 1.28e-6 failed).
- `m1_radius_probe_E19_L0_0.out`: the reference ball's width is the Taylor truncation of the walk. The field c0 is good
  to about 1e-74, and the monodromy entries' radii are about 1e-12 at the old order NT = 70. Forming F
  (tr(M1 M0 M1⁻¹ M0⁻¹) − 2, with entries up to about 22) multiplies that by about 1e5. Measured F radius at E19 L0_0:
  6.4e-7 (NT 70), 3.1e-16 (NT 100), 3.9e-28 (NT 140). That is about 2^−(NT−70) times 6.4e-7, as the tail bound
  Kc·x^(NT+1)/(1−x) with x = 1/2 predicts.

**1. The rule (from the Bridge; checked per cell at run time, not assumed).** In every cell it checks, the reference
point ball's largest radius over F, T0 and T1 (real and imaginary parts) must be ≤ 1/100 of that cell's narrowest
enclosure radius over F, T0 and T1 (real and imaginary parts).
- **Precision needed per segment.** It is 1/100 of the narrowest enclosure. Measured: E19 1.1e-12. Projected, at the
  LARGEST observed shrink, 11.6 per two segments, i.e. 3.41 per segment, from E19's 1.13e-10, divided by 100:
  E20 3.3e-13, E21 9.7e-14, E22 2.9e-14, E23 8.4e-15, E24 2.5e-15, E25 7.2e-16, E26 2.1e-16, **E27 6.2e-17 (worst
  case)**. This corrects the Bridge-relayed "~1e-11" for E27: that figure was my F-only estimate, and the rule's
  narrowest quantity is T0.
- **Engine and precision.** The order is derived from the measured scaling: 6.4e-7 · 2^−(NT−70) ≤ 6.2e-17 needs
  NT ≥ 104. **NT = 140 is used.** It measured 3.9e-28 at E19, a margin of about 2^36 for error in the projection, at
  about 28 s a point (old: 15 s).
- **The engine is the OLD M1's reference engine, unchanged except for the Taylor order.** That is
  `V.evaluate(k.real, k.imag, S6.REF)`: the v2 walk with v7B's native step and FieldB, around the circle polygon Γ and
  the lasso of S6.REF, in python-flint 0.9.0 (FLINT/Arb ball arithmetic) at ctx.prec = 256 (asserted). Only the module
  constant `V.NT` changes (70 → 140). The native step reads it at call time, and the run asserts this by recording the
  radii.
- **Same engine across all segments.** Its files are byte-identical at every commit a segment ran on
  (`git diff a2cfe17 993c9e6` over proto, v2–v7, v7_c0 and v7_floatsB is empty). v7B changed only in `selftest_B`,
  which `evaluate` does not call.
- **Independence from the CAPD cover.** Different integrator (an Arb Taylor walk, not CAPD's C++/MPFR C2-4 glue),
  arithmetic library, loop discretisation (Γ and the lasso, not LOOP0/LOOP1) and error control. M1 reads the cover
  file only for the cells' centres and enclosures; no CAPD output enters a reference value. **Shared, and not tested by
  M1 (unchanged from the old M1):** the equation (q from c0 and f0), the c0 start values at the base point (V7.C0.start,
  Arb quadrature at rel_tol 2^−240) and the segment geometry.
- **Point.** As the old M1: each leaf's centre `acb(c.real.mid(), c.imag.mid())` from the cover's exact cell. The
  production labels differ from BOX, so no step 0' samples are involved.

**The new M1 (`scripts/c2m_m1hp.py`, a NEW file; `_nve_c2m.py` and every file a lane runs are untouched).** Records
are per cell, resumable jsonl, now WITH the point values and radii (the old M1 kept only booleans). Verdict per segment:
- **ALARM** if any cell's reference ball and enclosure are DISJOINT (a contradiction between two rigorous enclosures;
  reported at once);
- else **FAIL** if any cell's reference is not contained;
- else **UNRESOLVED** if any cell breaks the rule (fail-closed: not a pass);
- else **PASS**.
Plants run only under `M1HP_PLANT`, are written to separately named files, and are refused in grading.

**2. Controls (each can fail; all run before any grading).**
- **(a) Agreement.** On every Mac (E1–E17) and Air (E2–E12) segment where M1 passed, all 25 cells:
  - recompute the OLD reference (NT = 70). Its containment booleans must equal the original `c2m_<L>_M1.jsonl`
    record for every cell (shows the old reference was recomputed faithfully);
  - compute the NEW reference (NT = 140). It must lie INSIDE the old reference ball, for F, T0 and T1, in every cell.
  - Air inputs are copied to the Mac read-only, with sha256 recorded at both ends.
  - **Any mismatch or any new value outside its old ball: STOP and report.**
- **(b) Planted error.** Shift one reference value (E17 L0_0, T0, the narrowest quantity, real part) by 10× its cell's
  T0 enclosure radius. The new M1 must FAIL on that cell, and only on it. The same plant is repeated on E19 L0_0 after
  E19's regrade.
- **(c) Planted resolution failure.** The new M1 at NT = 70 on E19 must reproduce the old FAIL: exactly the 14 cells
  (L0_0–3, L0_5–14) not contained, none disjoint, with the rule reported broken.

**3. Regrade (only after (a)–(c) are as required).**
- Run the new M1 alone on the saved covers, reading the cover files only, with no CAPD recompute. It runs on Mac
  E19, E21, …, E27 and on every Air segment from E14 on, as each completes, plus any earlier segment whose old M1
  failed.
- Grade each segment against the full bar: OUTCOME CERTIFIED with no ALARM, M3 fired, M2F/M2T0/M2T1 ALARM (rc 3), M4
  trips (rc 1), engine gate B n/n, and the NEW M1 PASS.
- Segments whose old M1 passed keep that grade; control (a) covers them.
- Cost: about 12 min a segment on one core. Up to two processes on the Mac (10 cores, load about 5 with lane M and
  production (A)); paused, never killed, under pressure.

**Stop rules.** (a), (b) or (c) not as required: halt, no regrade, report. Any ALARM in the regrade: report at once.

**B2-4 limits (the Bridge's line, 2026-11-30).** The new M1 is independent of the CAPD cover in its integrator,
arithmetic and error control. The shared inputs (the equation, the c0 start integrals at the base point, the segment
geometry) are common-mode, as with the old M1. So M1 checks the CAPD enclosure against an independent integration of the
SAME problem statement. It does not check the statement itself.

**B2-4 controls (b) and (c), results (2026-11-30, code 4fe4a56; `m1hp/mac/`, `m1hp/logs/`).**
- **(c), coarse reference (NT 70) on E19: AS REQUIRED.** FAIL; not contained in exactly the old 14 cells (the same
  set as `c2/c2m_E19_M1.json`); none disjoint; rule broken in all 25 (worst point/(enc/100) 5.8e5).
- **(b), planted shift (E17 L0_0, T0 real part + 10x its enclosure radius): caught (ALARM). The registration's
  wording "FAIL" was imprecise (Bridge).** The control needs the plant NOT to pass. The 10x shift makes the planted
  point disjoint from its enclosure, and the verdict ranks that as ALARM, above FAIL. Only L0_0 is flagged. The other
  24 cells are contained with the rule holding (worst point/(enc/100) 1.3e-16).
- **Coverage.** Together the two controls exercise both failure branches: disjoint → ALARM by (b), overlap but not
  contained → FAIL by (c). No sub-radius shift is run (Bridge).

## Addendum B2-5 (2026-11-30, the Bridge's GO for option 1; committed BEFORE it is built): the ellipse samples at order 140
**What happened, recorded as it happened.** Mac lane M, E23 (HEAD 993c9e6), outcome **ALARM (ellipse control
undecidable at order 70; lane stopped fail-closed).**
- The cover was accepted. The certificate conditions held: |F| ≥ 2.8506, |tr M0| ≥ 0.0031, |Im tr M1| ≥ 0.7022.
- But v6's control "proved M ≥ sampled on the ellipse" returned False, so OUTCOME is ALARM, verdict rc 3.
- The M2 plants then asserted "M2 needs a completed real verdict", as designed. Those Tracebacks stopped the lane
  (B2-2 item 4) after E23; E25 and E27 did not run.
- M4 tripped. The old M1 FAILed in all 25 cells (B2-4).

**Diagnosis (`m1hp/diag/e23_ellipse_nt.py` and `.out`; read-only).**
- All 8 ellipse samples OVERLAP the cover's proved M in F. |F| lower is 2.3e-7 below M, upper is 7.9e-7 above.
  None lies above M. T0 and T1 are decided below M.
- At order 140 all 24 comparisons are decided below M, with F's margin about 3.7e-8. Every order-140 value lies
  inside its order-70 ball.
- So the order-70 sample ball (about 7e-7) became wider than the true gap between M and |F|: the same resolution
  failure as B2-4's M1.

**1. Scope.** ONLY the 8 ellipse samples of v6's "proved M ≥ sampled" control are evaluated at Taylor order
V.NT = 140 (B2-4's derivation), under node-file keys with the suffix `|nt140`.
- The nodes, the held-out points, the interpolation, the conditions, engine gate B and M4's real node-precision check
  stay at order 70, unchanged. Gate B compares the 50-digit HP engine (accurate to about 1e-23) with the node balls, so
  order-140 node balls would break the two-implementation rule (option 3, rejected for now).
- Same comparison (`samp ≤ M` on balls' upper ends), still fail-closed: an undecidable sample still ALARMs.
- The M2 plants read the ellipse samples the real verdict used, which are now the order-140 ones.

**Implementation.** `scripts/_nve_c2m.py` is NOT edited. It stays byte-identical at 993c9e6, so the code hash that
made every saved cover is unchanged and the cover checks keep testing what they tested. A NEW file,
`scripts/c2m_b25.py`:
- imports `_nve_c2m` as it is;
- adds a THIRD asserted-text substitution to the v6 verdict source (the `get(…ellipse…)` line), the same mechanism as
  C2-M's two;
- stamps the verdict records with **CODE_B25** = sha256(cover code, c2m_b25.py's bytes)[:16], with BASE, proof file,
  node file, verdict JSON and log named from it. So no B2-5 record can be mistaken for, or overwrite, a 993c9e6 one,
  and the original E23 records stay as they are;
- substitutes the two cover-code asserts (`make_proof`, `cover_gate`) to compare with the COVER code computed from the
  unchanged files, asserted to find their text.
New runners: `air/c2m_segment_b25.sh` and `air/b2air/c2m_segment_air_b25.sh`. Each is the existing segment runner
with its verdict, M2 and M4 stages calling `c2m_b25.py`, plus a per-segment ELL plant (control ii, below), with gate B
on the B2-5 node file. `air/c2m_verdict_b25.sh` runs the verdict stage alone from a saved cover. `air/c2m_prod_b25.sh`
is the lane runner from E25.

**2. Controls (each can fail; run before the E23 regrade and the lane resume).**
- **(i) No-regression on E21** (CERTIFIED at 993c9e6), verdict stage alone from its saved cover:
  - identical OUTCOME line;
  - identical F, tr M0 and tr M1 condition lines, held-out lines, planted-zero line and node-balls line;
  - the node values identical (order 70, recomputed);
  - the ellipse check True.
  Only timings, file names, code stamps and the ellipse overestimate factors may differ.
- **(ii) Must-fail plant on the ellipse check (`C2M_PLANT=ELL`).** Sample j = 0's F is rescaled IN MEMORY, never in the
  node file, so its |F| lies 10× the decided margin ABOVE M_F: |F'| = M_F + 10·(M_F − |F|upper). The check must
  return False and the verdict ALARM (rc 3), with no Traceback.
  - Run on E21 and on E23. It is also run on every later segment, as a per-segment control.
  - Without it, a check that always said True would pass (i).
- **(iii)** M2F, M2T0 and M2T1 must still ALARM (rc 3), and M4 must still trip (rc 1), under c2m_b25.py, on E21 and
  E23.

**3. E23's record.**
- E23 stays recorded as above.
- The order-140 regrade of E23's verdict from the saved cover is labelled **post-result** (run after the ALARM was
  seen, under a mechanism registered after it).
- E23 also needs B2-4's new M1 to PASS before it can pass the full bar.

**4. Resume and deploy.**
- **Mac:** after (i)–(iii) are as required, the E23 regrade runs, then lane M resumes at E25 with
  `air/c2m_prod_b25.sh`. It reruns the seven self-test controls first, as before.
- **Air:** deploy at a segment boundary before its E22, with the loop paused while no segment runs, and sha256 matched
  at both ends against git objects.

**Stop rules.** (i), (ii) or (iii) not as required: halt, no regrade, no resume, report. Any ALARM in the regrade or in
a resumed segment: the lane stops as before; report.

**B2-5 results (2026-11-30; `b25/`).**
- **Run history on E21.**
  - Run 1, at add20dc, failed closed: c2m_b25.py had missed cover_gate's per-cell nonce check ("its record is not
    this code's run"). No evaluation was done. Fixed in 2f32ee1.
  - Run 2 was launched before 2f32ee1 was committed, because the commit chain broke on an ignored log. It was stopped
    after 20 s, and its log and partial files are kept aside, unused (`b25/run2_uncommitted/`).
  - Run 3, at 2f32ee1, counts.
- **Controls on E21 (run 3): ALL AS REQUIRED.**
  - (i) The verdict lines (25 of 25) and node records (5 of 5) are identical to 993c9e6, and the ellipse check is True
    (`b25_noreg_E21.out`). The harness's first diff run mis-aligned on the new `nt140:` lines and was fixed before the
    counted run.
  - (ii) ELL: the check is False, ALARM, rc 3.
  - (iii) M2F/M2T0/M2T1 ALARM (rc 3); M4 rc 1. Engine gate B 5/5.
- **E23, POST-RESULT regrade of the verdict stage from the saved cover (b232b2c): CERTIFIED.**
  - The ellipse check is True. ELL plant: ALARM (rc 3, margin 3.65e-8). M2F/M2T0/M2T1: ALARM. M4: trips. Gate B: 5/5.
  - Against the original run, the ONLY differing line is the OUTCOME (ALARM → CERTIFIED). Every node record and every
    other verdict line is identical (`b25_E23_vs_original.out`).
  - **E23's grade: verdict CERTIFIED (post-result, B2-5). Still NOT PASSED until B2-4's new M1 passes on it.**

**B2-4 results (2026-11-30; branch personal/2026-11-30-m1hp, `m1hp/`).**
- **Control (a), agreement: AGREE on all 15 segments** (Mac E1–E17, Air E2–E12), 25 cells each. In every cell the
  recomputed order-70 reference reproduced the original M1 record, and the order-140 value lies inside the old ball for
  F, T0 and T1.
- **Regrade with the new M1** (order 140; launched through `tools/guarded_launch.sh`): **PASS on E19, E21 and E23.**
  - In all 25 cells of each: none disjoint, all contained, the rule held.
  - Worst point/(enc/100): 5.8e-16, 2.7e-15 and 1.1e-14. It grows about 5x per segment, still about 1e-11 or less by
    E27.
- **Full bar (`m1hp/fullbar.py`, `fullbar_E19_E23.out`): E19 PASSED, E21 PASSED, E23 PASSED (verdict stage POST-RESULT,
  B2-5).**

## Addendum B2-6 (2026-11-30, the Bridge's GO; committed BEFORE it is built): a log check that sees a segment that never ran, and the Air resume
**What happened.** The B2-5 Air deploy (b232b2c) matched sha256 on all 4 files and resumed the Air loop at 07:04:50.
- But the deploy wrote files with `git show > file`, which drops the mode. git stores the runners as 100755; they
  landed as 644.
- The loop calls `b2air/c2m_segment_air.sh` directly, so E20, E22, E24 and E26 failed at exec ("permission denied"),
  within one second, and the lane ended.
- **Recorded as: E20, E22, E24, E26 NOT RUN (deploy mode defect), not as failures of the work.** No cover, verdict or
  record exists for them, and no outcome was produced.
- The mode was restored (chmod 755; content hashes unchanged). The four error-only logs are kept as
  `v7/c2m_E2x_permdenied_20261130_0704.log` on the Air (a copy of E20's is in `b26/`).
- **The gap:** B2-2 item 4's `scripts/c2m_log_check.py` looks only for a refusal or an unexpected Traceback, so it
  passed those logs ("ok", exit 0): a vacuous pass. **And a content hash does not see the file mode.**

**1. `scripts/c2m_log_check2.py` (a NEW file; `c2m_log_check.py` is untouched, because Mac lane M calls it).** It keeps
every check of the old one and also REQUIRES, in the segment log:
- "=== C2M_SEGMENT_DONE <label>" not followed by STOPPED or NOT_RUN;
- a "cover rc 0" line;
- a "verdict rc" line.
Otherwise exit 4.
- **Must-fail tests:** the E20 permission-denied log → 4; the Mac E21 log truncated just before its DONE line → 4.
- **Must-pass:** Mac E19 and E21, and Air E18 → 0.
- **Mac lane M** keeps the old check in its running runner. **My watcher runs `c2m_log_check2.py` (read-only) on each
  finished Mac segment log (E25, E27) and reports its exit code**, which closes the silent-death exposure without
  touching a running script.

**2. Air resume at E20.**
- `b2air/c2m_lane_air_b25.sh`: a copy of `c2m_lane_air_b22.sh` that resumes FROM a label (as `air/c2m_prod_b25.sh`)
  and calls `c2m_log_check2.py`. It reruns the seven self-test controls first, as before.
- `tools/air_deploy.sh COMMIT files…`: writes each file from its git blob, SETS its mode from git
  (`git ls-files -s`), and verifies content (sha256) AND mode at both ends.
- `tools/air_verify.sh COMMIT files…`: run immediately before the Air launch. It checks every Air code file the lane
  runs against the blob and mode at the deploy commit. Any mismatch refuses the launch. The Air copy is not a git
  checkout, so this replaces the launch guard there.
- The lane is launched under `b2air/job_air.sh` (pause-only guard) as `b25air_A`.

**Stop rules.** A must-fail test that passes, or a must-pass that fails: halt and report, no resume. A refused verify: no
launch; report.

**Chain result (2026-11-30, m1hp 6b09262; `m1hp/fullbar_chain_E1_E27.out`): all 27 segments E1–E27 PASS the full bar.**
- Mac lane M: 14 of 14. Air lane A: 13 of 13.
- E1–E18 pass with the old M1. Control (a) shows the new reference agrees with the old on all 18.
- E19–E27 pass with the new M1 (B2-4). Worst point/(enc/100): 5.8e-16 (E19) rising to 1.4e-13 (E27), against the
  rule's 1.
- E20–E27 pass with B2-5's ellipse samples at order 140 (in lane). E23's verdict stage is POST-RESULT.
- E20, E22, E24 and E26's first attempts are recorded NOT RUN (deploy mode defect, B2-6); they then ran and passed.
- **Not established here:** anything beyond this registration's segments. In particular, where the chain meets the 3/5
  end sliver (erratum E-δ0) is as stated in the D8–D27 section, not re-derived.

## Addendum B2-7 (2026-11-30 late evening, the Bridge's GO; committed BEFORE any deploy or run): closing the U28 gap at spin 0.6
**Why U28 failed** (read-only, `v7/c2m_U28.log`).
- It ran at d0cab6c, before B2-3. Several of its top cells' glue crashed (rc None), and the cover stopped at R/20, so
  there was no verdict.
- Its k-box radius (17/16 of its half-width 61/14000) reaches past 30/7, where the start integrals stop being finite.
  The failure is geometric, not chance.

**The split** (the P3/E-chain geometry; exact rationals checked):

| label | interval | k_c | half | k-box top |
|---|---|---|---|---|
| F1 | [7493/1750, 14993/3500] = [30/7 − 4/1000, 30/7 − 2/1000] | 29979/7000 | 1/1000 | 30/7 − 8.75e−4 |
| F2 | [3743/875, 7493/1750] = [30/7 − 8/1000, 30/7 − 4/1000] | 14979/3500 | 1/500 | 30/7 − 1.75e−3 |
| F3 | [171/40, 3743/875] = [4.275, 30/7 − 8/1000] | 59869/14000 | 19/14000 | 30/7 − 6.47e−3 |

- Together they cover [4.275, 30/7 − 2/1000] = U28 exactly (checked by the Bridge as well): F3 starts at U27's top,
  F1 ends at P3's bottom, and consecutive endpoints are equal.
- **Floats entries:** from the committed geometry rule `scripts/_nve_v7_floatsB.py`, generated at a754b5b through the
  launch guard. All three have `geometry_ok` True; they are committed here, in `data/nve/eps/route1_floats_v7B_3_5.json`.

**How it runs.** The certified pipeline, unchanged:
- the cover (refinement rule, R/20 STOP);
- the B2-5 verdict, with M2F/M2T0/M2T1, M4 and the ELL plant;
- engine gate B;
- `c2m_log_check2.py`, via `b2air/c2m_segment_air_b25.sh`.
Lanes:
- `b2air/c2m_lane_air_u28.sh LANE FROM`, a copy of the B2-6 runner whose manifest comes from `C2_MANIFEST`
  (`C2_U28_MANIFEST.txt`).
- Three lanes X/Y/Z, one segment each, all three in parallel, with 2 cover workers each, so 6 Air cores. Each runs
  the seven self-test controls first.
- Under `b2air/job_air.sh` (pause-only).
Launch:
- deployed at THIS commit with `tools/air_deploy.sh` (content and mode);
- `tools/air_verify.sh` over every Air code file gates the launch (the Air copy is not a git checkout, so this stands
  in for the launch guard);
- a `memory_pressure` check on the Air at launch.
The new M1 (B2-4) grades each segment on the Mac afterwards, from the copied cover.

**Measured resources:**
- one CAPD cell: peak RSS 42.6 MB, 235 s CPU (a real E25 cell, `/usr/bin/time -l`, at af8ebe7 through the guard);
- verdict stages: at most 117 MB (U/E logs);
- `tools/rss_sampler.py` (read-only) samples each lane's whole process tree every 15 s and reports the peak per segment.

**Prediction:** about 65% that all three certify. The new risk is F1's top cells, nearer 30/7 than any U cell (though
farther than P3's, which certified).

**Pre-stated readings** (the Bridge's):
- **All three certify** (full bar, with the new M1 PASS): the gap is closed, and [4, 30/7 − 1/500] at spin 0.6 is fully
  certified. Together with v1.4.0's pieces, the whole of [4, 30/7] is certified at spin 0.6.
- **Some certify:** exactly which sub-stretches are certified and which stay numerical-only is reported. Nothing is
  generalised.
- **A glue crash or a stopped cover:** no reading for that segment, with the cause from its log, and no in-run patch.
- **A control that misbehaves** (ELL not ALARM, M2 not ALARM, M4 not tripping, a gate miss, the new M1 not PASS): NO
  READING for that segment.

**Stop date: Tue 1 Dec 2026 03:30 IST**, pause-only. Check-in at 25% of wall time against the E20–E26 per-segment
rate (66–79 min).

**Not decided here:** whether this becomes a release (v1.4.1, or an amendment to the dataset record). Zenodo and tags
are not touched.

**The guard (B2-7 condition 2):** af8ebe7's `.venv*` skip is REVERTED (a754b5b), because `.venv313` is not gitignored.
A Mac launch needing a venv interpreter uses one outside the repo.

**B2-7 RESULT (2026-12-01).** **All three certify: by the pre-stated reading, the U28 gap is closed, and [4, 30/7] at spin
0.6 is fully certified by interval certificates.** That is v1.4.0's [4, 4.275] and [30/7 − 1/500, 30/7], plus
F3, F2 and F1. The prediction (65%) held.

| segment | in-lane outcome | gate B | new M1 (worst point/(enc/100)) | full bar | peak RSS, whole lane tree | wall time |
|---|---|---|---|---|---|---|
| F1 | CERTIFIED (B2-5 verdict; ELL, M2, M4 as required) | 20/20 | PASS (7.5e−25) | PASSED | 164.1 MiB | 2 h 05 min |
| F2 | CERTIFIED (the same) | 22/22 | PASS (2.0e−25) | PASSED | 164.0 MiB | 2 h 07 min |
| F3 | CERTIFIED (the same) | 18/18 | PASS (5.3e−25) | PASSED | 163.7 MiB | 2 h 04 min |

- **Joins** (`m1hp/u28_join_check.py`, exact rationals, read from each segment's own verdict line): F3 starts at U27's
  top 171/40; consecutive endpoints are equal; F1 ends at P3's bottom, 30/7 − 1/500.
- **Pace:** the cells ran about 1.5× slower than the single-lane E runs, because all three lanes and tabula's S1 leg
  shared the Air's 8 cores.
- **Peak RSS** (`b27/u28_rss.log`) is sampled every 15 s over each whole lane tree.
- **Run history:**
  - a false start at 23:28:30: a shell loop passed one argument, the runners exited with "usage", and nothing ran (logs
    in `b27_false_start/` on the Air);
  - F3's first new-M1 grade failed closed on a missing floats entry in the grading tree (no result; fixed in eceff05).
- **Not decided here:** a release (v1.4.1 or a dataset amendment) is a separate decision.

**Erratum B2-7-a (2026-12-01, found by the independent cold read of the v1.4.1 candidate).** The "Why U28 failed"
paragraph above says U28's k-box radius is "17/16 of its half-width". **That is wrong: the radius is 17/8 × half**,
R = half·(ρ + 1/ρ)/2 with ρ = 4, which is 17/16 of the full width. For U28, R = 17/8 × 61/14000 ≈ 9.26e−3, so its
k-box reaches 2.9e−3 past 30/7. The explanation stands; only the stated factor was wrong.
- The table's k-box tops for F1–F3 and the cover files already use 17/8 × half.
- No number, run or result is affected. The original sentence is left as written.
