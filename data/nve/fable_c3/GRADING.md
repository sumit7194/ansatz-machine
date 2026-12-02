# Grading of Fable's answer on the k³ term near Kerr (plan fixed before the runs, 2026-12-03)

**What is graded.** Fable's answer to the brief `fable_briefs/2026-12-02_ansatz.md` (sha256 1f3228cf…0afa, approved by
the Bridge), received 2026-12-02 in three files under `fable_briefs/answers/`:
part1.md (sha256 80586d5a…f181), part2.md (ea30fbb4…cfa2), part3_code.py (cf9e8662…5818). The grading is the one the
brief registered (its §4). Fable's numbers are untrusted until they pass.

**Visibility.** The engine's stored c3 at |k| = 1/100 (`data/nve/c2_engine_check.out`, 8 points, all five spins) was
withheld from Fable and is known to this session. The second-radius and remainder runs below are new.

## Test 0 (added, not in the brief): Fable's code as run
Its code is run from a fresh copy (hash checked) in an empty directory, `python -I`, one core, through the gate. It
must reproduce the numbers in part 1 §1.5 and part 2 §2.5 and §4. This tests only that the printed numbers came from
that code. Output: `fable_code_run.out`.

## Test 1: c3 against the engine (brief §4.1)
- **Fable's formula** (part 1 §1.3) is evaluated at 60 digits by `scripts/fable_c3_formula.py`, using X, Y and Xi
  computed by a route independent of Fable's code. q comes from its definition, as an exact truncated series in k. The
  variational equations of v'' + qv = 0 are integrated round the circle and a capsule lasso by Gauss–Legendre
  collocation. The Kerr basis is the eigenbasis of the lasso monodromy at k = 0.
- Two discretisations are run, (n, circle pieces) = (16, 64) and (22, 96). Their difference is the error estimate.
- **Engine:** the 50-digit pipeline of `_nve_c2_engine_check.py`, through `scripts/fable_c3_engine.py`. Its Cauchy
  means of F/k³ are taken on |k| = 1/100 (stored, 8 points) and on |k| = 1/50 (new, 16 points).
- **Spins and R0:** 3/10 (R0 1.14923), 3/5 (1.35), 4/5 (1.33817), 9/10 (1.26391) and the control spin 227/250 (1.3).
- **PASS:** the formula agrees with the engine to at least 8 significant digits at every spin, on both radii. Any
  shortfall is a FAIL.
- **What this tests:** the k³ algebra of §1.2–§1.3, applied to the Taylor coefficients of the monodromies. It does not
  test Fable's scalar forms of y12 and y21 (§1.3), its closed form for c(2) or its q2 formula (§1.4). Those are
  checked separately (diagnostics, below), since a certified implementation would rely on them.
- **Diagnostics, reported but not graded:**
  - c3 computed directly by truncated-series matrix algebra from the same monodromy coefficients (no formula);
  - invariance of the formula under a relative rescaling and under a swap of the basis;
  - c2 against the engine;
  - Fable's c(2) closed form and q2 formula against the series route at sample points (in the bound script's frame
    check).

## Test 2: controls that must fail (brief §4.2)
- The same comparison is made with the lasso first-order term dropped, and again with the circle's Y term dropped.
- At spin 9/10 each must disagree with the engine by orders of magnitude more than the pass tolerance (relative
  1e-8). If either agrees, the grade is NO READING.

## Test 3: the bound against the truth (brief §4.3; the Bridge: true sup integrals, not the leading-order recipe)
- `scripts/fable_c3_bound.py` evaluates part 2 §3.1–§3.2 in floating point. It uses Fable's frame and u0 (9/10: R0
  1.2639, u0 −0.4; 3/10: R0 1.1492, u0 0.7), a capsule of radius 0.15 and J = 2 root matching.
- Every ε, σ and σ_A is the actual integral or norm. The sup over |k| = t is the maximum over 256 points of the
  circle (the 16 engine points are among them).
- The tamed lasso is transported on the shifted loop αL + β, with the frame continued from b, and its winding about
  (r+, r−, p+, p−) is checked at every k.
- Root motion (ρ1, ρ2, π1, π2) comes from Newton roots and Cauchy means, not from Fable's formulas. S1 comes from a
  Cauchy mean; Fable's closed form is printed beside it.
- **Truth:** |F − c2k² − c3k³|, with F from the engine at 16 points on |k| = t (50 digits) and c2, c3 from test 1's
  60-digit evaluation.
- **Radii:**
  - 9/10: 1/200, 1/80, 1/50 and 0.0236, Fable's claimed radius.
  - 3/10: 1/320, 1/100, 1/50, 1/20, 1/10, 1/5 and 0.28. Fable printed 0.28 and itself disowned it ("read as well
    above 0.01"); it is tested anyway.
- **FAIL:** the bound is below the true remainder at any point. The slack (bound ÷ truth) is reported either way, and
  so is the (Z1) margin |c2|t² / (|c3|t³ + bound).
- **Limits of this test:** it is floating point (double), and the sup is sampled, not enclosed. The sampled sup and
  the quadrature of |·| (whose kinks at zeros limit it to about six digits) are well inside any slack seen here, but
  they are not rigorous. Passing this test is not a certificate.

## Not done here
No certificate code. A certified implementation needs its own approved plan first (brief §4.4). The chain decision
after P-b waits for the Bridge.
