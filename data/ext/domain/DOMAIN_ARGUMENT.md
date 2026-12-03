# Spin 0.6 on [4, 30/7]: does Proposition 2's domain hold the loops? Hand argument and verdicts stated in advance

*4 December 2026, ansatz. Hand part, written before the script `domain_check.py`. No paper text is changed. u = z/a,
w = u^2, notation of the paper (Appendices B, C, D, H).*

## 1. Singular points for 4 <= k <= 30/7 (hand)
B(w,k) = (90-21k)w^2 - (60-18k)w + (10-k), discriminant 240k(k-4). For 4 <= k < 30/7 both roots are real; the sum
(60-18k)/(90-21k) is negative and the product (10-k)/(90-21k) positive; so both are negative and the zeros in u are
+-i y1, +-i y2. At k = 4, B = 6(w+1)^2, so y1 = y2 = 1 at the poles +-i, the root is rational and there is no
square-root branch, only the logarithms at +-i. For k in (4, 30/7), 0 < y1 < 1 < y2. At k = 30/7 the leading coefficient vanishes:
y1 -> 1/sqrt3 and y2 -> infinity. On the real line B > 0 for k in [4, 30/7].

## 2. A tree that works for every k in [4, 30/7] (hand)
T_k: the segments of the imaginary axis joining the points i y1, i, i y2 (and their mirror images), and the polygon
i y_min -> 1 -> -i y_min, y_min the smallest of them, which is at most 1. Then T_k is a compact tree; it contains every finite singular
point of c_0; it lies in 0 <= Re u <= 1 (so in 0 <= Re z <= a); it meets the real line only at u = 1, inside the rod.
At k = 30/7 drop the two points that went to infinity. Proposition 2's domain W is built from T_k as in Appendix B:
c_0'' is single-valued on P^1 minus T_k, because a large circle encloses an even number of the square-root points and
c_0'' = O(u^-4) (O(u^-5) at 30/7) gives no residues. **The far pair costs nothing for each k < 30/7**: the tree is compact for each k, but its size is not
uniform as k -> 30/7. Nothing here needs uniformity: the theorem is pointwise in k.

## 3. Where the loops are
A loop lies in W if every vertex has Re z > a = 0.6 (the tree is in Re z <= a, the loops are polygons, and Re z > a is convex).
Region B's loops are within 0.4992 of z = 2 in the records of the pilots, so Re z > 1.5; the end-sliver loops have Re u >= 2.9 (z >= 1.74).
On Re u > 1 the branch of c_0 normalised at +infinity is the same in W and in the half-plane H = {Re z > 0}, because Re u > 1 is connected and lies in
both. So the numbers of the certificates are the numbers for W.

## 4. The physical lower axis (hand), and a problem in the published text
The lower-axis data are continued **through z = infinity** (Appendix D). On the real line:
c_0 from the right: c_H(z) = int_z^inf (s-z) c_0'' ds. From the left, through infinity: c_L(z) = int_{-inf}^z (z-s) c_0'' ds.
- **k < 30/7:** sqrt(B) is even at infinity, so c_0'' has the same sign on the left, and c_0'' is even and not zero on the line, so
  c_H(z) - c_L(z) = int (s-z) c_0'' ds = -z int c_0'' ds, **which is not zero for z != 0** on (0, 1-sqrt(1-a^2)).
- **k = 30/7:** sqrt(B) is odd at infinity, so c_L uses -c_0'': the twist itself differs in sign from the branch continued directly.
**Consequence.** In the half-plane H the branch on the piece (0, 1-sqrt(1-a^2)) of the real axis is c_H, and the physical lower-axis
twist is c_L. So the sentence of Appendix H (the half-plane domain "contains the piece (0, 1-sqrt(1-a^2)) of the real lower outer axis, so the
domain ... contains a piece of Gamma_0") **does not hold for the physical branch**, and the same for Appendix C's list, its fourth domain.
It is in the text of versions 2 and 3 (tags v1.3.0 to v1.5.0). The theorem uses it for the end sliver at all four spins.
**Repair (hand):** replace H by W built from T_k. W contains the loops (section 3) and, by going round T_k through infinity,
the whole physical lower outer axis; it is connected (the plane minus a tree minus isolated points). Every inequality, loop and
enclosure is untouched. What changes is only the domain in which the integral is required to be meromorphic: near the orbit
continued round the far branch pair.

## 5. Verdicts, stated in advance
- **V1 (the question asked):** does W of Proposition 2, with T_k, contain the spin 0.6 loops for every k in [4, 30/7]?
  Prediction **YES**, for all of it, including k = 4 and k = 30/7. If some recorded loop has a vertex with Re z <= 0.6, the answer is "covers up to k = X" with X from that loop.
- **V2:** does the half-plane domain of Appendix H contain a piece of the physical lower axis? Prediction **NO** (a text error in the published
  versions, repairable, with no number changed).
- **V3:** with W in place of H, do sections 2 and 3 repair it at the other three spins' end slivers (all loops with Re u > 1)? Prediction **YES**.

## 6. The script `domain_check.py` (symbolic and numerical parts)
(a) the discriminant, the signs, the factorisation at k = 4 and the limit at 30/7, with sympy;
(b) every vertex of every spin 0.6 region-B floats entry in the repository, and the end-sliver geometry at four spins: min Re z over a;
(c) c_H against c_L by direct quadrature with the sqrt(B) branch continued along two explicit complex paths (through u = 1, and round T_k), at
    k = 4, 4.1, 4.28 and 30/7, at z = 0.1, 40 digits; must agree with the formula -z int c_0'' where k < 30/7;
(d) **plants that must be refused:** a tree crossing the line at u = 3 (would cut loops); a claim c_H = c_L (must be refused at each k).
One core, seconds. A verdict of PASS needs (a), (b), (c) and (d).

## 7. What it does not say
Not a claim that the segments themselves are right (that is the audit), nor that the theorem is extended: the paper is unchanged. The [3, 4] part, D_a, and spins
other than 0.6 on (4, 30/7 - delta_a] are untouched. The repair of section 4 is mine, one hand argument, not yet attacked.

## 8. Result of the script (4 December 2026, after it ran; sections 1 to 7 are unchanged)
`domain_check.out`: **PASS.** V1 YES, V2 NO, V3 YES, as predicted.
- All 59 segments that the published audit counts have loops among the 63 entries; the smallest Re z over all loop vertices and bases is 1.4758
  (against 0.6). **Correction:** section 3 says 1.5, taken from the pilots; the segments reach 1.4758. The argument needs only more than 0.6.
- Sliver loops: smallest Re u = 6.50, 2.90, 1.92, 1.49 at spins 0.3, 0.6, 0.8, 0.9.
- c_H and c_L at z = 0.1 differ by 1.35, 1.34, 1.31 at k = 4, 4.1, 4.28 (formula matched to 1e-6) and by -4.6 at 30/7.
- **Two script faults, fixed before this result:** a root finder that cannot handle the double root at k = 4 (replaced by the
  quadratic formula), and a name pattern that missed one segment label with a space (so the first coverage count was 58, and the check failed as it should).
  A plant written so that it could not fail was replaced before the first run. The first two runs' outputs were overwritten, not kept.

## 9. Corrections after the cold read (4 December 2026; sections 1 to 8 stay as written, and where they differ this section holds)
The Bridge and a cold reader (non-author, blind first) confirmed V1 to V3 and the problem of section 4, and listed corrections. I checked each
myself; script `domain_check_v2.py`, output `domain_check_v2.out` (**PASS**; 17 seconds). `domain_check.py` and its output are kept as they ran.

1. **The domain must be bounded.** "Through infinity" in sections 2 to 4 is wrong for the domain: Appendix C needs a bounded D. The right one is
   D_k = {|u| < R_k} minus the tree, minus the zeros of f_0, G_1, G_2, with R_k finite and larger than every singular point, and it goes round all
   of them at finite |u|. What "through infinity" is right about is only which *branch* the physical one is.
2. **The 30/7 test must be on squares.** The equation sees c_0 only squared, and my test would have passed c_L = -c_H, where the half-plane
   would have been right. Tested now: at every k the squares differ by more than 0.5 at z = 0.1, spin 0.6, and by more than 10 percent at 30/7 at all four spins;
   the plant (c_H, -c_H) is refused by the new test. At 30/7 the formula is c_H + c_L = -z int c_0'' (checked to 1e-6; it was not checked before).
   Proof that the squares differ: for k < 30/7 both are negative and different; at 30/7, c_H < 0 < c_L and their sum is not zero.
   c_L at the lower rod end agrees with `data/nve/rodend_c0.out`, a separate earlier program, at k = 4, 4.1 and 30/7; the upper and the lower arc round the tree agree.
3. **Sliver minima.** Mine were guesses of rectangle widths. From the certificates' own logs the enclosure boxes have Re u >= 6.413, 2.900, 1.906, 1.510 at spins
   0.3, 0.6, 0.8, 0.9 (mine, 6.496, 2.9, 1.925, 1.494, were wrong at 0.3 and 0.8). All are right of the tree.
4. **Spin 0.9.** Confirmed: the chain's square S has Re z > 0.85 and contains z = a = 0.9, where Appendix B's tree crossed the real line, so Gamma_k was not inside W as printed.
   On k in [1.895, 4] every branch point has Re z <= 0.517 (4,001 points), the rod's inner end is at 0.564, so any crossing in (0.564, 0.85) works.
   I take one rule for all spins: **the tree is the star of straight segments from z* = 0.9 a to every singular point** (0.27, 0.54, 0.72, 0.81; inside the rod at
   each spin). A star needs no choice of branches, meets the line only at z*, and at spins 0.3, 0.6 and 0.8 lies in Re z <= 0.72 on the chain. It replaces T_k of section 2 (which is also fine for k >= 4).
5. **main.tex, "free of c_0's singularities".** Confirmed false for k < 4 (Re u = 0.264 at k = 3.95) and for complex k on the counts' rectangle. On a 121 x 121 grid the largest Re u is 9.93
   (the reader's "about 9"); **that number depends on the grid**: at k = 30/7 - 1e-12 + 1e-12 i, in the rectangle, it is 2.9e5. Near the real-k loops at spin 0.6 (Re z > 1.4, |Im z| < 0.6) the grid has no branch point.
   For real k in [4, 30/7] the half-plane is free of them. The counts are numerical, with a disc guard in the code.
6. **The cost, in numbers.** For k < 30/7 the surface goes round the far pair at |u| = s_k, s_k^2 ~ 120/(7L): 1.05e7, 2.4e5, 5.8e4, 4.8e4 at the slivers' lower ends (reproduced). It grows without bound as k -> 30/7.
   **"Cannot be shortened":** I can support a narrower statement than the reader's. A path that crosses the imaginary axis at most once, at |u| < s_k, arrives on another branch: c_H, or one with c_0'' of the opposite sign
   (tested: through the gap below the far pair at k = 4.1 and 4.28 the result is neither c_L nor -c_L). I have not excluded a path that winds several times round the inner points; I don't claim it.
7. **Section 3's condition** clears only the tree; the zeros of f_0 and G_2 that W also removes are outside the loops' enclosure (the certificates) or removed by Appendix C's paragraph on finitely many points.
8. **Vacuous or near-vacuous tests of mine:** the plant (d) of v1 compared one number with 3 (the same function now tests both trees); "c_L = -c_H" (above).
9. **Not checked, still:** the certificates (not rerun); Proposition 2 and Assumption (A) (taken as stated); that each audited segment's run used the matching floats entry (only that an entry exists inside each segment, 59 of 59; min Re z 1.4758 over 63 records, of which 61 are distinct k);
   the double cover's connectedness is not needed (each component carries both the loops and the real piece).

**Where the error came in:** `data/nve/MRS_SECTION.md` sections 1 and 4 had the right domain; Appendix H did not. `git grep` finds the sentence in the tags v1.3.0 to v1.5.0 and not in v1.0.0 to v1.2.0 or preprint-v1.1.
**Wording:** `WORDING_PROPOSAL.md` (ten replacements in five files; made by `make_wording.py`, which applies them to a copy, each old text exactly once; the copy compiles, 27 pages, nothing undefined). `paper/` is unchanged.

## 10. What the paper now says (4 December 2026, on the branch for version 4)
The wording of `WORDING_PROPOSAL.md` was applied to `paper/`, with these differences: the domain D_k keeps a small distance from the tree (so that only
finitely many points are removed); the three other loop families are stated to miss the tree (Appendix B); "Re u > 1" with the four logged minima is given in
Appendix H; a sentence after Theorem 1, a "Corrections in version 4" paragraph and a sentence in section 7 were added; the sign remark says "jumps".
The disc guard of the counts (M2) is in the code (reach at most 0.6 of the distance to the nearest singular point), and the records show no failures of it.

## 11. After the second cold read (4 December 2026; the paper's text for version 4)
`text_check.py`, output `text_check.out` (**PASS**, about 40 s). I recomputed each of the reader's points before using it.
- **The turning point.** D_k removes G_1 = 0, which has a zero on the lower axis: the orbit's turning point r_-. On a grid of 241 points of (-60, rod end), at four spins and
  k = 0.01, 2, 4, 30/7 - 1e-9 and 30/7, there is exactly one sign change, between -3.5393 and -3.3112, and P > 0 next to the rod (floating point).
- **The exact bound.** Re u <= 1/sqrt3 for 0 < k <= 4 is (30-5k)^2 >= (10-k)(90-21k), and the difference is exactly 4k^2. It replaces the sampled 0.517.
- **The shortcut sentence is now proved,** for paths that cross the imaginary axis at most once, at |u| < s_k. My own derivation agrees with the reader's: through
  the gap (-i y1, i y1), or with no crossing, the branch is c_H and the squares differ; through (y1, 1) or (1, s_k) the continued branch is -c_H(-z) + A + i beta z with A real and beta not
  zero (a one-signed integral), so it is not real at real z != 0, while c_L is. The same at 30/7, where only the gap (y1, 1) exists. Direct continuation gives Im c_G = beta z to
  nine digits at spins 0.6 and 0.9, k = 4.02, 4.1, 4.28 and 30/7. Section 9 item 6 ("I have not excluded a path that winds several times") still holds.
- **Versions 1 and 1.1:** I read the text. They name no domain for the end piece; they state Zariski density there, and apply Morales-Ramis at the numerical grade. The false sentence is not in them.
- `data/nve/MRS_SECTION.md` carries dated notes at the three places (sections 1 and 4); the old lines are kept.
- **Correction to the line on versions 1 and 1.1 above (same day):** "they name no domain" is too strong. Both say that the loops lie in a disc in Re z > 0 that is free of the twist's
  singularities; neither says that this region contains a piece of the orbit, and neither spells out the domain on which Morales-Ramis is applied (at the numerical grade, for the whole range). The paper's wording follows this.
