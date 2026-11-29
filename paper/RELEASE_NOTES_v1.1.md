# Preprint version 1.1 (corrections only), 29 November 2026

Version 1.1 is a **new version of the same record** (doi:10.5281/zenodo.24623411). It corrects errors in
version 1 (28 November 2026) and states each piece's methods accurately. **It makes no new claim**: the claims are
version 1's, corrected where they were wrong. Results obtained since version 1 (the segment certificates at spins
0.8 and 0.9, and an analyticity argument on part of the range) will appear in version 2, after their own reads.

## Corrections to version 1
1. **The one-page summary said that every number in the certified parts was recomputed by a second, independent
   program. That was false.** The second implementation (a 50-digit engine) covers the node values of the segment
   certificates only. The near-Kerr ε_a certificate and the end-sliver certificates have no second implementation.
2. **"Numerical over (0, 30/7]" was false at spin 0.3** on (30/7 − 1e−12, 30/7 − 7.4e−15]: the counts stop at
   30/7 − 1e−12, and the end-sliver certificate at spin 0.3 reaches only δ0 = 7.4e−15. That stretch is covered by
   neither and is now named in the abstract, the grade table, the figure caption and the limits.
3. **Statement A was graded "proved".** It is computer-assisted, relative to the stated chain.
4. **"c2 changes sign at a\*" was loose.** c2 is complex; it passes through zero near a\* ≈ 0.908 because the factor
   I₊ does.
5. **k = 30/7 was listed as "direct classification, certified (interval arithmetic)".** The direct classification is
   50-digit floating point. k = 30/7 is certified because it lies in the closed interval of the end-sliver
   certificate.
6. **Methods and wording.**
   - The arithmetic is now stated per piece (§4.1): Arb for the segment certificates; mpmath interval arithmetic with
     floating-point glue for Statement A and the end sliver; 50-digit floating point for the counts.
   - **Two open rigour items are named:** (1) Statement A's float glue is round-to-nearest, not outward rounding;
     (2) in the end-sliver certificates, the hand-off between polygon edges is not enclosed in the error bound. Both
     are expected to be at round-off size against much larger margins, but are not yet closed. Fixes are planned
     for version 2.
   - Version 1's sentence that Carter's constant does not survive the twist is replaced by the precise statement:
     no additional first integral, in involution, meromorphic near the complexified orbit (at the stated grade).
   - "Physical range" is replaced by "range with real axis data".
   - The derivation of e₋ = 1/e₊ is stated with its assumption (an asymptotically flat solution with the given axis
     data, not established here); and "k = 0 is Kerr" is qualified: the real-axis data tend to Kerr's as k → 0⁺
     only where 3z² > a².
   - Proposition 2's scope is stated: our majorant proof covers the Ernst potentials; the step to the full metric
     near the axis is a stated hypothesis.

## Unchanged
- Every claim, grade (except item 3) and number of version 1, apart from the corrections above.
- The runs at spins 0.8 and 0.9, "in progress" at version 1, have since finished; their results are not reported in
  version 1.1.
- No external expert has reviewed this work.
