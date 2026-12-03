# The k³ certificate near Kerr: plan, fixed before any code (DRAFT for the Bridge's approval, 2026-12-03)

**Status:** draft text, no code. Nothing in this plan is coded or run before the Bridge approves it.
**Revision 1 (2026-12-03 ~02:20):** the independent cold read of Fable's bound is back. It is at
/Users/sumit/Github/TheBridge/fleet/reads/opus_coldread_fable_bound_2026-12-03.md: no failing step, and five
requirements. Each is now in this plan and marked [CR1]–[CR5]: the homotopy condition (§3(g)), monotonicity of every
k-dependent quantity (§2.5), the Z1⁻¹ step written out (§2.3), the hidden hypotheses (§2.6), and the determinant of S (§2.1).

## 0. What it would establish, and the reading fixed now
- **Claim, if it passes.** For every complex k with 0 < |k| ≤ r, the twisted pair satisfies (Z1) F(k) ≠ 0,
  (Z2) tr M0 ≠ 0 and tr M1 ≠ 0, and (Z3) tr M1 ∉ [−2, 2]. These are the same three conditions Statement A certifies
  on 0 < |k| ≤ ε_a (EPS_EFFECTIVE.md §3; Lemma 2.1 of paper/main.tex is the density criterion they feed). The
  conditions are unchanged. Only the radius changes, through an order-4 remainder bound in place of the present
  first-order one.
- **Targets:** r = 1/80 at spin 9/10 (the gap between ε_0.9 (Table 1) and 1/80); r = 1/320 at spin 3/10.
- **Reading, fixed now:**
  - **R1:** (Z1)–(Z3) certified at t = 1/80 (spin 9/10) with every control of §5 as stated. The 9/10 gap is closed
    by this certificate, and the chain is not needed at 9/10. Likewise at spin 3/10 with 1/320.
  - **R2 (hybrid):** the largest certified grid radius r9 lies in (ε_0.9, 1/80). Then the chain is needed only on
    [r9, 1/80]. The segment layout for that interval is a new ruling, not part of this plan.
  - **R3:** r9 ≤ ε_0.9. The route adds nothing at 9/10, and the chain goes ahead as planned.
  - **ALARM:** any control of §5 fails. The run stops, and no radius from it is used.
- **Also reported:** the certified radius on the t-grid of §4; the (Z1) margin |c2|t² / (|c3|t³ + E_C + E_L) at each
  target; and the inflation of each certified constant over its floating-point value from the grade
  (`data/nve/fable_c3/bound_*.json`).
- **My predictions (stated before code):**
  - spin 3/10 reaches 1/320: about 95%;
  - spin 9/10 reaches 1/80: about 60%;
  - the inflation of the total remainder at 1/80 is between 1.2× and 2.5× (the budget is 3.9×);
  - the binding term at 9/10 is the lasso's ζ (the tamed Dyson square), as in the float grade.

## 1. Provenance and credit (ready for Sumit; public wording is his decision)
> The k³ coefficient formula, the affine-shift taming of the lasso and the order-4 remainder bound used here are due
> to Fable 5.2 (an Anthropic model), in a personal session on 2026-12-02. The session answered a brief written by this
> project (fable_briefs/2026-12-02_ansatz.md). This project checked them blind against the 50-digit monodromy engine:
> c3 agrees to about 21 digits at five spins, the controls fail as required, and the bound is above the true remainder
> at every point tested (data/nve/fable_c3/, commits 0f87cc7 and 2277500). The interval certificate is this project's
> implementation [commit, once run].

Fable's three answer files are cited by path and sha256 (GRADING.md). Nothing public moves before Sumit decides
(the Bridge's ruling 4).

## 2. The mathematics used, each piece with its source
1. **Exact identities.**
   - F = tr N² − tr(M1 N M1⁻¹ N), with N = M0 − I (EPS_EFFECTIVE.md §2).
   - M1 = S⁻¹ D Ẑ S for any analytic affine map ζ = α(k)z + β(k) that is the identity map at k = 0 (Fable part 2 §2.2;
     proof sketch there, which I will write out in full in the certificate's docstring).
   - S(k) = Φ_K(αb + β)⁻¹ diag(1, 1/α) Φ_K(b). **[CR5]** det S = 1/α (det Φ_K = W at both points), so S is NOT
     unimodular. S⁻¹ is computed as α·adj(S), never as adj(S). The adjugate trick is used only on Ẑ and Z1, whose
     determinant is 1.
   - S1 = S′(0) = −Φ_b⁻¹ [[0, η(b)], [−η(b) q_K(b), α1]] Φ_b, with η = α1 z + β1. Derived here from
     Φ_K′ = A_K Φ_K; it agrees with Fable's closed form, and the float grade confirms it (1e-12).
2. **The c3 formula** (Fable part 1 §1.3), applied to enclosures of X, Y, Ξ and m.
   - Passed blind: at |k| = 1/50 it agrees with the engine to about 1e-21 at five spins.
3. **The bound** (Fable part 2 §3.1–§3.2), with the actual integrals in place of its leading-order recipe.
   - I re-derived each step while coding the float grade: the ordered-integral identity for the second Dyson term;
     the tail ℓ³e^ℓ/6; adj(I + Q) = I + adj(Q) with ‖adj Q‖_F = ‖Q‖_F for 2 × 2 matrices; and
     |tr(DAD⁻¹B)| ≤ μ²‖A‖‖B‖.
   - The float grade shows the bound above the truth everywhere tested (slack 2,400–2,700 at 9/10, 310–460 at 3/10).
   - The Bridge's independent cold read of §2.2, §2.4 and §3.1–§3.3 found no failing step (Revision 1).
   - **[CR3] The step Fable leaves implicit, written out.**
     - det Z1 = det(D⁻¹M1) = 1. With Z1 = I + Q, Q = kΞ + R1 and ‖R1‖ ≤ ζ: Z1⁻¹ = adj(Z1) = I + adj(Q), since adj is
       linear on 2 × 2 matrices and adj(I) = I.
     - adj(kΞ) = −kΞ, because tr Ξ = 0. So Z1⁻¹ − I + kΞ = adj(R1), and ‖adj(R1)‖_F = ‖R1‖_F ≤ ζ.
     - Then V := Z1 N Z1⁻¹ − N = k[Ξ, N] + V2, with V2 = R1 N + N adj(R1) + Q N adj(Q). So
       ‖V2‖ ≤ ‖N‖(2ζ + (t‖Ξ‖ + ζ)²), which is Fable's expression.
     - The proof is written into the certificate's docstring.
   - In E_C, the term ν² may be replaced by ν²/2, since |ρ12 ρ21| ≤ (|ρ12|² + |ρ21|²)/2 ≤ ‖ρ‖_F²/2. This plan uses
     ν²/2.
4. **(Z2) and (Z3)** as in Fable part 2 §3.3: |tr N| ≤ √2 (t‖X‖ + t²‖Y‖ + ν) < 2, and
   |Im tr M1(0)| > t|τ1| + √(|m|² + |m|⁻²) ρ_Z. Here ξ̂11 = ξ11, since S1 − D⁻¹S1D has zero diagonal.
5. **Monotonicity in t [CR2].**
   - EVERY k-dependent input bounds its quantity on the whole closed disc |k| ≤ t by a function nondecreasing in t:
     ε2, ε3, ε̂2, σ and σ_A alike, not only the circle's ε.
   - The form used here is a Cauchy majorant on a FIXED circle |k| = R. For f analytic on |k| ≤ R with
     f = O(k^j): ‖f(k)‖ ≤ (sup over |k| = R of ‖f‖)·(|k|/R)^j / (1 − |k|/R). This holds for matrix-valued f in any
     norm, through the vector-valued Cauchy integral. It is nondecreasing in t and valid on the whole disc.
   - The reader's form (sup over |k| = r, times (t/r)^j, by subharmonicity) would serve equally well. Only one form
     is used per quantity, and the code says which.
   - Every k-independent quantity (ℓ1, ℓ̂1, ‖X‖, ‖Y‖, ‖Ξ‖, ‖Ξ̂‖, ‖S1‖, ‖D⁻¹S1D‖, entries, m, μ²) is an interval
     enclosure, never a float.
   - Then every term of E_C + E_L is a positive monomial of degree ≥ 4 in t times a nondecreasing function, so
     (|c3|t³ + E)/t² is nondecreasing, and one check at t = r covers 0 < |k| ≤ r.
6. **Hypotheses the text leaves unstated, each certified [CR4].**
   - **One basis.** Everything is in the u0-scaled Kerr basis: the entries of X and Y in E_C, every norm, and ν.
     Fable's unscaled entries (part 1 §1.5) are never mixed with scaled bounds. c2 and c3 themselves are
     basis-invariant (checked in the grade), and they are computed in the same scaled basis anyway.
   - **Analyticity on the closed disc |k| ≤ R** (R = R_k, and R_S for S):
     - Δq on boxes covering C and L (§3(i));
     - α and β, i.e. P_J(k) − R_J(k) ≠ 0 (an interval check on the k-disc);
     - Φ_K(ζ_b(k)), i.e. ζ_b off Kerr's singular set (§3(g)).
   - **Branches.** U and √(ND) on L̂ are continued from ζ_b, and to ζ_b along the base segment b → ζ_b, with the branch
     pinned at b (§3(h)).
   - **Kerr's frame is single-valued round C.** No zero of N or D lies in |z| ≤ R0 (an interval check), so √(ND) and
     U return to themselves and M0(0) = I.

## 3. What is enclosed, and how
**Tools.** mpmath.iv at 40 digits for box bounds, as the present Statement A certifier does. Arb (python-flint, as
the segment certificates) for the walk of 3(a). The code reuses `_nve_eps_certify.py` (boxes, branch pinning,
winding, holomorphy) and `_nve_c2_certify.py` (I±, ω) by import, without editing them. The new code goes in a new
script, `scripts/_nve_c3_certify.py`.

**(a) The k-jets of the monodromies: X, Y on the circle; Ξ and m on the lasso; hence c2 and c3.**
- These come from a walk, in Arb, of the variational equations of v″ + qv = 0 at the single point k = 0, of order 2
  on the circle and order 1 on the k = 0 lasso.
- q0, q1, q2 enter as exact k-Taylor coefficients (truncated-series arithmetic from the definition of q, as in the
  grade's formula script), each a z-series at every step, with the z-tail majorants of the existing walker.
- **No k-disc remainder is carried along any loop.** The C2-TM walk, which carried one, blew up on the lasso
  (C2_TM_PROBE_RESULT.md: growth to 1e28 after the winding). This plan uses exact jets at one k only.
- **Second route, for the overlap check of §5:**
  - X from the existing I± certificate (x11 = −I0/2κ, x12 = −I₋/2κ, x21 = I₊/2κ);
  - Ξ from Ξ̂ + S1 − D⁻¹S1D, with Ξ̂ = ∫_L (q̂1/W) V dz certified by quadrature of the TAME integrand;
  - m from the ω certificate.
  Each must overlap the walk's enclosure.

**(b) Enclosed as COMPLEX numbers on every box (tight; no moduli before integration).**
- q1 and q2 on the circle boxes;
- q̂1 on the lasso boxes;
- the second-order tamed coefficient G2(z) = [f2(z) V(z) + f1(z) η(z) V′(z)] / W, where f = α⁻¹q(z; k) − α q_K(αz + β)
  = k f1 + k² f2 + …, with f1 = q̂1 and V′ from U′ = 1/√(ND);
- ψ = |√(ND)| cosh(2κ(Re U − u0))/κ, with Re U enclosed per box.
- These give ℓ1 = ∮|q1|ψ, the t²-part of ε2 (t² ∮|q2|ψ), ℓ̂1 = ∫|q̂1|ψ, and the t²-part of ε̂2 (t² ∫‖G2‖ψ-weighted).
- The fineness is fixed now: 4,000 circle boxes and lasso pieces of length 0.002 (finer than the present 720 and
  0.003). It is raised only by the refinement rule of §4.

**(c) Bounded by MODULI (the next-order tails only), by Cauchy majorants in k on |k| = R_k.**
- With R_k = 0.2 (inside the certified holomorphy radius 0.3, at both spins):
  - circle: |Δq − kq1 − k²q2| ≤ M(z)(t/R_k)³/(1 − t/R_k), with M(z) ≥ sup over |k| = R_k of |Δq(z; k)|, enclosed on
    z-box × k-boxes through the subtraction-free structure P = P_K(1 + γs) of the present certifier;
  - lasso: ‖αB̂(αz + β; k) − kB̂1 − k²G2‖ ≤ M̂(z)(t/R_k)³/(1 − t/R_k) in the same way, where M̂ bounds the
    tamed function on |k| = R_k, with the frame shift included.
- **R_k is fixed now** at 0.2. If a tail binds, the grid of §4 reports it; changing R_k is a new ruling.

**(d) The ε3 term of ν:** t³∮|q3|ψ is NOT used. ε3 ≤ M(z)-tail as in (c). (q3 would need the third-order twist;
not worth it here.)

**(e) σ and σ_A** (the S-terms):
- S(k) is explicit. It is enclosed on k-boxes covering |k| = R_S = 0.1. The majorant
  σ(t) ≤ (sup over |k| = R_S of ‖S − I − kS1‖) (t/R_S)² / (1 − t/R_S) is used, and σ_A likewise.
- U(ζ_b) − U(b) is certified on the segment b → ζ_b by interval quadrature, with the branch pinned (h) below.

**(f) The root matching.**
- J = 2, with α(k) and β(k) taken as EXACT RATIONAL functions of k. Their coefficients ρ1, ρ2, π1, π2 are the
  grade's floats rounded to 16-digit rationals.
- The bound is valid for any analytic α and β that give the identity map at k = 0. The matching affects only tightness, so
  the root motion needs no enclosure. The residual mismatch, of order 1e-16, stays inside the tails of (c).

**(g) The homotopy class of the shifted lasso, for all |k| ≤ r [CR1].**
- Winding numbers alone do NOT fix the class: a commutator loop keeps winding (1, 0, 1, 0) about the four points but
  can change ω.
- The condition certified instead: the straight-line homotopy H_s(z) = (1 − s)z + s(αz + β), s ∈ [0, 1], stays off
  Kerr's singular set {r+, r−, p+, p−} for every z on L, every s and every |k| ≤ r.
- Sufficient, and what the code checks: sup over z ∈ L and |k| ≤ r of |(α − 1)z + β| < dist(L, singular set). The
  left side is enclosed on k-boxes covering the disc, the right side from L's boxes.
- The same condition, at z = b, keeps the base path b → ζ_b = H_s(b) off the singular set. So it also fixes the
  continuation used for S and for U(ζ_b).
- L's own winding (1, 0, 1, 0) is certified as in the present certifier, as before.

**(h) The branch on b → ζ_b.** This path is the homotopy's track of b, kept off the singular set by (g). √(ND) is
pinned at b as in the present certifier. On the hull of {b, ζ_b(k) : |k| ≤ r}
the branch box test (`_branch`, positive real part of every rotated factor) must pass, so one holomorphic branch
continues from b to ζ_b for every k in the disc.

**(i) Holomorphy:** as in the present certifier. A box on which G1 or G2 could vanish for |k| ≤ R_k raises. This is
needed at R_k, not only at r.

## 4. The run
- **Spins and loops:** 9/10 (R0 1.2639, u0 −0.4) and 3/10 (R0 1.1492, u0 0.7). The registered capsule (δ =
  min(0.15, 0.4·clearance)) is unchanged.
- **The t-grid:**
  - 9/10: 1/80 first, then 1/80·(21/20)^j upward to the first failure, and 1/80·(19/20)^j downward if 1/80 fails, down
    to ε_0.9 (Table 1).
  - 3/10: 1/320, then upward by the same factors.
- **Refinement rule:** if (Z1) fails at a target with a margin within 20% of passing, boxes are halved once, everywhere,
  and the run is repeated once. That is the only refinement.
- **Cost:** compute, minutes to an hour per spin on one core; code, about a day; the Bridge's review after that.
- **Launch:** the niced gate and guarded_launch, in its own process group, after the code commit. Pause, not cap.
  Memory is declared before launch.

## 5. Controls (each must behave as stated, or ALARM)
- **K1, the even plant: true k³ coefficient vanishes (must refuse).**
  - Replace the twist by c0″ = c_K″√(1 − k²φ). Then q_plant(z; k) = q(z; k²) exactly, with the loops fixed, so
    F_plant(k) = F(k²): its true k² and k³ coefficients both vanish, and its q1 vanishes identically.
  - The certifier must print NO r at both spins, and its enclosures of c2 and c3 for the plant must both contain 0.
- **K2, a true zero inside (must refuse).**
  - At the control spin 227/250, F has a true zero near k ≈ −c2/c3, with |k| about 1.6e-4.
  - Its location is measured before the run by the 50-digit engine (Newton on F, recorded).
  - The certifier must print NO r at 1/80, and any radius it reports there must be below that |k|.
- **K3, the bound against the truth (must hold), with a power check.**
  - At every radius of the grade's engine records (9/10: 1/200, 1/80, 1/50, 0.0236; 3/10: seven radii), the
    certified bound evaluated at t must be ≥ the true remainder at all 16 engine points.
  - The same bound divided by 1e4 must fall below the truth somewhere at 9/10. If it does not, K3 has no power: NO
    READING.
- **K4, two routes (must overlap), with a plant.**
  - X: walk against the I± certificate. Ξ: walk against Ξ̂ + S1 − D⁻¹S1D. m: walk against the ω certificate.
    Each pair must overlap.
  - A planted sign flip of S1 must break the Ξ overlap.
- **K5, the geometry plants (must raise).**
  - A planted α and β with |β| larger than dist(L, singular set) at |k| = r must fail the homotopy condition (g).
  - The existing branch plants (EPS_PLANT = branch, branch0) must still fail on the new segment b → ζ_b.
- **K6, the float cross-check (must hold).** Every certified constant (ℓ1, ℓ̂1, ε2, ε̂2, σ, σ_A, ‖X‖, ‖Y‖, ‖Ξ‖, ‖Ξ̂‖,
  ‖S1‖, ‖D⁻¹S1D‖, c2, c3) must contain, or bound from above, its float value from the grade. The ratio is reported as
  the inflation.

## 6. Limits, stated in advance
- The certificate covers the fixed loops and the stated spins only.
- It does not replace the segment certificates for k beyond r.
- A pass at 9/10 under R1 is a computer-assisted proof whose mathematics is part 2 §3 of Fable's answer, as checked
  in §2 here. Its strength is that of that derivation plus the interval code.
- The scalar forms of y12 and y21 (Fable part 1 §1.3) are not used. The walk encloses Y as a matrix.
- Spins other than 3/10 and 9/10 are not in this plan.

## Amendment A1 (2026-12-03, before any certificate code; APPROVED by the Bridge with additions 6 and 7)
**Why (measured).** A float probe on the grade's frame at spin 9/10 (scratch, not a registered run; R0 1.2639,
u0 −0.4) shows that §3(c), as written, cannot reach 1/80:
- **As written:** the k-tail on the circle is the Cauchy majorant of the order-3 remainder with M(z) ≥ sup over
  |k| = R_k of |Δq|. At t = 1/80 it is 280 times the true ε3 (R_k = 0.2) and 1,180 times (R_k = 0.1). The reason:
  sup|Δq| is first-order in R_k, so the majorant behaves like |q1| t³/R_k² rather than |q3| t³.
- **Effect:** it raises ε3/t³ from 0.2 to about 55, ν/t³ from 2.2 to about 57, and E_C about 25-fold. That is far
  past the 3.9× budget. The lasso's ε̂2 tail and the σ tails have the same structure.
- **The remainder's own sup:** with the sup taken of the remainder itself, the majorant is only 1.18 times the true
  ε3. But enclosing that remainder on k-boxes cancels badly (the k-wrapping of Δq is about |q1|·(arc width), which is
  comparable to the remainder).

**Change.**
1. **Exact k-jets to order K = 8.** On every box, the k-Taylor coefficients up to order 8 of every k-dependent
   integrand are computed exactly, by truncated-series arithmetic in k. This applies to:
   - Δq on the circle;
   - f(z, k) V(αz + β)/W on the lasso, with V(z + η) composed through the z-series of √(ND) and U, and q_K(z + η)
     through q_K's derivatives;
   - S(k), and D⁻¹S⁻¹D.
   The input is c0 = c_K + Σ k^m c_m with c_m″ = c_K″ · binom(1/2, m)(−φ)^m.
2. **ε-type bounds.** Each is Σ over m from j to 8 of t^m ∫‖m-th coefficient‖ψ, plus a Cauchy tail beyond order 8:
   (sup over |k| = R_k of ‖f‖ + Σ R_k^m ‖f_m‖)·(t/R_k)^9/(1 − t/R_k), with R_k = 0.2 as before.
   - The tail is about 1e-11 relative here (an estimate from the probe's sup|Δq|).
   - Every term is a positive monomial in t times a constant, so §2.5's monotonicity holds unchanged.
   - The sup over |k| = R_k is crude (moduli), as before; only its weight changes.
3. **Tool for the box enclosures: centred z-series in Arb, not direct mpmath.iv box evaluation.**
   - At each box centre, the z-series (order N) of every quantity is built in Arb (python-flint). It is evaluated on
     the box disc by Horner with a ball argument, plus a Cauchy z-tail from a crude sup on an outer box. This is the
     method of `_nve_route1_segment_v3.py` (centred enclosure).
   - Measured reason (data/nve/ROUTE1_9_10_OFFICE_DIAG.md, committed in 7dd8c18, its table at lines 42–43; quoted in
     v3's docstring): direct box evaluation inflated dq/dk 19-fold at spin 3/5 and up to 5,900-fold at 9/10.
   - mpmath.iv stays only where the plan reuses existing certified pieces (I±, ω, L's winding and branch pinning),
     unedited.
4. **Nothing else changes:** the targets, the reading R1–R3, the controls K1–K6, R_k, the boxes rule, the jets walk
   of §3(a) and the cold-read requirements.
5. **K6 gains one check:** the certified ε3/t³ at 1/80 must lie within 1.5× of the float value (0.196). If it does
   not, the A1 tightness claim is reported as failed; this does not void the run.
6. **The jets are checked before they carry a bound (the Bridge's addition (a)).**
   - At sampled points (at least 16 on C and 16 on L, including the lasso points nearest r+ and p+), the series
     arithmetic's coefficients of Δq of orders 1, 2 and 3 must agree with two independent sources:
     - Fable's q1, q2, q3 formulas (part 1 §1.4 and its code's q-orders, transcribed and run separately);
     - Cauchy means in k of the 50-digit engine's Δq(z; k) on a small k-circle.
   - The agreement must reach the series' own precision: relative 1e-30 at 60 digits, or the stated limit of the
     Cauchy mean, whichever is larger.
   - The same check is applied to orders 4 to 8 against the Cauchy means only.
   - **Plant:** binom(1/2, 2) replaced by a wrong value in the jet code (−1/8 → −1/6) must break the order-2 agreement
     by orders of magnitude more than the tolerance. If it does not, the check has no power: ALARM.
7. **Citation (the Bridge's addition (b)):** the inflation numbers of item 3 are cited by file and commit (7dd8c18).

## Amendment A2 (2026-12-03, before any code change; on the Bridge's ruling of 2026-12-03)
**Why.** The field checklist (item D7, df444cd) found that `iv_to_acb`, which turns an mpmath.iv enclosure into an Arb
ball, is not outward. It rounds the midpoint to a double and does not add the rounding error to the radius. Measured on
the ω certificate at spin 9/10: the interval is 2.4e-27 wide, the ball's radius is 1e-300, and its midpoint is 2.0e-16
(real) and 1.5e-16 (imaginary) away. So the ball does not contain the interval.

**Where it is used.** Three lines: the ω gate (`has_overlap_omega`) and K4's overlaps of X and of m. It never enters
E_C, E_L, c2, c3 or any constant of the bound. I therefore EXPECT the same verdicts. That is an expectation, not a
measurement, and this amendment exists to measure it.

**Change.**
1. `iv_to_acb` takes the exact dyadic endpoints of the interval (mpmath's `_mpi_`), and returns an Arb ball that contains both.
   It is the only change to the function of the code. The containment is checked exactly, in rationals, in the test.
2. `C3_REVERT=iv_to_acb` restores the old line, for the test only (recorded in the JSON, refused in a main run, as before).
3. `selftest_ivconv` (mode C3_MODE=selftest_ivconv): for the ω certificate and the first-order certificate's three
   integrals at the run's spin, and for planted intervals (endpoints not representable as doubles, a negative one, one
   around 0, a wide one), the ball must contain the interval exactly (Fractions). It must PASS on the new code and FAIL
   under the revert.

**The run.** The FULL registered sequence on the fixed code, controls first, as run2: selftest_npb and its revert,
selftest_ivconv and its revert, the K2 inputs as in run2, K1 at both spins, K4 s1flip, K5 homplant and branchflip, K2 at
227/250, the controls verdict, then the two targets, then K6. Into run3/. Targets, reading R1–R3, grid, boxes and
tolerances are unchanged.
- Launch: the niced gate with the limit file (8 during the office rule), one core, its own process group, pause-only.
- **Reading.** Both earlier runs stay in the record. run3 becomes the reading only if both selftests and every control
  behave as registered. If any control misbehaves: ALARM, and run2 is not quietly kept as the reading; the Bridge rules.
- K6's literal ALARM (ℓ̂1, cross-loop) is expected to recur, for the cause on record; any OTHER K6 item failing is an ALARM.

## Amendment A3 (2026-12-03, before any code change; on the Bridge's ruling after the two fresh reads of 18477cf)
**Why.** Two independent reads (the Appendix I read and the reused-pieces read, "D8"; both in the Bridge's fleet/reads/) found no
wrong step and no effect on any verdict. They found lines that are not rigorous as written, checks that are weaker than
the text says, and inputs that are not pinned. Each is closed here. "App-I read, item n" and "D8:Gn" cite their items.

**Expectation, stated before the code:** the same verdicts and radii. Numbers can move by about 1e-16 relative, because
bounds are rounded outward by one more step (items 2–4). **Any change in a recorded value beyond added fields and
timings is reported to the Bridge first, as a reading.** This is an expectation, not a measurement.

**Code changes.** Only `scripts/_nve_c3_certify.py`, `scripts/c3_controls_verdict.py`, `paper/checks/` and a new lane. The
imported certifiers (`_nve_eps_certify.py`, `_nve_c2_certify.py`, `_nve_route1_segment_v2.py`, `_nve_route1_proto.py`) are
not edited: they carry published results.
1. **[D8:G1] iv.atan2, iv.exp, iv.log** are replaced, inside this script's process and before the imports, by enclosures from
   Arb at the interval's corners. exp and log are monotone (two endpoints); atan2 on Re > 0 is monotone in each
   argument (four corners; any other call raises). **iv.cos, iv.sin** are widened by 2^-120 absolute: a margin, not a
   proof. They enter only the overlap checks and, through `_branch`, the winding and branch check of item 6, never the
   bound.
2. **[D8:G2, G2b; App-I read, item 3] Outward floats.** One helper, `up_float(x)`, the next double above the upper end, raising on a
   non-finite input. It replaces every float that is an upper bound used in an enclosure (box radii, R_k, the homotopy
   radius). The target is the next double above when the double nearest the rational is below it (it is not, at
   1/80 and 1/320: then nothing changes).
3. **[App-I read, item 4] Non-finite values raise** in the homotopy check's max/min and in mu2, and wherever a Python max/min runs over
   balls (frame, s_crude, assemble).
4. **[D8:G3; App-I read, item 2] The walk's majorant** K is the maximum of upper ends (point numbers). Its 0.9 slack and the system's
   row-sum form are in the docstring.
5. **[D8:G4; App-I read, item 6] The environment is pinned.** The run refuses if any EPS_* or C2_* variable is set; EPS_R0 is then set by
   the script. C3_R0 and C3_U0 must be the registered pair of the spin. It asserts poly[0] == b, the certifier's base
   point equals C3_R0's double, and the gon's first vertex equals b. The sha256 of every imported module of this
   repository goes into each JSON, and into the lane log at START (C3_MODE=modhash).
6. **[D8:G5] The winding of L** about (r+, r−, p+, p−) is certified in `build`, by the existing `lasso_boxes` (exact
   argument increments, branch test and pin): the enclosures must be within 1/2 of (1, 0, 1, 0). Plan 3(g) already
   promised it. The plan's K5 also promised the existing branch plants; they now run, as C3_PLANT=epsbranch and
   epsbranch0, and must be refused by `lasso_boxes`' own branch test. (The plan's "branch hull test" of 3(h) on
   {b, ζ_b} was replaced in code by an ND ≠ 0 box; that replacement was not amended then, and is recorded here.)
7. **[D8:G6; App-I read, item 1] Closure and sign.** A closure passes only if the ratio's ball contains 1 and excludes −1. The ω gate
   requires exactly one sign to overlap. The balls are recorded. The Ξ̂ series must have exactly its 24 coefficients.
   ValueError and ZeroDivisionError from the series code give NO_R with their own reason.
8. **[App-I read, item 5] The 96-gon/circle strip:** R0 (1 − cos(π/96)) + R0 π/n < the outer radius, asserted per box.
9. **The walk's step guard:** a non-positive distance to the singular set raises.
10. **[App-I read, item 7] K6** also checks that the c2 and c3 balls contain the grade's 60-digit values (no tolerance), and its
    1e-9 relative tolerance on the other nine constants is stated in its output: those are tightness checks against
    floats.
11. **[D8:G7] `flint_series_check.py`:** exact rational references, so containment is exact. Caps 32, 73 and 422;
    sqrt, exp, inverse, products, integral, derivative; recentring and the code's own `compose` and `eta_series`.

**Tests** (`C3_MODE=selftest_a3`; each must PASS, and FAIL under its revert, named in C3_REVERT):
- iv_harden: 3,000 random points each, against exact Arb enclosures of the truth;
- upfloat: random balls, exact comparison;
- walkK: balls whose doubles tie;
- closure_sign: a ball holding both 1 and −1; and the ω gate with both signs overlapping;
- finite: a NaN in the homotopy maximum;
- envpin: a process started with EPS_DELTA=wide (and another with EPS_R0) must be refused;
- strip: refused with 60,000 boxes and passed with 4,000;
- winding: enclosures for a reversed lasso are refused.

**The run (run4).** The full registered sequence, controls first: selftests of npb, ivconv and a3 with their reverts; the
K2 inputs; K1 at both spins; s1flip, homplant, branchflip, epsbranch and epsbranch0 at 9/10; K2 at 227/250; the controls
verdict; the two targets; K6. Targets, reading R1–R3, grid, box counts and tolerances are unchanged. Niced gate, limit
file, one core, own process group, pause-only. run4 becomes the reading only if every selftest and control behaves;
otherwise ALARM. All earlier runs stay. K6's literal ALARM is expected for the known item only.
**Not changed:** the claims and the radii. The reader of the diff comes after run4.

**A3, dated note (2026-12-03, after run4; the text above is as written before the code).** The expectation "about 1e-16
relative" was wrong for one field, `homotopy_eta_sup` at spin 3/10, at two of its 55 grid radii. It rose by 1.89e-9 (grid row 7)
and 2.87e-9 (grid row 55). Cause, isolated: the 1.0000001 factor on the homotopy box radius. With that factor set to 1, or
with only that line reverted, run3's value comes back exactly at all 55 radii
(`post_result/a3_homotopy_factor.{py,out}`). The shift is outward. Every other recorded change is at most 4e-16.

## Amendment A4 (2026-12-03, before any code change; on the Bridge's ruling after the read of the diff 18477cf..e5f2bc0)
**Why.** The read of A3's diff found nothing wrong in the bound and no inward rounding, and nine gaps in controls, tests,
records and text (G-a to G-i, in the Bridge's fleet/reads/). Each is closed here.

**No bound, radius or margin changes.** No line that computes an enclosure is edited. **Expectation: run5 equals run4 to
the printed digits,** except: timings; `modules` (taken at the start and again at the end), `inputs`, `versions` and `plant`
now in every record, including the three NO_R ones; and the new test outputs. Anything else that moves is reported to the Bridge first.

**Code.**
1. **G-a:** the branchflip verdict requires the exact refusal string of the lasso's closure test.
2. **G-b, call sites:** a new script, `scripts/c3_selftest_sites.py`. For each call site it replaces the helper by a
   sentinel, calls the real caller, and requires the sentinel to surface; then it applies the named one-line mutation to a
   copy of the source (the old line, or the call deleted) and requires the same test to FAIL. Sites: the homotopy radius,
   the homotopy maximum on a non-finite shift, the strip check, the winding check, the Ξ̂ coefficient count, the walk's step guard,
   the circle and lasso closures, the ω gate, the walk majorant, the double of R_k, the target's double, and the series-error
   mapping. (The read names "two missing reverts" in summary form; I read them as the coefficient count and the step
   guard, and cover the target double and the error mapping too.)
   - Rows: wide intervals for exp, log, atan2, cos, sin, and for each function a planted inward raw version that the
     un-hardened call fails; balls of positive radius for up_float; the real lasso reversed (refused) and widened
     (accepted); the REFUSE text in the environment test.
3. **G-c:** the series check gets complex centres (Gaussian rationals, exact), the certificate's own `laurent_m`,
   `Frame.predict` (against 120-digit values), and the cap-1 path of `q_jets`.
4. **G-d:** a registered run (C3_REG=1, set by the lane) refuses C3_TLOW, C3_NZ, C3_NW, C3_MATCH, an unregistered target, an unknown
   plant, or a run directory outside fable_c3. The lane unsets every C3_*, EPS_*, C2_* and NVE_* variable first. Every record
   carries its plant, the module hashes (start and end must agree), the sha256 of the files it read, and the python, python-flint and mpmath
   versions. The lane also hashes `_nve_spin_scan.py` and the input files.
5. **G-e:** everything after `build` is inside the same error handler. The old JSON is deleted before a run. In the lane a
   nonzero rc from any certificate is an ALARM.
6. **G-h:** the lane logs are committed (`git add -f`).

**Text:** G-f, G-g, G-i.

**The run (run5).** The full registered sequence on the new code, controls first, as run4, plus the call-site tests. If it
equals run4 to the printed digits apart from the fields listed above, and every test and control behaves, it is THE READING;
run3 and run4 are kept. Otherwise it is reported first. The Bridge reads this amendment's diff; there is no new cold read.
