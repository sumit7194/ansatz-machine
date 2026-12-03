# Field-expert checklist for preprint version 2 (fleet rule 7; internal, for the Bridge's read)

**Updated for the restructured v2 (after the reads of ba5b0be):** every proof is now in the paper (Appendices A–H).
New since the first v2 checklist: Appendix A (equation (2) re-derived independently, `checks/nve_derivation_check.py`,
36/36 PASS, rerun by the author session); Lemma B.2 (ω, γ and H_E in regular coordinates; **new, unread**);
Assumption (A) stated (Appendix D); Lemma L restricted to the axis-aligned square (Appendix F); the end sliver in
Appendix H; MR 2001 Thm 5 cited directly (read at source by a reader); the two rigour items of v1.1 closed (§5; code f367b95,
results 8e88159, controls all exact; non-author read of the registration by Neon, not of the code). AI reads are
stated as common-mode with the authoring AI, not as verification.

What an expert in integrability and differential Galois theory, computer-assisted proof, and exact solutions in GR
would check first, with our status. **Done** means checked here, with where; an outside check is named where one
exists. **Open** means not yet checked. Paths with `[branch]` are on `personal/2026-11-26-route1-check` at `d0cab6c`.

## A. What a Morales–Ramis referee would attack first

| # | the question | status |
|---|---|---|
| A1 | Is the variational equation the normal variational equation along a genuine particular solution of the geodesic Hamiltonian, in regular transverse coordinates? | **done** internally: `[branch]` `MRS_SECTION.md` §5b–§5c; two hostile AI referee rounds (T38, T51). **Open:** no human check |
| A2 | The Hamiltonian is only defined off the axis by continuation from axis data. Does Morales–Ramis apply (is the flow meromorphic near the complexified orbit)? | done by our own majorant proof (Proposition 2, `MRS_SECTION.md` §4b) and a numerical control. **Open:** an independent check of that proof. *This is the first thing a referee will go to; the abstract and Theorem 1 say so.* |
| A3 | Base field: MR work over meromorphic functions on Γ in its time parameter; we work in the axis coordinate. Are the two steps (double cover y² = P; gauge ξ₁ = f0^{1/2}P^{−1/4}v) harmless for the identity component? | done (Lemma C, `MRS_SECTION.md` §1; paper §2). **Open:** Morales-Ruiz–Ramis 2001 Thm 5 is cited by number secondhand; the double-cover case is verified at source (Audin 2003, p. 7, doi:10.5802/afst.1042, resolved at Crossref 2026-11-29) |
| A4 | Monodromy to Galois: is the monodromy of loops in Γ_k contained in the Galois group over K = M(Γ_k)? Are the loops in the right domain (the zeros of f0 removed for Proposition 2)? | done: monodromy ⊂ Galois is standard (van der Put–Singer); the rod-end points are ordinary points, removed only for Proposition 2, and π₁ surjects (`MRS_SECTION.md` §5f, "The rod ends"). **Corrected in version 4:** for the end sliver this row said "done" wrongly: the half-plane of Appendix H contains no piece of the physical lower axis; the domain is now a bounded one round all the singular points of c0 (`data/ext/domain/`); the exclusion on that piece is weaker than versions 2 and 3 implied. **Open:** an independent human check of it |
| A5 | Is the density test complete (reducible, imprimitive, finite primitive)? Is tr M1 ∉ [−2, 2] enough to exclude the finite primitive groups? | done by hand (paper Lemma 1; `MRS_SECTION.md` §5f Lemma G); T_fin ⊂ [−2, 2] and 0 ∈ T_fin. Graded sound in a separate read |
| A6 | Are the loops genuine closed loops for the multivalued twist c0? | done: float check (`[branch]` `CLOSURE_STOPC_RESULT.md`); certified on [3, 4] by check (f) (every branch point inside the circle, per cell) and by the square's freedom certificate for each lasso |
| A7 | MRS conclusion: "no first integral beyond H, p_t, p_φ, in involution, meromorphic near the complexified orbit." Is the reduction by t and the passage to T*M right? | done: `MRS_SECTION.md` §1 and §5f [final, 5]. **Open:** no human check |

## B. Known failure modes of CAPD and Arb enclosures

| # | the failure mode | status |
|---|---|---|
| B1 | Midpoint-radius products whose ball contains 0, giving NaN or infinite radius that silently passes | done in the segment certificates: every condition must be certified, and a non-finite value refuses. In the (B) code a NaN once crashed a writer, which failed closed by accident; it is now refused by design (`[branch]` / base2 fix, not part of v2) |
| B2 | Branch tracking of √B and c0: a ball that straddles a branch cut picks the wrong sheet | done: c0 is continued along the word from R0 by a path walk; the lasso lies in the square where c0 is single-valued (certified); control K1c (a word through ±ia) must refuse, and did |
| B3 | An interpolation bound M that is not rigorous (sampled, not proved) | done: M on the Bernstein ellipse by a Dyson bound; control "M shrunk by 10¹²" must be caught by a sampled-maximum check, and was |
| B4 | Holomorphy of the integrand over the complex k-ellipse assumed, not checked | done: holomorphy boxes per segment; on [3, 4], checks (a)–(d) over box covers |
| B5 | Taylor-model remainders in k that grow with path length and are under-estimated | done: the remainder bound is path length × a certified sup; at 9/10 it widened near the top of J and the registered refinement handled it (`C2_AN_9_10_RESULT.md`). **Open:** a human audit of the remainder code |
| B6 | Decimal-to-binary input errors (an interval input that is not the intended rational) | done: inputs exact in binary or as rationals; k-cells exact in binary |
| B7 | One implementation's bug reproduced in its own check | done: an independent 50-digit engine (mpmath) checks every node value; the two codes share only the c0″ formula and the loop vertices. **Open:** that shared formula is checked symbolically, not by a third implementation |
| B8 | The CAPD ODE enclosures (used for the (B) run, not for v2's theorem) | not used in v2's theorem |

## C. The analyticity-in-k step ([3, 4], paper §4.4)

| # | the question | status |
|---|---|---|
| C1 | Is "holomorphic on a connected neighbourhood, not identically zero ⇒ finitely many zeros on a compact interval" applied to the right functions (F, T0, T1, P_fin(T1)), all continued as ONE family? | done: Lemmas P and H (`MRS_SECTION.md` §5f); the based pairs are equal in π₁ on each overlap, so the matrices (not only conjugacy classes) agree |
| C2 | Is the neighbourhood connected, and does the gluing avoid triple overlaps? | done: ε below half the gap between J_i and J_{i+2} (0.09), so no triple overlaps; U convex |
| C3 | Is the normalisation at +∞ analytic in k? | done: check (c) and Lemma H step 1 (uniform convergence on [R1, ∞)) |
| C4 | Is the anchor value a value of the SAME function (same words, base point, normalisation)? | done: the production's anchor lasso equals the chain's link-0 lasso vertex for vertex at all four spins; the entries differ only in `sec`, a timing field no computation uses (erratum d0cab6c) |
| C5 | Does the interval I lie in the interior of J? | done: [3, 4] ⊂ int [2.895, 4.005]; [2, 4] ⊂ int [1.895, 4.005] |
| C6 | Are the lemmas checked by machine? | **open**: proofs by hand, read by two hostile AI readers (minor revisions, made). Not formalised |

## D. The "finitely many exceptions" wording

| # | the question | status |
|---|---|---|
| D1 | Does the text ever say or imply that D_a is empty? | done: Theorem 1 says "finite, not shown to be empty"; §4.1 says the counts suggest it but are not a proof; Limits repeats it |
| D2 | Is it clear the exceptions are only in [3, 4] ([2, 4] at 0.9)? | done: Theorem 1's set K_a and its "does not cover" sentence |
| D3 | Is it clear nothing is said about WHICH k are exceptional? | done: Limits |

## E. Other first questions

| # | the question | status |
|---|---|---|
| E1 | Known false positives of the numerical counts (zeros near the contour, cuts crossing the rectangle, step control) | done in the fixed protocols (step variation, contour-margin and branch-cut guards; spin 0.95 dropped for this reason). **Open:** the counts are not interval-certified, which is why the uncovered pieces are stated as numerical only |
| E2 | Is the family physical (vacuum, asymptotically flat, regular)? | axis regularity on both outer segments for 0 ≤ k ≤ 30/7. **Open:** off-axis regularity, horizons, CTCs (stated as unchecked) |
| E3 | Prior art | papers read at source are in the introduction. **Open:** no systematic search; no novelty claim is made |
| E4 | Dependence on energy, spin, orbit | stated: four spins, one energy; E = 1.5 only on the end sliver at 0.6 |
| E5 | Who checked what | stated in §5 and §8: AI sessions only; no human peer review |
| E6 | Predictions fixed before the data | done: seals committed before each run; misses reported (0.9's floor, wall times) |
