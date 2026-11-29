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
