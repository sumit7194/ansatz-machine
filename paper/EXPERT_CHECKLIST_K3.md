# Field checklist: the order-k³ certificate near Kerr, at spins 9/10 and 3/10 (2026-12-03; internal, our own list)

**The claim checked.** For every complex k with 0 < |k| ≤ 1/80 at spin 9/10, and 0 < |k| ≤ 1/320 at spin 3/10
(M = 1, μ = 1, E = 4/5): F = tr[M0, M1] − 2 ≠ 0, tr M0 ≠ 0, tr M1 ≠ 0 and tr M1 ∉ [−2, 2]. So Zariski density holds
there. With the segment certificates, K_a then contains (0, 3] at 3/10 and (0, 2] at 9/10, with no small-k gap at any
of the four spins. Everything stays **relative to the applicability chain** (item A5).

**Status words.** **Done**: proved in the text, or certified in interval arithmetic, in the record. **Checked**: also
confirmed by something else (stated). **Open**: not settled. AI readers share failure modes with the authoring AI, so
a read is never the only reason for "done". Paths are in this repository; run records are in `data/nve/fable_c3/run3/`
(the reading; run2/ at 9866eb5 has the same numbers), code at cf355c1.

## A. What the claim means, and what it does not
| # | the question | status |
|---|---|---|
| A1 | Are these the same loops, base point and test as Statement A and the segments? | **done**: circle \|z\| = R0 and the same capsule lasso as Statement A. Density is tested per k, so the pieces need not share loops |
| A2 | Do the k-ranges meet, with no sliver at the seam? | **checked**: the first segment starts at exactly 1/80 (1/320). The target is a double that is ≥ the rational (exact comparison), and larger radii are certified with every check repeated (0.0224 and about 4.4e-2), so the ranges overlap |
| A3 | Is k = 0 handled? | **done**: F has Kerr's double zero there; the claim is for k ≠ 0 |
| A4 | Why complex k, when the theorem is for real k? | **done**: the bound is a disc bound; the theorem uses only its real points |
| A5 | What does it inherit? | **open, unchanged**: Proposition 2 (our own majorant proof, no outside check), the holomorphy lemma for the metric, Assumption (A), and the Morales–Ramis covering step |
| A6 | What it does not reach | **done** (say it): other spins and energies; [2, 4] at 9/10 and [3, 4] keep "except finitely many k"; the top of the range. Both spins are separate cases: c2 passes through zero near a\* ≈ 0.908, so nothing is uniform in spin |

## B. Monodromy and the linear equation
| # | the question | status |
|---|---|---|
| B1 | Local exponents at r±, p± | **done**: q ~ (3/16)/(z − s)², exponents 1/4 and 3/4. Infinity: q = O(z⁻⁴), so no irregular point and no Stokes data |
| B2 | Is the equation Fuchsian, so that Heun, accessory-parameter or isomonodromy (Painlevé) results apply? | **done** (they do not): q is not rational for k ≠ 0, since c0 has logarithmic and square-root branch points inside the circle. k is not an isomonodromic parameter: the traces move with k. c2 and c3 are ordinary variational coefficients of a monodromy pair |
| B3 | Is M0 a genuine monodromy (does c0 return round the circle)? | **done**: on every box, \|kφ\| < 1/2 along the radial ray for \|k\| ≤ 1/5, and c0″ = O(z⁻⁴), so c0 is single-valued there (`box_bounds`, which refuses otherwise) |
| B4 | Do singular points cross the loops as k moves? | **done**: G1, G2, P ≠ 0 on boxes covering both loops for \|k\| ≤ 1/5 |
| B5 | Does the affine change of variable keep the lasso's homotopy class? (Winding numbers alone do not.) | **done**: the straight-line homotopy stays off r±, p± for every point of the lasso, at every reported radius (9/10 at 1/80: 2.93e-3 against a distance of 0.149). Control: a shift that is too large is refused |
| B6 | Is the branch of √(ND) tracked rigorously, and does it close? | **done**: by containment at every step, with closure round both loops. Control: one flipped branch is refused |
| B7 | Does the 96-gon in the walk give the same M0 as the circle in the bound? | **done**: the strip between them (about 7e-4 wide) is covered by the certified outer boxes |

## C. The expansion and the remainder bound
| # | the question | status |
|---|---|---|
| C1 | F = tr N² − tr(M1 N M1⁻¹ N), and the k² and k³ coefficients | **checked today**: exact symbolic algebra for general unimodular jets, no Kerr input (`paper/checks/c3_algebra_check.py`, 5/5; a dropped term and a flipped sign both disagree). Before that: agreement with the 50-digit engine to about 21 digits at five spins |
| C2 | Is the order-4 remainder bound proved? | **done by hand**; an independent cold read found no failing step and five unstated hypotheses, all now certified. Written out as Appendix I of the draft. **Open:** Appendix I has not been read against the code; no human check |
| C3 | det S = 1/α (S is not unimodular): is the adjugate used wrongly anywhere? | **done**: S⁻¹ is formed directly; the adjugate is used only on unimodular matrices |
| C4 | Is the bound monotone, so that one radius covers the whole disc? | **done**: each term is t to a power ≥ 4 times a nondecreasing function; the k-tails are Cauchy majorants on fixed circles (1/5 and 1/10) |
| C5 | Does the bound really lie above the remainder, and could the test fail? | **checked**: above the engine's remainder at all 16 points of every radius tested (9/10: factor 2,479–3,004; 3/10: 316–62,812). Divided by 1e4 it falls below at 9/10, so the test can fail. At 3/10 that power test is not met at radius 1/20, and radii ≥ 1/10 could not be evaluated |
| C6 | Is the margin comfortable? | 9/10: 3.52 at the claimed radius. 3/10: 1950. **The larger radii (margins 1.027 and 1.19) are not claimed** |

## D. Computer-assisted proof: known failure modes
| # | the question | status |
|---|---|---|
| D1 | Does it refuse when the statement is false? | **checked**: at spin 227/250, F has a true zero at \|k\| = 1.6253e-4 (50-digit engine); 1/80 is refused and the certificate stops at 1.4416e-4 |
| D2 | Does it refuse when the k² and k³ coefficients vanish? | **checked**: twist k → k², both spins: no radius, and both enclosures contain 0 |
| D3 | Which check catches each planted error? | **checked**: sign flip, shifted loop, branch flip, each refused by its own check at 9/10. Switch-off tests, at spin 3/5 only: with its check off, the sign flip and the shifted loop pass, so that check does the work. The branch flip is still refused, by the overlap checks (a second line). A larger shift is refused earlier, by the box test. **So "switching off a check lets its error through" holds for two of the four; the summary of 2026-12-03 overstated it** |
| D4 | One implementation confirming itself | **checked in part**: X, Ξ and m each come by two routes that overlap. **But** the second routes share the box code, and there is **no second interval implementation**. The adopted engine comparison (C5) is floating point |
| D5 | Wrapping, and k-tails | **done**: exact k-jets to order 8, with centred z-series. Jets agree with the closed formulas (orders 1–3; these share the c_m series) and with the independent engine's Cauchy means (orders 1–8); a wrong binomial is caught |
| D6 | Series truncation in python-flint (the code read did not check it) | **checked today**: products, inverse, sqrt, exp, integral and derivative at order 32 against 80-digit references; a 1e-25 shift is flagged (`paper/checks/flint_series_check.py`, 6/6) |
| D7 | Interval-to-ball conversion (mpmath.iv → Arb) | **done** (found by this checklist): `iv_to_acb` was not outward; its ball missed the interval by 2e-16. It is used only in the overlap checks and the ω gate, never in the bound. Fixed (cf355c1), with an exact containment test that fails on the old line, and the full sequence rerun into run3/: every control as required, and every record identical to run2 except timings |
| D8 | Reused pieces not read in the code read (`box_bounds`, the first-order and ω certificates, the step helpers) | **checked earlier**: `box_bounds`' formulas and the reproduction, by a non-author session (`EPS_OFFICE_CHECK.md`); c2 and ω (`C2_OFFICE_CHECK.md`). **Open:** no fresh read of them in this use, with R_k = 1/5 and \|k\| on a full disc |
| D9 | Defects found | **done**: two (a tail in the wrong scaling; the conversion of D7), each fixed, with a test that fails on the old line, and the whole sequence rerun each time with the same verdicts. All three runs kept |
| D10 | Any control that misbehaved? | **stated**: one tightness control (K6) raised its alarm in both runs. A certified constant is 0.02% below a float taken on a different, homotopic polygon; on the same polygon it bounds it. K6 tests tightness, not soundness |
| D11 | Independent evidence that overlaps | **checked**: the segment certificate on [1/10240, 1/5120] at 9/10 (a different method) agrees, with its held-out check passed. It lies inside the claimed range; agreement only. One of its hold checks (H5) could not be evaluated from its records |
| D12 | Formalised, or rerun by someone else? | **open**: neither. Run time is about 10 minutes per spin on one core, so a rerun is cheap |

## E. Literature
| # | the question | status |
|---|---|---|
| E1 | Prior art for certified monodromy and for rigorous Morales–Ramis arguments by interval arithmetic | **done, not exhaustive** (2026-12-03): web and arXiv searches (the 159 hits of one arXiv query filtered on abstracts), and the citing papers of six (OpenAlex). Read at source, passages or abstract: Salnikov 2013, 2014; Ishige–Takayasu 2026; van der Hoeven 2007; Mezzarobba 2016; Chyzak–Goyer–Mezzarobba 2022; the Comment on the Zipoy–Voorhees paper (arXiv version in full: it leaves the algebraic proof unaffected); Georgiev 2019. All now cited. **Nothing found** that combines interval-enclosed monodromy with Morales–Ramis for a specific system, or that applies it to a twisted Kerr axis; that is not a proof of absence. **Not read:** Aparicio-Monforte–Dreyfus–Weil 2015, Morales-Ruiz 2014 (Picard–Vessiot theory and integrability), Kokkinos 2026 (Weyl class, rank 2; abstract only), Morales-Ruiz–Simó–Simon on Hill's problem (search summary only); not cited |
| E2 | Prior art for this family or this orbit | unchanged from version 2 (its E3): no systematic search |
| E3 | Every reference read at its source | version 2's list carries over; **any new reference: open** until read |

## What stands between this and "ready"
1. D7: done (run3).
2. C2: Appendix I (written) to be read against the code.
3. D8: one fresh read of the reused pieces in this use.
4. E1: done for this pass; the four unread items above remain.

The rest of the open items (A5, D12, no human check, E2) are limits to state, not work that blocks a draft.
