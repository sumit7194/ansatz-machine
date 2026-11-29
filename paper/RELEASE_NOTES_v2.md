# Preprint version 2: what changed since version 1 (29 November 2026)

Version 1 (2026-11-28, doi:10.5281/zenodo.24623411) was **numerical** over the whole twist range, with
computer-assisted certificates near Kerr, at the end sliver near k = 30/7, and over (0, 3] at spins 0.3 and 0.6.
Version 2 upgrades most of the range to a **computer-assisted theorem** (Theorem 1), relative to the same
applicability chain, and names exactly what it does not cover.

## New
1. **Theorem 1** (§3): for every real k in K_a, the identity component of the Galois group is SL(2, C), at all four
   spins. K_a and its complement are stated in the theorem itself:
   - covered: (0, ε_a], the certified segments, [3, 4] except a finite set D_a ([2, 4] at 0.9), and the end sliver;
   - **not covered**: (2.79e−3, 1/320) at 0.3; (1.06e−4, 1/80) at 0.9; (4, 30/7 − δ_a] at every spin; D_a.
2. **Segment certificates at spins 0.8 and 0.9** (§4.3): [1/1280, 3] at 0.8 (36 segments, 36.2 h) and [1/80, 2] at
   0.9 (22 segments, 54.5 h). At 0.9 the downward chain stopped radius-limited at [1/160, 1/80], above the predicted
   window, which is reported as a missed prediction.
3. **[3, 4] by analyticity in k** (§4.4, new): the monodromies continue as one holomorphic family over a chain of
   k-intervals, certified by box covers at all four spins, with one certified segment as the anchor. So the test
   functions have only finitely many zeros on [3, 4]. The lemmas are proofs by hand, read by two hostile AI readers,
   not machine-checked.
4. **Lemma 1** (the density criterion) is now stated and proved in the paper (§2).
5. **Figure 1** shows all four spins, with the [3, 4] and (4, 30/7) bands marked.
6. **Audin 2003** (doi:10.5802/afst.1042) is cited for the double-cover step.

## Changed
- Title and abstract: "numerical results, with certificates" becomes "a computer-assisted proof for most of the twist
  range (finitely many possible exceptions), numerical on the rest". The sentence "Carter's constant does not survive
  the twist" now appears only with "for every k in K_a (computer-assisted)" and "at the numerical grade on the rest".
- The abstract now says that the chain includes our own unchecked proof (Proposition 2).
- The referee guide maps each hypothesis of Theorem 1 to where it is proved or cited (§5 of the guide).

## Unchanged
- The applicability chain (Proposition 2; e₋ = 1/e₊; the secondhand theorem number).
- Statement A and the ε_a values; the end-sliver certificates; the numerical counts.
- Scope: one energy, four spins, axis orbit only; not black holes; meromorphic integrals only.
- No external expert has reviewed this work.

## In progress, not in version 2
- (4, 30/7 − δ_a] at spin 0.6 by interval certificates (running). If it completes, it would go into a later version as
  one row at that spin.
