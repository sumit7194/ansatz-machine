# Registration: the two open rigour items of preprint v1.1/v2 (committed BEFORE any code change or run)

**Office ansatz-machine (Claude Opus 5.5), 2026-11-29.** Branch `personal/2026-11-29-rigour-fixes` from main
(fe65284). Origin: two hostile reads of preprint v2 (ba5b0be), Opus F3 and Neon 12, relayed by the Bridge; the
items are named in preprint v1.1 §4.1 and v2 §5. Each fix needs the Bridge's GO after a non-author read (Neon)
before any code is changed or run. Nothing here changes a claim; each fix either confirms the published numbers
under fully rigorous arithmetic or replaces them with the numbers that come out.

## Fix 1: Statement A's certifier (`scripts/_nve_eps_certify.py`), outward rounding and the branch

**What is wrong now (inventory, by line, at fe65284).** The certifier works in `mpmath.iv` (40 digits) but leaves
interval arithmetic in these places:
1. `lb`, `ub` (lines 55–60) convert interval endpoints to floats with round-to-nearest, so an upper bound can drop
   by up to half an ulp (and a lower bound rise). They are used throughout (majorant tables 115–117, path bounds
   139–158, 196–258, the assembly 327, the constants 361–431).
2. (Z2) uses the float `math.sqrt(2)` (line 325).
3. μ and μ²_lo use `math.exp` on floats (361, 365); ‖M1(0)‖_F uses `math.sqrt` with a ×1.0000001 inflation (380).
4. ψ uses `math.cosh` on floats with a ×1.0000001 inflation (417).
5. The path sums ℓ_C, ε_C, ℓ_L are accumulated in floats with a ×1.0000001 inflation (418–420).
6. **The branch:** along the lasso the branch of √(ND) is tracked by `cmath.phase` on float roots (236–247), and a
   sign is chosen by comparing float midpoints (391). A wrong choice is not a rounding error: it would change the
   branch, not perturb it.

**The fix.**
- `lb`/`ub` become outward: `math.nextafter(float(x.a), -inf)` and `math.nextafter(float(x.b), +inf)`.
- Items 2–5 are done in `mpmath.iv` (`iv.sqrt(2)`, `iv.exp`, `iv.cosh`, `iv.sqrt`, interval accumulation); the
  ×1.0000001 inflations are removed, since they are no longer needed.
- Item 6: the float branch tracking stays as the *proposal*, and a new interval **continuity certificate** checks
  it: for each pair of consecutive lasso boxes, the interval enclosures of √(ND) (as chosen) must overlap, and
  neither may contain 0. Two enclosures of a continuous nonvanishing function on overlapping boxes that overlap and
  exclude 0 are the same branch. The float sign choice at line 391 is replaced by the interval test it stands for
  (the two candidate enclosures must be disjoint, and the chosen one must contain the reference). Any failure
  raises; nothing is silently re-chosen.

**Controls.**
- `EPS_REFUSE=1` must still print NO r (unchanged).
- New, must-fail: a planted branch flip on one interior lasso box (`EPS_PLANT=branch`) must be refused by the
  continuity certificate.
- New, must-fail: a planted inward rounding (`EPS_PLANT=inward`, `ub` returning the endpoint minus 1e−6 relative)
  must be reported by an internal consistency check that recomputes one bound both ways.

**Runs.** The four spins (3/10, 3/5, 4/5, 9/10) with their registered R0, one core each, about 80–200 s each on the
Mac, under the pause-only guard. Outputs `data/nve/eps/eps_<spin>_r2.out/.json`.

**Predictions.**
- Each ε_a, rounded down to three significant figures, is unchanged (2.79e−3, 1.92e−3, 8.39e−4, 1.06e−4): 85%.
- The continuity certificate passes on every lasso at every spin: 90%.
- Both new controls fire, and `EPS_REFUSE` still refuses: 95%.
- Run time at most 3× the current one: 80%.
- If an ε_a changes, the paper uses the new value and records the change; if a spin fails outright, Statement A at
  that spin is withdrawn to "numerical" until resolved.

## Fix 2: the end-sliver certificates, the vertex hand-off

**What is wrong now.** `sliver_closure_iv_fixed.py` (and `sliver_spin.py`, `sliver_s4.py`) enclose the true
monodromy as Φ̃_end·(I + E) with ‖E‖ ≤ e^{ρ_total} − 1, where ρ_total sums the local defect bounds of the piecewise
Hermite approximant Φ̃ (lines 517, 536–539 of the fixed script). That bound assumes Φ̃ is continuous. It is not
exactly: on each edge the Hermite pieces interpolate the dense output `sol.sol(s)`, so the last piece ends at
`sol.sol(1.0)`, while the next edge's solve starts from `sol.y[:, -1]`, and `Φ_end` is taken from `sol.y[:, -1]` of the
last edge. The start of each edge's first piece is `sol.sol(0.0)`, not the exact initial value. These jumps are not
enclosed.

**The fix.** At every junction v (each polygon vertex, the start of the first edge, and the end of the last edge)
compute in `mpmath.iv` the jump J_v between the left and right values of Φ̃, and add the relative jump
‖Φ̃_left(v)⁻¹ J_v‖_∞ (with ‖Φ̃⁻¹‖ already bounded by `max_phi_inv_inf`) to ρ_total, so the propagated bound covers
the piecewise approximant with jumps (each jump is a multiplicative factor I + Φ̃⁻¹J, bounded by e^{‖·‖}). Then recompute
δ_a at the four spins with the same O(L) machinery.

**Controls.** The existing Kerr control and the wrong-tail control are unchanged and must behave as before. New,
must-fail: a planted jump of 1e−6 (relative) at one vertex must shrink δ_a (or, if it exhausts the margin, refuse).

**Runs.** `sliver_closure_iv_fixed.py` (spin 3/5, E = 0.8 and 1.5), `sliver_spin.py` (4/5, 9/10), `sliver_s4.py`
(3/10); 3–15 min each, one core. Outputs `*_r2.txt`.

**Predictions.**
- The largest measured relative jump is below 1e−12 at every spin: 75%.
- Each δ_a, rounded down as tabulated (7.37e−15, 1.37e−11, 2.4e−10, 3.6e−10), is unchanged: 80%.
- If a δ_a shrinks, the paper uses the new value; at spin 3/10, where the tabulated δ0 is already below 1e−12, a
  shrink also widens the uncovered stretch, which the paper will then state.
- The planted-jump control fires: 95%.

## What is unchanged
The claims, until the runs say otherwise; the segment certificates (Arb throughout, not affected); the [3, 4]
argument (Arb, not affected).

## Amendment 1 (2026-11-29, after Neon's read: PASS WITH FIXES; before any code change)
Every finding below was checked against the code at fe65284 by me (four of them also by the Bridge).

### Fix 1 (Statement A), widened
1. **Inventory additions** (all confirmed at source): `assemble()` uses `mu2 ** 2` on a float (line 321);
   `box_bounds()` tests `r * PH >= 0.5` in floats (136); `main()` forms `cL = lL / rref` and `mu2 = mu ** 2 *
   1.0000001` in floats (429); the lasso piece endpoints are float expressions `P0 + (P1 − P0)·i/n` (lasso_boxes), so
   the last piece of an edge can miss the vertex P1 by an ulp and consecutive boxes need not touch; the base point
   `b` is a float, while R0 is not dyadic; the winding check `ok_w` (390) is float-only.
   **Fix:** all of `cst` stays `iv.mpf` end to end; `lb`/`ub` appear only at print and JSON, outward; any `lb(x)`
   whose result could be 0 is guarded. `r·PH` is compared in iv. Piece endpoints are exact: z0 = P0 at i = 0 and
   z1 = P1 at i = n − 1, and boxes are built from the iv endpoints, so consecutive boxes share their vertex exactly.
   The base point is the exact binary point the polygon uses, and the U and winding computations start there. The
   winding numbers are certified in iv: each piece's argument increment of (1 − z/r) is enclosed in iv (the box
   excludes the rotated cut, so the increment is the principal argument difference), and the enclosed sums must lie
   within 1e−2 of 1, 0, 1, 0.
2. **The branch certificate, corrected.** "Overlapping enclosures that exclude 0 are the same branch" is FALSE:
   two convex enclosures can each exclude 0, overlap (say at 1 − i), and still hold opposite branches (1 + i and
   −1 − i) at their shared vertex. **Replaced by:**
   - each box's rotated argument must exclude the cut on the WHOLE box (already enforced: the interval `csqrt`
     refuses a box whose rotated argument meets Re ≤ 0);
   - at each shared vertex z*, with s_k and s_{k+1} the two boxes' branch formulas evaluated AT z* in iv:
     0 ∉ s_k(z*) + s_{k+1}(z*). Same branch gives 2s ≠ 0; opposite branches give 0, refused;
   - **the initial branch is PINNED at b:** 0 ∉ s_0(b) + sqND(b), where sqND is the reference branch that defines
     U and ω. Otherwise a global sign flip would pass every pairwise test, since `ok_u` accepts either sign.
   - The float sign choice `sgn` (391) is replaced by this pinned branch; `ok_u` then tests the pinned sign only.
3. **Controls (Fix 1):** `EPS_REFUSE=1` must print NO r. Must-fail: `EPS_PLANT=branch` (one interior box's branch
   flipped) and `EPS_PLANT=branch0` (a global sign flip) must each be refused by the vertex and pinning tests.
   `EPS_PLANT=inward` must be caught; since `lb`/`ub` leave the internal arithmetic, the plant moves the iv
   assembly's result inward by 1e−6 relative and must be detected by recomputing that bound two ways. Each control
   must give its exact refusal message, and a crash does not count.

### Fix 2 (end sliver), corrected
4. **The inverse side.** With W = Φ̃⁻¹Φ (Φ the true solution, Φ̃ the piecewise approximant), at a junction with
   jump J = Φ̃_right − Φ̃_left the true Φ is continuous, so W_right = Φ̃_right⁻¹Φ̃_left·W_left = (I − Φ̃_right⁻¹J)·W_left.
   The factor's deviation is β = ‖Φ̃_right⁻¹ J‖_∞, and 1 + β ≤ e^β, so **β is added to ρ_total**. Using Φ̃_left⁻¹
   (as registered) gives (I + Φ̃_left⁻¹J)⁻¹, whose deviation β/(1 − β) exceeds e^β − 1: that was wrong.
   **Fix:** at EVERY junction compute in iv β_v = mat2_inf_upper(inv_iv(Φ̃_right) · (Φ̃_right − Φ̃_left)), from the
   same iv endpoint matrices used by the Hermite pieces. The junctions are:
   - the start (the initial matrix S against edge 0's first piece value);
   - each interior junction (an edge's last piece end against the next edge's first piece start);
   - the end. `Phi_end_pt = sol.y[:, -1]` is not a Hermite piece value, so `max_phi_inv_inf` does not bound its
     inverse. **Fix:** set Φ̃_end = the last piece's end value (its iv matrix), so the end is the last junction
     already counted.
5. **Controls (Fix 2):** Kerr and wrong-tail as before. A planted jump of 1e−6 (relative) at one vertex must raise
   ρ_total by at least 1e−6, asserted directly; it is visible at E = 0.8, whose `tol_end` is 1e−7. A LARGE planted
   jump (0.15) must trip the existing η < 0.1 refusal.

### Stop rules (both fixes), fixed before any run
- Any control fails: halt; no number is updated.
- Fix 1: if a spin's ε_a shrinks below the left endpoint of its first certified segment (1/320, 1/640, 1/1280, 1/80),
  a new gap appears near k = 0. Record it, or amend first; do not update silently.
- Fix 2: if δ_a falls below 1e−12 at 3/5, 4/5 or 9/10, the stretch (30/7 − 1e−12, 30/7 − δ_a] reopens there.
  Record it, or amend first.
- Retuning any parameter (H_L, KC_ARCS, tol_end, tol_loc, nsub, max_depth, iv.dps) needs an amendment. Note:
  `iv.dps = 14` in the spin-0.6 sliver is close to the predicted round-off scale of the jumps (~1e−12 relative). If the
  enclosed jumps are wide at dps 14, raising dps is an amendment, not a silent change.

## Record of implementation (2026-11-29; departures accepted by the Bridge before the runs finished)
Code 99961f4 (fixes) and f367b95 (print-only: a `float()` of an interval sum crashed the REFUSE and inward controls in
run 1, after the lasso, winding and branch checks had passed; run-1 logs kept in `data/nve/rigour/ctl_run1_99961f4/`).
Run 2 of the controls at f367b95: all six exact (codes 0, 6, 6, 7, 0, 0 with their own refusal messages).
- **Departure (a).** Box- and table-level bounds (majorant tables `T1U`, `S_U`, `PHU`; per-box `alpha`, `beta`, `dq`,
  the circle piece length) are still stored as doubles, through `ub()`, which is now OUTWARD (`nextafter` toward
  +inf); they remain valid upper bounds. Everything from `cst` through the assembly is `mpmath.iv`.
- **Departure (b).** The pinned sign is: kappa times the lasso's U increment CONTAINS +w and EXCLUDES -w (w from
  `omega_certificate`), the sign all four published runs had; `ok_u` tests exactly that.
- jump6 allowance: PASS iff rho_planted - rho_unplanted >= 1e-6 - 1e-12 (fixed in `sliver_jump_ctl.py` before its run).
