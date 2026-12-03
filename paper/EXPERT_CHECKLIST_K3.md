# Field checklist: the order-k³ certificate near Kerr, at spins 9/10 and 3/10 (2026-12-03; internal, our own list)

**The claim checked.** For every complex k with 0 < |k| ≤ 1/80 at spin 9/10, and 0 < |k| ≤ 1/320 at spin 3/10
(M = 1, μ = 1, E = 4/5): F = tr[M0, M1] − 2 ≠ 0, tr M0 ≠ 0, tr M1 ≠ 0 and tr M1 ∉ [−2, 2]. So Zariski density holds
there. With the segment certificates, K_a then contains (0, 3] at 3/10 and (0, 2] at 9/10, with no small-k gap at any
of the four spins. Everything stays **relative to the applicability chain** (item A5).

**Status words.** **Done**: proved in the text, or certified in interval arithmetic, in the record. **Checked**: also
confirmed by something else (stated). **Open**: not settled. AI readers share failure modes with the authoring AI, so
a read is never the only reason for "done". Paths are in this repository; run records are in `data/nve/fable_c3/run5/`
(the reading; `CERT_RESULT.md` has the history of the five runs), code at 25bb86c.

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
| B5 | Does the affine change of variable keep the lasso's homotopy class? (Winding numbers alone do not.) | **done**: the straight-line homotopy stays off r±, p± for every point of the lasso, at every reported radius (9/10 at 1/80: 2.93e-3 against a distance of 0.149). The winding of L itself is certified to be (1, 0, 1, 0). Control: a shift that is too large is refused by that check |
| B6 | Is the branch of √(ND) tracked rigorously, and does it close? | **done**: by containment at every step, and it returns to itself and not to its negative round both loops. Controls: one flipped branch, and the existing certifier's two branch plants, each refused by its own test |
| B7 | Does the 96-gon in the walk give the same M0 as the circle in the bound? | **done**: the code asserts that the strip between them (about 7e-4 wide) lies in the certified outer boxes |

## C. The expansion and the remainder bound
| # | the question | status |
|---|---|---|
| C1 | F = tr N² − tr(M1 N M1⁻¹ N), and the k² and k³ coefficients | **done**: exact symbolic algebra for general unimodular jets, no Kerr input (`paper/checks/c3_algebra_check.py`, 5/5; a dropped term and a flipped sign both disagree). Also: agreement with the 50-digit engine to about 21 digits at five spins |
| C2 | Is the order-4 remainder bound proved? | **done by hand**, in Appendix I. A cold read of the derivation found no failing step and five unstated hypotheses (all now certified); a read of Appendix I against the code found no wrong step and missing hypotheses in the text (now stated). **Open:** no human check; not machine-checked |
| C3 | det S = 1/α (S is not unimodular): is the adjugate used wrongly anywhere? | **done**: S⁻¹ is formed directly; the adjugate is used only on unimodular matrices |
| C4 | Is the bound monotone, so that one radius covers the whole disc? | **done**: each term is t to a power ≥ 4 times a nondecreasing function; the k-tails are Cauchy majorants on fixed circles (1/5 and 1/10) |
| C5 | Does the bound really lie above the remainder, and could the test fail? | **checked**: above the engine's remainder at all 16 points of every radius tested (9/10: factor 2,479–3,004; 3/10: 316–62,812). Divided by 1e4 it falls below at 9/10, so the test can fail. At 3/10 that power test is not met at radius 1/20, and radii ≥ 1/10 could not be evaluated |
| C6 | Is the margin comfortable? | 9/10: 3.52 at the claimed radius. 3/10: 1950. **The larger radii (margins 1.027 and 1.19) are not claimed** |

## D. Computer-assisted proof: known failure modes
| # | the question | status |
|---|---|---|
| D1 | Does it refuse when the statement is false? | **checked**: at spin 227/250, F has a true zero at \|k\| = 1.6253e-4 (50-digit engine); 1/80 is refused and the certificate stops at 1.4416e-4 |
| D2 | Does it refuse when the k² and k³ coefficients vanish? | **checked**: twist k → k², both spins: no radius, and both enclosures contain 0 |
| D3 | Which check catches each planted error? | **checked**: sign flip, shifted loop, branch flip and two more branch plants, each refused by its own named check at 9/10. The first two alter only the check and not the bound. Switch-off tests at spin 3/5: the sign flip and the shifted loop then pass; the branch flip is still refused by the overlap checks. 15 call sites of the code have a test that fails when that call is undone |
| D4 | One implementation confirming itself | **checked in part**: X, Ξ and m each come by two routes that overlap, and the c2 and c3 balls contain values computed at 60 digits (stored to 40) by a separate route. **But** the second interval routes share the box code, and there is **no second interval implementation**. The engine comparison (C5) is floating point |
| D5 | Wrapping, and k-tails | **done**: exact k-jets to order 8, with centred z-series. Jets agree with the closed formulas (orders 1–3; these share the c_m series) and with the independent engine's Cauchy means (orders 1–8); a wrong binomial is caught |
| D6 | Series truncation in python-flint | **done**: exact rational references, complex centres, at the three lengths the code uses (32, 73, 422), plus the code's own recentring, composition, Laurent data, frame prediction and length-1 path (`paper/checks/flint_series_check.py`, 40/40; a 1e-25 shift falls outside every ball). One control has no power at one of three centres; the output says so |
| D7 | Interval-to-ball conversion (mpmath.iv → Arb) | **done** (found by this checklist): `iv_to_acb` was not outward (its ball missed the interval by 2e-16). It is used only in the overlap checks and the ω gate. Fixed in A2 with an exact containment test that fails on the old line. A3 then replaced mpmath.iv's exp, log and atan2 by Arb enclosures in this script's process; cos and sin are widened by a margin (not a proof), and reach only checks, never the bound |
| D8 | Reused pieces (`box_bounds`, the first-order and ω certificates, the step helpers) | **done**: a fresh read of them in this use found no wrong step (no effect above about 1e-16) and seven gaps, closed in A3. They are not edited: they carry published results |
| D9 | Defects found | **done**: two (a tail in the wrong scaling, from the code read; the conversion of D7), then lines not rigorous as written and checks weaker than stated (A3, A4), from three more reads. Each fixed; tests fail on the old line or when the call is undone, where one can be written. Five full runs, all kept; no verdict changed |
| D10 | Any control that misbehaved? | **stated**: one tightness control (K6) raised its alarm in every run, for one item. A certified constant is 0.02% below a float taken on a different, homotopic polygon; on the same polygon it bounds it. K6 tests the transcription of constants, not the derivation. Three of my own new tests were at first weaker than they said (a vacuous verdict line, double hardening, a control without power); each was found before the run it served (`CERT_RESULT.md`) |
| D11 | Independent evidence that overlaps | **checked**: the segment certificate on [1/10240, 1/5120] at 9/10 (a different method) agrees, with its held-out check passed. It lies inside the claimed range; agreement only. One of its hold checks (H5) could not be evaluated from its records |
| D12 | Formalised, or rerun by someone else? | **open**: neither. Run time is about 10 minutes per spin on one core, so a rerun is cheap |

## E. Literature
| # | the question | status |
|---|---|---|
| E1 | Prior art for certified monodromy and for rigorous Morales–Ramis arguments by interval arithmetic | **done, not exhaustive** (2026-12-03): web and arXiv searches (the 159 hits of one arXiv query filtered on abstracts), and the citing papers of six (OpenAlex). Read at source, passages or abstract: Salnikov 2013, 2014; Ishige–Takayasu 2026; van der Hoeven 2007; Mezzarobba 2016; Chyzak–Goyer–Mezzarobba 2022; the Comment on the Zipoy–Voorhees paper (arXiv version in full: it leaves the algebraic proof unaffected); Georgiev 2019. All now cited. **Nothing found** that combines interval-enclosed monodromy with Morales–Ramis for a specific system, or that applies it to a twisted Kerr axis; that is not a proof of absence. **Not read:** Aparicio-Monforte–Dreyfus–Weil 2015, Morales-Ruiz 2014 (Picard–Vessiot theory and integrability), Kokkinos 2026 (Weyl class, rank 2; abstract only), Morales-Ruiz–Simó–Simon on Hill's problem (search summary only); not cited |
| E2 | Prior art for this family or this orbit | unchanged from version 2 (its E3): no systematic search |
| E3 | Every reference read at its source | version 2's list carries over. The eight new ones: read at source (passages or abstracts; the Comment in full), DOIs at Crossref or the arXiv API, 2026-12-03 |

## What stands between this and "ready"
1. D7: done (A2, A3). 2. C2: done (Appendix I, read against the code). 3. D8: done. 4. E1: done for this pass; four items
unread and uncited.

Left to the release itself: the software record and its DOI (then the paper's §7, the Zenodo notes and the software's
metadata files), and Sumit's word. The other open items (A5, D12, no human check, E2) are limits to state. **What to
judge hardest:** the order-4 bound's proof, because the controls cannot see an error of a factor of 300 in it (C5, Appendix I).
