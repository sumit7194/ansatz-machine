# Preprint version 3 (DRAFT, December 2026; not published): what changed since version 2

Version 2: doi:10.5281/zenodo.24659299 (29 November 2026).

## New
1. **The two small-k stretches of Theorem 1 are closed.** Version 2 did not cover small k between Statement A's radius and the
   first segment at spins 0.3 and 0.9. Appendix I proves F ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2] for every complex 0 < |k| ≤ 1/80 at
   spin 0.9 and 0 < |k| ≤ 1/320 at spin 0.3. So K_a contains (0, 3] at spins 0.3, 0.6 and 0.8, and (0, 2] at spin 0.9.
   - It keeps the k³ coefficient, compares the lasso with Kerr at a moved point, and bounds the remainder at order 4.
   - Every constant is an interval enclosure. Margins: 3.52 at spin 0.9 and 1950 at spin 0.3.
2. **Prior art on the method** (§1): Salnikov 2013 and 2014; Ishige and Takayasu 2026; van der Hoeven 2007; Mezzarobba 2016;
   Chyzak, Goyer and Mezzarobba 2022. Also the Comment on the Zipoy–Voorhees paper, and Georgiev 2019. No priority is claimed
   for the method, and the search was not exhaustive.
3. **The AI paragraph** names model families only.

## Not changed
Everything else in Theorem 1, including its limits: the applicability chain (Proposition 2 is our own and not independently
checked; Assumption (A) is assumed); four spins and one energy; finitely many possible exceptions on [3, 4] ([2, 4] at 0.9);
(4, 30/7 − δ_a] numerical only in this paper. The statements made for these are the same as in version 2.

**One remark is new (not a new claim):** at spin 0.6, every real k in [4, 30/7] is covered by interval certificates in the software
releases v1.4.0 and v1.4.1 (10.5281/zenodo.24678955, 10.5281/zenodo.24705100). Theorem 1 does not use them and has not been extended to
them; the possible exceptions on [3, 4] remain.

## Limits of the new piece
- Its proof is by hand and not machine-checked, and it was read by AI sessions only.
- There is one interval implementation.
- An error of a factor of 300 in its remainder bound would not be visible to its controls (Appendix I): it rests on the proof and
  on the reads.

## Recorded, not hidden
- Two defects were found after the first run (a tail in the wrong scaling; a conversion used only in cross-checks that
  was not rounded outward), and reads then found lines not rigorous as written and checks weaker than stated. Each was
  fixed and the whole sequence rerun (five runs kept). No verdict changed.
- One tightness control raises its alarm in every run, for a known reason (a float computed on a different, homotopic polygon).
