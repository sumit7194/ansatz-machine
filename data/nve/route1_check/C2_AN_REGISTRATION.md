# C2-AN registration: region A by analyticity in k. Item 1, the circle-picture loop chain on real k, at spin 3/5. Committed BEFORE any C2-AN code
**Office ansatz-machine, 2026-11-29.** The Bridge's ruling (C): GO, with priority over further region-B spend beyond the running production. The order:
1. commit the note as this registration's design section;
2. register item 1 with controls that can fail;
3. code from C2-L, a non-author read, then run 3/5;
4. item 3 (the lemma in MRS_SECTION.md) and its read.

The Bridge is running a hostile read of the argument itself, sent to Neon and to an independent Opus reader. Items 2–4 are not built on any point those reads flag as MAJOR until it is resolved; item 1 may proceed.

**Design section:** `C2_ANALYTICITY_DESIGN.md`, committed with this file, unchanged from the version sent to the Bridge. It contains the group lemma (with P_fin(tr M1) ≠ 0 in place of tr M1 ∉ [−2, 2]), the analyticity argument, the answers to Q1–Q3, and what it would not do.

## Item 1: what is certified
**Goal.** The circle-picture words (M0 = route (i)'s circle polygon, M1 = the per-k_c capsule lasso) define ONE real-analytic family F, tr M0, tr M1 on J = [2.895, 4.005] at spin 3/5, E = 4/5.
- The family must contain route (i)'s certified segment [2.9, 3.0], whose words are exactly link 0's below.
- This is the analyticity hypothesis of the design note §1, made rigorous. **Item 1 certifies NO monodromy value.**

**The words.**
- **M0:** the 96-gon of radius R0 = 1.35 starting at R0 (`circle_vertices()`, route (i)'s), the same for every link.
- **M1 for link i:** the floats lasso of k_c = 59/20 + i/10, for i = 0..10 (59/20, 61/20, …, 79/20), from the committed circle-picture rule `_nve_route1_floats.py` (R0 = 1.35). The entries are in `route1_floats_an_3_5.json`.
  - Two cross-checks are recorded, not gated:
    - the 59/20 lasso equals route (i)'s `route1_floats_prod_3_5.json` entry vertex for vertex;
    - the 79/20 lasso equals v7p's.
- **Link i's k-interval:** J_i = [k_c − 0.055, k_c + 0.055]. Consecutive links overlap on O_i = [k_c,i + 0.045, k_c,i + 0.055].

**The certificates.** Each is over real k-cells of width 0.01, refined into halves on failure down to 3 levels; a failure at the deepest level STOPS the chain at that link. "Nonsingular" means G1 = E²(f0² + c0²) − f0 ≠ 0, G2 = f0² + c0² ≠ 0, B(z²/a², k) ≠ 0 and z² + a² ≠ 0 on the closed box, for every k in the cell.
- **(a) The circle.** Every edge of the 96-gon is covered by boxes certified nonsingular.
  - c0 on the circle is the field continued ALONG the polygon from R0. That is C0's point walk at the cell centre (deriv=True, the carried branch), plus a Taylor model in k whose second-order remainder bounds |c0_kk| by the path length from R0 and sup|c0_kk″| over a tube about the walked path.
- **(b) The lasso.** Every edge of L_i is covered by boxes certified nonsingular.
  - c0 here is C2-L's CellField on the square 2 ± 1.15(1 ± i). It contains R0 and every lasso, and its freedom from c0's singular points (B ≠ 0, z² + a² ≠ 0) for every k in the cell is certified first. On that convex, singularity-free square c0 is single-valued: the sheet continued from +∞ along ℝ.
- **(c) The normalisation.** Re P > 0 on s ∈ [0, 1/R0] for every k in the cell, i.e. B > 0 on [R0, +∞). Then c0 at R0 (the start integrals from +∞) is analytic in k on the cell.
- **(d) Gluing.** On each overlap O_i, the homotopy region between L_i and L_{i+1} is certified nonsingular for every k in O_i. That region is C2-L's convex patches of same-angle matched vertices about an interior point, plus the two tail triangles at the base. Then M1 continues from link i to link i+1, and F_i = F_{i+1} on O_i (identity theorem). The circle is common to every link.
- **(e) Diagnostics (recorded, not gated).** Krawczyk sweeps of r+, p+ and p− over each link's real k-cells, and the minimum clearance of each loop from them.

**Controls that can fail** (the Bridge's two, plus a positive check):
- **K1, a singular point moved onto a loop.** Link 5's lasso with one vertex replaced by the exact p+(k_c) of its floats entry, so a G2 zero sits on the loop. (a)/(b) MUST refuse on the cell containing k_c.
- **K1c.** A polygon from R0 out to ia (c0's log branch point, at 0.6i) and back. The walk's singular-point guard, or (a), MUST refuse.
- **K2, a non-homotopic lasso swap.** In link pair (4, 5), L_5 is replaced by its complex conjugate. That lasso encloses r+ and p− instead of r+ and p+, so the swept region must contain p+ or p−, and (d) MUST refuse on O_4.
- **P (positive).** The unplanted chain over all 11 links: (a)–(d) pass.
- **Reading of the controls.** A control that does not refuse, or refuses through a guard other than the named one, is recorded as "not as specified". The run is then not used until a ruling.

**Reading of the run.**
- **All 11 links pass (a)–(d), and the controls behave.** The circle-picture F, tr M0 and tr M1 are each ONE real-analytic function on J = [2.895, 4.005]. Combined with route (i)'s certificate on [2.9, 3.0] (same words), each is not identically zero on J. That is the hypothesis of the design note's finiteness argument, to be used by item 3 (the lemma) only after its read.
- **A gluing failure at O_i.** The chain splits there; each piece needs its own rigorous point value, a ruling.
- **A loop failure.** That link is redrawn: a ruling, no retry.

**Code, read and run.**
- `scripts/_nve_c2an.py`, new, from `_nve_c2l.py` (the k-ball Taylor-model cell field, Krawczyk, tube and region checks), restricted to real k.
- A non-author read before the run. Then one run at 3/5, at most 2 cores, nice 10, pause-only guard.
- **Cost bar:** 3 h wall. Over it, STOP and report.

**Predictions:**
- (a)–(c) pass for all 11 links: 75%. The lasso clearance near p+ is the risk (C2-M P2's 0.0136 was on a complex k-ellipse; real k only is easier).
- (d) passes for all 10 overlaps: 85%.
- K1, K1c and K2 refuse as specified: 90%.
- Within the cost bar: 80%.

## Addendum C2-AN-1 (2026-11-29; committed before the read and any registered run): item 1 adapted to the hostile reads' points 1, 2, 5 and 6
The Bridge forwarded two hostile reads (Neon and an independent Opus reader) of the design note. Item 1 may proceed, adapted to points 1, 2, 5 and 6. The note's revision (v2, all ten points) is separate.
- **Point 1, closed lifts.** A loop gives a monodromy element only if q returns to its starting branch along it.
  - **(f), the circle.** Every singular point of c0″ = pref √B/(z² + a²)³ (±ia and the four zeros of B(z²/a², k)) is certified inside |z| < R0 for every k in the cell: |w±| < (R0/a)² for B's roots w (interval quadratic formula over the k-ball; valid through k = 4, where the discriminant vanishes), and a < R0. Then c0″ is single-valued and holomorphic on |z| ≥ R0, including at ∞, where it is O(z⁻⁴) (an even number of B zeros inside, so √B returns). So ∮c0″ = ∮s c0″ = 0 (no z⁻¹ term at ∞): c0, c0′ and hence q return round the circle. The certificate also checks α(k) = 90 − 21k > 0 on the cell.
  - **The lasso.** Every vertex lies inside the square 2 ± 1.15(1 + i) with a margin of 0.05, and the square's freedom from c0's singular points is certified per cell. So c0 is single-valued there and the lift closes.
- **Point 2, based homotopy of the PAIR.** In the circle picture the base point and the normalisation point coincide, b = R0: c0 is normalised from +∞ along [R0, +∞), and both words start and end at R0. The circle is common to every link, and the lasso homotopy fixes R0 (vertex 0) and moves the stem with the rest (every quadrilateral, stem included). So the pair (M0, M1) is continued as a based pair, and tr[M1, M0] is preserved, not just conjugacy classes.
- **Point 5, direct non-vanishing.** This was already the design: (a), (b) and (d) certify G1, G2, B and z² + a² ≠ 0 on box covers of the loops and the homotopy regions, so no root is tracked as the certificate. The Krawczyk sweeps (e) are dropped; (e) is now only the float clearance of the lasso from r+ and p+, for loop placement.
- **Point 6, the continued branch.** This was already the design: the circle's c0 is continued along the polygon itself (PathField), and the lasso's comes from the single-valued square, which is the continuation along the lasso from R0. The compactness remark (one uniform complex neighbourhood) belongs to the note.
- **New control K3 (natural must-fail):** at k = 4.2, beyond 3/5's k_cross, the circle's closed-lift check (f) MUST refuse. Development: it holds at 2.9, 3.5, 3.995, 4.0, 4.005, 4.05 and 4.1, and refuses at 4.2 (|w| ≤ 8.87 against 5.06).
- **Development timings:** about 4 s per k-cell; the whole chain is projected at about 10 min on one core.

## Addendum C2-AN-2 (2026-11-29; after the non-author read, `C2_AN_READ.md`, and before the registered run)
- **(d), as built:** the straight-line homotopy L_i → L_{i+1}, vertex j to vertex j. It fixes R0 and moves the stem with the rest. Its image is covered by the 52 quadrilaterals per pair, each certified by boxes. This replaces the text's "C2-L same-angle patches plus tail triangles": also a based homotopy, and simpler.
- **The read's minors 1–4 are fixed:**
  - degenerate hulls are covered;
  - the closed-lift limit uses the polygon's inner radius R0 cos(π/96);
  - a control passes only through its named guard;
  - the diagnostic (e) never gates.
  The controls were re-run after the fixes: K1, K1c, K2 and K3 each refused through the named guard (`c2/c2an_control_*.json`).
- **K1c refuses by the walk's singular-point guard,** before any box check, as the registration allows. (a)'s box cover is exercised by K1 for the lasso and by the unplanted run itself.
- **Route (i)'s floats file path** is `air_prod_3_5/data/nve/eps/route1_floats_prod_3_5.json`.

## Addendum C2-AN-3 (2026-11-29; committed before any registered 4/5 run): item 1 at spin 4/5, on the Air
**The Bridge's ruling:** GO for item 1 at spin 4/5 on the Air core freed by route (i)'s 4/5 production (PROD_4_5_RESULT.md). It is the same certificate as 3/5's, with an addendum registering the 4/5 constants first. Before launch, the Air's free memory is checked against the O-2 guard: if item 1 would push free memory under about 20%, wait or run on the Mac.

**What is the same as 3/5:** E = 4/5; the 11 links k_c = 59/20 + i/10; J = [2.895, 4.005]; J_i = [k_c − 0.055, k_c + 0.055]; overlaps O_i; 0.01-cells refined to MAXLEV 3; PIECE 0.01; the square S = 2 ± 1.15(1 + i) with the 0.05 vertex margin; checks (a)–(d) and (f) exactly as in addenda C2-AN-1 and C2-AN-2; the controls K1, K1c, K2 and K3 with the same named guards; the reading of the run and of the controls.

**The 4/5 constants:**
- **Spin 4/5, a = 4/5. Circle R0 = 1.3382,** route (i)'s 4/5 circle (`prod_4_5.sh`, R1_R0), with the same 96-gon rule (`circle_vertices()`).
- **The lassos:** `route1_floats_an_4_5.json`, 11 entries from the committed circle-picture rule, `NVE_SPIN=4/5 R1_R0=1.3382 R1_FLOATS=route1_floats_an_4_5.json _nve_route1_floats.py <links>`, run on the Mac under Python 3.14.5 and mpmath 1.3.0. All 11 have geometry ok and 53 vertices.
  - Cross-check, recorded and not gated: the 59/20 entry's lasso and singular points equal route (i)'s 4/5 production entry (`air_prod_4_5/data/nve/eps/route1_floats_prod_4_5.json`), made on the Air under Python 3.14.10. So link 0's words are exactly the words of route (i)'s certified [2.9, 3.0] at 4/5.
- **The top of J:** region A's top is the A/B switch at k = 4 at every spin (CLOSURE_STOPC_RESULT.md). J's top, 4.005, sits below 4/5's k_cross, which the algebra puts at 4.09.
- **K1c** plants ia = 0.8i (the polygon R0 → 0.8i → R0). **K3** stays at k = 4.2, beyond 4/5's k_cross.
- **Outputs:** `c2/c2an_chain_4_5.json` and `c2/c2an_control_{K1,K1c,K2,K3}_4_5.json`. The 3/5 records keep their names and are not touched.

**The code change** (`scripts/_nve_c2an.py`, committed with this addendum): a SPINS table holding R0 and the output tags per spin; FLOATS, R0 and the output names are read from it, and K1c's ia = a is computed from the spin string. For 3/5 every constant, path and output file name is as before. Otherwise only the docstring and the printed lines change (they now name the spin).

**Development (recorded, not gated):**
- **(f) at 4/5:** holds at 2.9, 3.5, 3.995, 4.0, 4.005, 4.05 and 4.08; refuses at 4.1 (|w| ≤ 3.17) and at 4.2 (|w| ≤ 8.87). So k_cross ∈ (4.08, 4.1), matching the algebra. The margin above J is about 0.08, against about 0.15 at 3/5.
- **The square at 4/5,** in floats over 2221 k in J: S stays at least 0.40 from every singular point of c0″ (±0.8i and B's zeros), against 0.51 by the same float measure at 3/5. Every lasso vertex is within 0.701 of the centre (sup norm), against the 1.10 limit. R0 is at 0.66.
- **Loop clearances** from r+ and p+, in floats: the lasso at 0.150 / 0.150 (59/20) to 0.138 / 0.138 (79/20); the circle at 0.30 or more. At 3/5 these were 0.150 to 0.084, and 0.46 or more.
- **Cost:** one link cell is about 6.2 s at 4/5 on the Mac, with a 28 MB peak resident set.

**One point that does NOT carry over from 3/5, and its replacement:**
- At 3/5 the post-hoc certified bound ρ(k) ≤ 0.6643 < 0.85 put S inside Ω_k on J (C2_AN_RESULT.md, addendum).
- At 4/5 the same certified bound on B's roots (max |w| ≤ 1.2257 on J; B does not depend on the spin) gives ρ(k) ≤ 0.8 · 1.2257^{1/2} ≤ 0.8857. That is **more** than 0.85, so S ⊄ Ω_k, and Γ_k really is the union Ω_k ∪ S of design note v3, point 1.
- **What the union needs** is that S ∩ Ω_k is connected and contains R0. That holds whenever ρ(k) < R0, which check (f) already forces:
  - each point z of S ∩ Ω_k joins S ∩ {Re z > ρ(k)} by a horizontal segment to the right, along which |z| increases, so the segment stays in Ω_k;
  - S ∩ {Re z > ρ(k)} is convex and lies in Ω_k;
  - it contains R0 = 1.3382.
- So the two continuations of c0 agree on the overlap, by the identity theorem from R0, and c0 is single-valued on Γ_k.
- This argument is general. It replaces the note's 3/5-only remark "S ∩ Ω_k is S itself on J" in the write-up.
- The certified ρ bound at 4/5 is recorded with the result as a post-hoc computation, as at 3/5.

**The run:**
- On the Air, in its own directory `~/GitHub/ansatz-air-c2an`, holding a copy of this commit's four modules (`_nve_c2an`, `_nve_route1_proto`, `_nve_route1_segment_v2`, `_nve_v7_c0`), the 4/5 floats file, and the committed `air/c2an_4_5.sh` (runner), `air/fp_c2an.sh` (the Air's `fp.sh` with only its `cd` line changed) and `air/c2an_job_air.sh`. It uses the Air's own `.venv313` by symlink. No file of the running 9/10 production is touched.
- `c2an_job_air.sh` is the Air's `job.sh` with its `cd` line changed and one more pause-only condition: it pauses the job's own tree when `memory_pressure` reports free memory under 20%, and resumes at 22% or more. The pressure-level and disk conditions are unchanged. If `memory_pressure` gives no reading, that one condition is skipped.
- One core, nice 15.
- Sequence: K1, K1c, K2, K3, then `run`, under `.venv313` (python-flint 0.9.0, Python 3.13.18; the 3/5 run was under 3.13.12 with the same python-flint).
- **Memory check before launch:** Air free memory is at least 25%. At 03:35 it was 34%; item 1's 28 MB is about 0.3% of the Air's 8 GB.
- **Cost bar:** 3 h wall. Over it, STOP and report.

**Predictions:**
- (a)–(c) and (f) pass for all 11 links: 85%.
- (d) passes for all 10 overlaps: 90%.
- K1, K1c, K2 and K3 each refuse through the named guard: 90%.
- Within the cost bar: 90%. Point estimate 20–40 min on one Air core.
- The guard never pauses: 90%.

**Non-author read of this addendum and its code change** (an independent Opus reader, before commit). No MAJOR. It confirmed:
- the 3/5 path is unchanged;
- R0 at 4/5 equals the lasso's first vertex and the polygon's;
- K1's `points[2]` is p+ in the 4/5 file;
- the S ∩ Ω_k argument is correct.

Five minors, all fixed above:
- the threshold is ρ < R0, not 3.15;
- the 3/5 comparison now uses the same float distance (0.51), not the radial gap;
- 0.70 becomes 0.701;
- the code-change sentence is exact;
- the docstring names both radii.

The reader also noted that at 4/5 K1c's segment R0 → 0.8i passes about 0.07 from B's upper zero, so the walk may refuse there first. That is the same named guard.

## Addendum C2-AN-4 (2026-11-29; committed before any registered 3/10 run): item 1 at spin 3/10, on the Air
**The Bridge's ruling:** GO for 3/10 on the freed Air core, with K3 registered per spin, then a non-author read of the small code change, then the run.

**What is the same as 4/5 (addendum C2-AN-3):** E = 4/5; the 11 links; J = [2.895, 4.005]; the cells, overlaps and MAXLEV; S = 2 ± 1.15(1 + i) and its whole-square certificate; checks (a)–(d) and (f); K1, K1c and K2 with their named guards; the reading of the run and of the controls; the Air directory, guard, runner pattern and memory check.

**The 3/10 constants:**
- **Spin 3/10, a = 3/10. Circle R0 = 1.1492,** route (i)'s 3/10 circle (`prod_3_10.sh`, R1_R0).
- **The lassos:** `route1_floats_an_3_10.json`, 11 entries from the committed rule, `NVE_SPIN=3/10 R1_R0=1.1492 R1_FLOATS=route1_floats_an_3_10.json _nve_route1_floats.py <links>`, on the Mac (Python 3.14.5, mpmath 1.3.0). All 11 have geometry ok and 53 vertices.
  - Cross-check, recorded and not gated: the 59/20 entry's lasso and points equal route (i)'s 3/10 production entry (`air_prod_3_10/…/route1_floats_prod_3_10.json`). Route (i) at 3/10 certified [1/320, 3] (PROD_3_10_RESULT.md), so [2.9, 3] anchors the chain with the same words.
- **ρ at 3/10:** ρ(k) ≤ 0.3 · 1.2257^{1/2} ≈ 0.332 < 0.85 on J. So S ⊂ Ω_k, as at 3/5, and the union argument of C2-AN-3 holds but is not needed.
- **K1c** plants ia = 0.3i. The read notes that its segment passes about 0.08 from B's inner zero, so the walk may refuse there first; that is the same named guard. **K3 is now per spin:** k3 = 4.27 at 3/10. 3/10's k_cross is 4.23, so 4.2 would not refuse. 4.27 is below 30/7 even with the cell's ±0.005. At 3/5 and 4/5, k3 stays 4.2.
- **Outputs:** `c2/c2an_chain_3_10.json` and `c2/c2an_control_{K1,K1c,K2,K3}_3_10.json`.

**The code change** (`scripts/_nve_c2an.py`, committed with this addendum):
- a 3/10 row in SPINS, and a k3 field in every row;
- K3 reads its k from k3. For 3/5 and 4/5 the value is "4.2", so K3's ball and its record (k = 4.2) are as before;
- the docstring names the new row.

**Development (recorded, not gated):**
- **(f) at 3/10:** holds at 2.9, 3.5, 4.0, 4.005, 4.1, 4.2 and 4.22; refuses at 4.24 (|w| ≤ 18.8), 4.25 and 4.27 (|w| ≤ 75.0). So k_cross ∈ (4.22, 4.24), matching the algebra's 4.23. The margin above J is about 0.22.
- **The square,** in floats over J: S is at least 0.68 from every singular point of c0″. Every lasso vertex is within 0.851 of the centre (sup norm; the farthest vertex is R0 itself), against the 1.10 limit.
- **Loop clearances** from r+ and p+, in floats: **this is 3/10's risk.** r+ and p+ close up as k rises: p+ is at 1.970 + 0.173i at 59/20 and 1.958 + 0.088i at 79/20. So the lasso's clearance at the link centre (floats entry) is 0.069 at 59/20, 0.055 at 69/20 and **0.035 at 79/20**. By the same measure 3/5's smallest is 0.084, so 3/10's is about 0.42 of it. The in-cell minimum will be lower still: at 3/5 the cells went from 0.084 down to 0.070, and at 4/5 from 0.138 down to 0.119. The circle is at 0.81 or more.
- **Development cells at the tight end:** a link cell of 59/20 at k = 2.9, a link cell of 79/20 at k = 4.0, and the gluing 77/20 → 79/20 at k = 3.9 all pass at level 0. They take 3.8 s, 4.0 s and 0.6 s, with a 27 MB peak.

**Predictions:**
- (a)–(c) and (f) pass for all 11 links: 75%. The lasso clearance at the top links is the risk.
- (d) passes for all 10 overlaps: 85%.
- K1, K1c, K2 and K3 each refuse through the named guard: 90%.
- Within the 3 h bar: 90%. Point estimate 10–20 min on one Air core.
- The guard never pauses: 90%.
- **If a top link fails:** the chain stops there, by the registration's reading. The piece below it still carries route (i)'s anchor. The rest is a ruling (redraw that lasso), with no retry.

**Non-author read** (an independent Opus reader, before commit): no MAJOR.
- It confirmed: K3 is unchanged at 3/5 and 4/5; 4.27 is legal (the ball [4.265, 4.275] is below 30/7; α > 0); K3 refuses (|w| ≈ 75 against 14.66); R0 matches exactly; points[2] is p+; the square margin holds; the 59/20 cross-check holds.
- Two minors, both fixed above: the clearance comparison now uses one measure (0.084 at 3/5), and ρ at 3/10 is stated.

## Addendum C2-AN-5 (2026-11-29; committed before any registered 9/10 run): item 1 at spin 9/10, extended down to 1.895, on the Air
**The Bridge's ruling:** option (a), and GO now on the free Air core. The chain runs over **J = [1.895, 4.005]**, so that it overlaps route (i)'s 9/10 target [ε_a, 2]. One analytic chain then covers BOTH 9/10 gaps, [2, 3] and [3, 4]. This addendum is committed first.
- **Stated in advance, as the Bridge asked:** checks (f) and (a)–(c) must hold down to k = 1.895 at 9/10, and K3 is at 4.2 (9/10's k_cross is 4.05).
- **The result is recorded as "CHAIN CERTIFIED, anchor pending"** until the 9/10 production certifies [1.9, 2]. It is running and at k = 1.6 as this is written.
- If the production fails to certify [1.9, 2], the chain still stands but needs another anchor (one rigorous point value in J). That goes back to the Bridge.
- If the chain breaks, each piece needs its own anchor (design note v3, point 3).

**What is the same as C2-AN-3/4:** E = 4/5; link half-width 0.055; 0.01-cells refined to MAXLEV 3; the overlaps; the square S and its whole-square certificate; checks (a)–(d) and (f); the controls and named guards; the reading of the run; the Air directory, guard, runner pattern and memory check.

**The 9/10 constants:**
- **Spin 9/10, a = 9/10. Circle R0 = 1.2639,** route (i)'s 9/10 circle (`prod_9_10.sh`, R1_R0).
- **21 links, k_c = 39/20 + i/10 for i = 0..20** (39/20, 41/20, …, 79/20), so J = [39/20 − 0.055, 79/20 + 0.055] = [1.895, 4.005].
- **The lassos:** `route1_floats_an_9_10.json`, 21 entries from the committed rule, `NVE_SPIN=9/10 R1_R0=1.2639 R1_FLOATS=route1_floats_an_9_10.json _nve_route1_floats.py <links>`, on the Mac (Python 3.14.5, mpmath 1.3.0). All 21 have geometry ok and 53 vertices.
  - Cross-check, recorded at result time and not gated: the 39/20 entry against the 9/10 production's own 39/20 entry, which does not exist yet (the production makes it when it reaches [1.9, 2]). Link 0's words should then be route (i)'s words on the anchor.
- **K1, K1c, K2:** the same links as before (69/20, 67/20 → 69/20), which are links 15 and 14 here. K1c plants ia = 0.9i. **K3 at 4.2.**
- **Outputs:** `c2/c2an_chain_9_10.json` and `c2/c2an_control_{K1,K1c,K2,K3}_9_10.json`.

**The code change** (`scripts/_nve_c2an.py`, committed with this addendum):
- a 9/10 row in SPINS, with its own `links` list, written in lowest terms ("9/4", "11/4", "13/4", "15/4") so that it equals the floats file's keys, in order;
- LINKS is read as `SP.get("links", <the 11-link list>)`, so 3/5, 4/5 and 3/10 are unchanged. Checked by import: 11 links 59/20 … 79/20 for each of them, and 21 links 39/20 … 79/20 for 9/10.

**Development (recorded, not gated):**
- **(f) at 9/10:** holds at 1.9, 2.0, 2.5, 2.9, 3.5, 4.0, 4.005, 4.03 and 4.04; refuses at 4.06 (|w| ≤ 2.28), 4.1 and 4.2 (|w| ≤ 8.87). So k_cross ∈ (4.04, 4.06), matching the algebra's 4.05. The margin above J is about 0.035, the smallest of the four spins.
- **ρ at 9/10:** about 0.99 in floats, beyond S's nearest point at 0.85. So S ⊄ Ω_k, as at 4/5, and Γ_k is the union. The union argument needs only ρ(k) < R0, which (f) certifies per cell.
- **The square,** in floats over J: S is at least 0.33 from every singular point of c0″. Every lasso vertex is within 0.909 of the centre (sup norm), against the 1.10 limit.
- **Loop clearances,** in floats at the link centres: the lasso is at 0.150 from r+ and p+ at every link; the circle is at 0.242 or more (0.242 at 79/20).
- **Development cells:**
  - a link cell of 39/20 at k = 1.9 and at 2.0, and the gluing 39/20 → 41/20 at 2.0, all pass at level 0 (6.1 s, 6.0 s, 2.4 s; 29 MB peak);
  - **the circle at the top needs refinement.** At level 0 (h = 0.005) the circle check passes at 3.5, 3.8 and 3.9, but fails at 3.95, 3.97, 3.99 and 4.0, on edges 85–92, near the polygon's end.
- **The diagnosis: this is not a singular point.** At the failing point (1.003 − 0.769i, k = 4.0), G1 ≈ 0.2 + 0.45i and G2 ≈ −0.07 + 0.21i at a point k, far from 0. At h = 0.005, the k-Taylor remainder widens c0 there to about ±0.34 ± 0.44i. The remainder is Q·|dk|²/2, with Q growing with the squared path length from R0 times sup |c0_kk″|. At 9/10, B's zeros (|z| ≈ 0.87–0.90 for k in [3.95, 4.0], in floats; at 4.005 they are at 0.83 and 0.99) sit only 0.27–0.40 inside the circle, so sup |c0_kk″| is large, and the path is longest at the circle's last edges.
- **The registered refinement should handle it.** With h = 0.0025 the circle passes at k = 4.0. Centred at 4.004375 it fails at h = 0.0025 and passes at h = 0.00125 and 0.000625. Only the last is a registered cell: level 3, 4.004375 ± 0.000625. The registered level-1 and level-2 cells are 4.0025 ± 0.0025 and 4.00375 ± 0.00125, which are different balls. So this is evidence for the refinement, not a test of the registered cells. The cells at k ≥ 3.905 all belong to link 79/20, so the refinement is expected in link 79/20 only, with no new mechanism.

**Predictions:**
- (a)–(c) and (f) pass for all 21 links, with refinement allowed: 75%. The top cells (k ≳ 3.95) are the risk, and a cell that still fails at level 3 stops the chain.
- Every refinement is in link 79/20 (k ≥ 3.895), and none below: 80%.
- (d) passes for all 20 overlaps: 85%.
- K1, K1c, K2 and K3 refuse through the named guard: 90%.
- Within the 3 h bar: 90%. Point estimate 25–45 min on one Air core: 231 link cells, 20 gluing cells and the refinements.
- The guard never pauses: 90%.
- **If the chain stops at a top link:** the piece below it, [1.895, about 3.9], still carries the anchor. The top becomes a ruling (smaller cells or a different circle radius), with no retry.

**Non-author read** (an independent Opus reader, before commit): no MAJOR.
- It confirmed: the older spins are unchanged; the 21 link keys equal the floats keys in order; nothing assumes 11 links; R0 matches; certify_cells refines to MAXLEV 3 and stops only there; the diagnosis is consistent with `compose` (halving h cuts the Q·d2 term fourfold, and z-subdivision cannot); K3 at 4.2 is legal and beyond k_cross ≈ 4.048.
- One link-key mismatch ("65/20" against the file's "13/4") was found by the author during the read and fixed before commit.
- Minors fixed above: the development cells are not the registered refinement cells; B's zero distances corrected; the refinement is expected in link 79/20 only; the script's docstring and the K1/K2 comments updated.
