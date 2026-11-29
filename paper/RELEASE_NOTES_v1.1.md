# Preprint version 1.1 (corrections only), 29 November 2026

Version 1.1 is a **new version of the same record** (concept DOI 10.5281/zenodo.24623410; version 1 is
10.5281/zenodo.24623411). It corrects errors in
version 1 (28 November 2026) and states each piece's methods accurately. **It makes no new claim**: the claims are
version 1's, corrected where they were wrong. Results obtained since version 1 will appear in version 2, after their
own reads.

## Corrections to version 1
The same list is §8 of `main.pdf`; the summary page carries a short form.

1. **The one-page summary said that every number in the certified parts was recomputed by a second, independent
   program, and that every rounding error was bounded. Both were false.** The second implementation (a 50-digit
   engine) covers the node values of the segment certificates only; the near-Kerr ε_a certificate and the end-sliver
   certificates have no second implementation, and those two certificates have open rigour items (below).
2. **"Numerical over (0, 30/7]" was false at spin 0.3** on (30/7 − 1e−12, 30/7 − 7.37e−15]: the counts stop at
   30/7 − 1e−12, and the end-sliver certificate at spin 0.3 reaches only δ0 = 7.37e−15 (7.3719242e−15 in
   `data/nve/t48b_s4/out_3_10.txt`). The same was false in §3.3 ("[3, 30/7 − δ0] remains numerical at every spin")
   and in the figure caption. The stretch is now named wherever coverage is stated.
3. **Statement A was graded "proved".** It is computer-assisted, relative to the stated chain, subject to open rigour
   item 1.
4. **"c2 changes sign at a\*" was loose.** c2 is complex; it passes through zero near a\* ≈ 0.908 because the factor
   I₊ does.
5. **k = 30/7 was listed as "direct classification, certified (interval arithmetic)".** The direct classification is
   50-digit floating point, and it was reached under a post-unblinding amendment (A1, `K307_PREREGISTRATION.md`)
   that version 1 did not disclose; its first run crashed (`k307_A1.out`), and the complete run is `k307_A1r2.out`.
   k = 30/7 is certified because it lies in the closed interval of the end-sliver certificate.
6. **§3.1 said the test functions are zero-free** outside Kerr's double zero, which the two degenerate cases it then
   lists contradict. Now "except the two cases noted below".
7. **§3.3 said that below 1/320 "the Arb node radii alone exceed |F/k²|".** False: the largest node radius was
   3.0e−2 against |F/k²| ≥ 4.2e−2. The node radii, propagated through the interpolant, defeat the condition, so the
   registered stop rule ended the chain.
8. **"At spin 0.3 all nine predictions hit"** miscounted: seven hit; two alternative outcomes (given 25% and 15%) did
   not occur.
9. **The arithmetic was not described per piece, and two open rigour items were not named.** Now §4.1:
   - counts: 50-digit floating point; segment certificates: Arb; Statement A: mpmath interval arithmetic with
     floating-point glue; end sliver: mpmath interval arithmetic seeded by a floating-point ODE solution;
   - **open rigour item 1:** Statement A's float glue rounds to nearest, not outward, and tracks a logarithm's branch
     in floats. We expect the rounding effect at about 1e−16 relative against a margin of about 1e−3 relative; the
     branch tracking is either right or wrong by a whole branch and is not bounded by that estimate;
   - **open rigour item 2:** in the end-sliver certificates, the hand-off between polygon edges is not enclosed in the
     error bound. We expect it at round-off size, but δ0 is defined where the margin runs out, so this is not a margin
     argument (at spin 0.6 and E = 1.5 one certified lower bound is 2.2e−16);
   - both fixes (outward rounding with the branch in interval arithmetic; the hand-off enclosed, δ0 recomputed) are
     planned for version 2. Until then, the grades of Statement A and the end sliver are stated as subject to these
     items.
10. **Wording and framing.**
    - Version 1's sentence that Carter's constant does not survive the twist is replaced by the precise statement: no
      additional functionally independent first integral, in involution, meromorphic near the complexified orbit (at
      the stated grade), citing Morales–Ramis for first order.
    - "Physical range" is replaced by "range with real axis data".
    - e₋ = 1/e₊ is stated with its assumption (an asymptotically flat solution with the given axis data, not
      established here), and "k = 0 is Kerr" is qualified: for 0 < k < 4 the real-axis data tend to Kerr's as k → 0⁺
      only where 3z² > a².
    - Proposition 2's scope is stated: our majorant proof covers the Ernst potentials; the step to the full metric
      near the axis is a stated hypothesis.
    - The runs at spins 0.8 and 0.9, "in progress" at version 1, are stated neutrally: not reported here.
    - The summary's title no longer speaks of losing Kerr's hidden symmetry.

## Not changed
- Every claim and number of version 1, apart from the corrections above. In particular δ0 at spin 0.6 stays
  1.37e−11: it is the T48b certificate's 1.3728776e−11 (`data/nve/t48b_fixed/out_fixed.txt`) rounded down. A later
  spin-general run (`data/nve/t48b_spin/out_3_5.txt`) gives 1.32e−11; the table caption now names both.
- No external expert has reviewed this work.
