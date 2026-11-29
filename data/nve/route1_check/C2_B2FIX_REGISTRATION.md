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
