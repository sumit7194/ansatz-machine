# Black ring, one-day test: registration

*4 December 2026, ansatz. Written before the builder and the group code. The only code so far is
`derivation_check.py` (the symbolic check of section 2, no group, no Ricci tensor); its output is
`derivation_check.out`. Units R = 1, mu = 1. Exact arithmetic where possible; otherwise 50 digits.*

## 0. What changed while writing this
The plan was a numerical test that might pass. The derivation shows more: on the fixed plane y = -1 the normal
equation has six singular points, each with exponent difference 1/2, and then **Kovacic's degree count alone gives
SL(2,C), by hand, for every ring parameter and almost every energy** (section 3). The third orbit comes out abelian
for a structural reason. So the numerical run is now a check of a hand proof. **The group test cannot see an error in
the accessory coefficient q** (the count uses only exponents), so a separate check of the equation itself is added
(section 5, D1). If the hand argument is wrong somewhere, sections 2 and 3 are the place to attack.

## 1. Metric, builder, Ricci check
ds^2 = -(F(y)/F(x)) (dt - C(1+y)/F(y) dpsi)^2 + (F(x)/(x-y)^2) [ -G(y)/F(y) dpsi^2 - dy^2/G(y) + dx^2/G(x) + (G(x)/F(x)) dphi^2 ],
F(s) = 1 + lambda s, G(s) = (1-s^2)(1+nu s), C^2 = lambda(lambda-nu)(1+lambda)/(1-lambda), 0 < nu <= lambda < 1,
-1 <= x <= 1, y <= -1. No conical singularity on the ring's balance condition lambda = 2nu/(1+nu^2); Ricci-flat without it.
Form taken from the standard literature form, not transcribed from one page: **it counts only if the Ricci tensor vanishes.**
- **Builder:** takes a rational metric matrix, the plane's transverse coordinate, and the cyclic momenta; returns p, q of
  rho'' + p rho' + q rho = 0, by the expansion in section 2, from the inverse of the full matrix.
- **Ricci check (exact, rational):** all 15 components at 4 rational points with (nu, lambda, C) = (1/3, 3/5, 4/5)
  (balanced, rational) and at 2 points with unbalanced (nu, lambda) with C^2 rational. C enters by C^2 and linearly in g_tpsi.
  **Refuse if any component is nonzero.**

## 2. Orbits and normal variational equations
Along a fixed plane H = (A0 p^2 + b p_rho^2 + W0 + rho^2 (A1 p^2 + W1))/2 to second order in the transverse radius rho.
With Pi = -1 - W0 = A0 p^2 and the plane coordinate as the variable,
**p = (1/2) d ln(A0 Pi/b^2), q = b c/(A0 Pi), c = (A1/A0) Pi + W1.**
Second derivation: `derivation_check.py` starts from the 5x5 metric, inverts it, expands, and compares: 5 of 5 OK.

- **O1. y = -1, p_psi = p_phi = 0** (y = -1 - rho^2). L = E^2 F(x)/(1-lambda) - 1.
  p = 1/2 [G'/G + F'/F + L'/L] - 1/(x+1);
  q = (1-nu)/(2 G L) [ 2L/(x+1) - E^2 lambda F/(1-lambda)^2 + (x+1)^2 C^2 E^2/(2(1-lambda)(1-nu)F) ].
  | point | exponents | type |
  |---|---|---|
  | x = -1 (spatial infinity) | 1/2, 1 | regular |
  | x = 1; -1/nu; -1/lambda; x_P (zero of L) | 0, 1/2 | regular |
  | x = infinity | 0, 1/2 | regular (q = O(x^-3)) |
  Distinct when E^2 is not 1 nor (1-lambda)/(1+lambda), and nu < lambda; x_P = -1/nu needs E^2 < 0, x_P = -1/lambda needs mu = 0.
- **O2. y = -1, p_psi = 0, p_phi != 0.** N = (1-x)(1+nu x)L - (x+1)p_phi^2 (a cubic). p = 1/2[F'/F + N'/N - 1/(1+x)] and
  q = (1-nu)/(2(1+x)N) times the same bracket. The points x = 1 and -1/nu cancel. Singular: -1 (1/2, 1); the three zeros of
  N and -1/lambda (0, 1/2); infinity (0, 1/2). Distinct when N has distinct zeros and N(-1), N(-1/lambda) != 0.
- **O3. x = +1, p_phi = p_psi = 0** (x = 1 - rho^2). Q2 = (1+nu y)(E^2(1+lambda) - F) + E^2C^2(1-y^2)/(1+lambda) is
  divisible by F (the value of C^2 makes Q2(-1/lambda) = 0). Singular: y = -1 (0, 1/2), y = 1 (1/2, 1), the one remaining zero (0, 1/2),
  infinity (-1/2, 0). Four points; -1/nu and -1/lambda are ordinary.

**The transverse block.** On the slice p_psi = 0 the transverse directions are a plane; rotation invariance splits the
variational equation into the rho-equation twice, times a rotation from the p_t p_psi cross term (a quadrature), as in the
paper's Lemma "full block". The coefficient of p_psi^2 agrees with b/rho^2 once psi is rescaled by sqrt(1-lambda)/(1-nu) (h).

## 3. The group, by hand
Normal form v'' = r v with r = sum over five finite points of -3/16/(x-c)^2 plus simple poles; at infinity r has order 2
with coefficient -3/16 (exponent difference 1/2). Kovacic (1986):
- case 1: alpha = 1/4 or 3/4 at each point, so d = alpha_inf - sum <= 3/4 - 5/4 < 0;
- case 2: e in {1,2,3} at each point, so d = (e_inf - sum)/2 <= (3 - 5)/2 < 0;
- case 3: e in [3,9] at each point, so d = (n/12)(e_inf - sum) <= (n/12)(9 - 15) < 0.
Hence the group is **SL(2,C)** for O1 and O2 under the stated conditions, whatever the accessory coefficients. A second
argument: pulled to the curve w^2 = (five points), genus 2, the equation has no singular point, and such an equation on a
compact surface of genus 2 is irreducible and non-elementary. **O3:** four such points, genus 1, where the potential is
constant in the uniformising variable u: solutions exp(+-k u), identity component abelian for every E.
Consistency with RESULTS 158 (the 4D axis count: solvable needs at most four such points).

**What it would give (a draft, not claimed here):** for 0 < nu < lambda < 1, E as above, the Morales-Ramis theorem excludes
any further integral in involution with H, p_t, p_phi, p_psi, independent of them, meromorphic near the complexified orbit O1.
H is rational, so the paper's Assumption (A) and Proposition 2 have no analogue. **To write and attack:** that theorem's
covering step (tau to x is a double cover); the six points are removed from the orbit; the reduction at p_psi = 0 and the axis
x = 1; involution, not just existence. A neighbour of the six points is not needed.

## 4. Numerical group test (O1, O2, O3)
Parameters: nu = 1/3, lambda = 3/5, C = 4/5 and E = 5/4; second: nu = 1/3, lambda = 3/5, E = 4/5; O2 with p_phi = 1/2.
Base point b = i. Around each finite singular point: straight segment, circle of radius 1/4 of the distance to the nearest
other one, back; the sequence and orientation are fixed by the argument of c - b. Gauge to trace-free form. 50 digits,
Taylor order 80, step <= 0.4 of the distance to the nearest singularity; repeated at 70 digits with order 110 and step 0.3.
The two must agree to 1e-30. Closure: the product of the five loops times the loop at infinity is the identity to 1e-30,
and det M_i = 1 to 1e-40.
- Even words: A_ij = M_i M_j. **SL(2):** for some pair, F = tr[A_ij, A_kl] - 2 has |F| > 1e-10, |tr A_ij| > 1e-10, and tr A_kl is
  further than 1e-10 from each of the 11 finite traces (the paper's Lemma, density). **ABELIAN:** every pair of even words has
  |[A,B] - 1| < 1e-25. **INDETERMINATE:** neither, or a closure, det or agreement failure.

## 5. Controls, and what each can fail
| control | expected | it would catch |
|---|---|---|
| Flat (nu = lambda = 0): closed form (1+x), sqrt(1-x^2) | matches to 1e-40, ABELIAN | a wrong expansion |
| 5D Myers-Perry, one spin, planes theta = pi/2 and 0, through the same builder (r^2 as variable) | ABELIAN | a builder that always says SL(2) |
| O3 | ABELIAN | the same, on this substrate |
| RESULTS 158: K (Kerr) and Z (ZV, delta = 2) | SOLVABLE, as recorded | a broken loop code |
| RESULTS 158: B3 (delta = 3) and A3 | not solvable | a code that always says abelian |
| D1: full nonlinear Hamilton equations, rho0 = 1e-8, x from -1/2 to 1/2, 40 digits, against the rho-equation | relative difference < 1e-12 | an error in q, which the group test cannot see |
| **Planted failure 1:** C replaced by 2C in the metric | Ricci check REFUSES | a check that cannot fail |
| **Planted failure 2:** 2C^2 in q of O1, metric unchanged | D1 REFUSES (difference > 1e-3); the group test is **expected not to notice** | a check that cannot fail; stated weakness |
Note: "ZV reproduced" means 158's record, where the axis equation is solvable although that spacetime is not integrable.

## 6. Predictions (fixed now)
O1: SL(2) at both energies. O2: SL(2). O3: ABELIAN. All controls as in the table. My confidence: O1 and O2 95% (the exponents
are exact), O3 95%. If O1 or O2 comes out ABELIAN, the hand argument is wrong, and that is the result to report.

## 7. Verdicts, and what they do not mean
- **PASS:** Ricci-flat; D1 passes; controls and plants as expected; O1 and O2 SL(2), O3 ABELIAN. Means: numerical support of the
  hand argument at three parameter choices; the proof stands or falls on sections 2 and 3 and on the steps to write.
  It is **evidence, not a theorem**. It is about the geodesic flow near one orbit; not about chaos, not about null rays
  (mu = 0 changes the points), not about Killing tensors that are not in involution, and not about other ring solutions.
- **FAIL:** O1 or O2 ABELIAN with all controls good; or the equation wrong by D1; or the metric not Ricci-flat. Reported as such; the note's item A ends.
- **INDETERMINATE:** any numerical failure of section 4, or a control failing: the instrument, not the question.

## 8. Cost and rules
One core, nice 10, the fleet gate; estimated minutes; stop and tell the Bridge at one hour or one day. No push.
Code, record and output in one later commit. Version of everything: mpmath and sympy of the repository's `.venv`.

## 9. Literature (what was read, 4 December 2026)
- arXiv:1412.7033 (Igata, Ishihara, Yoshino): HTML text, passages found by keyword plus the introduction (a page reader read the rest): the proof for black ring geodesics "still remains an open problem"; what they prove is
  the Newtonian limit separable. arXiv:2006.05052 (Igata) and arXiv:1208.2548 (Grunau et al.): the same way; the first is numerical, the second has
  separation on the planes only. arXiv:1012.5725 (Igata, Ishihara, Takamori) and 1212.0416, 1302.0291, 1410.1023 (Killing-Yano bounds), 2102.09992, 2005.01418,
  2204.06267: abstracts. Citing lists (INSPIRE): 1412.7033 (5), 1012.5725 (23), 1208.2548 (34): titles.
  arXiv search: "black ring" with geodesic, integrab*, Killing tensor, Galois, Ziglin, Kovacic, chaos: titles. Nothing found that
  closes it. A web search for a differential Galois, Morales-Ramis, Melnikov or Ziglin proof found none.
- **Not found in print is not "not done".** Not searched: theses, non-arXiv journals, paywalled text of citers. **No priority is claimed.**

---
# Amendment A1 (4 December 2026, after run 1 and before any change to the code)
**Run 1** (code 48b54a7, `run1/`, 275 s, one core): verdict **INDETERMINATE**, by section 7, and it stays on record. Passed: the Ricci checks (balanced, two
unbalanced, Myers-Perry), plant 1, the builder's q against the registered formula (four), D1 for O1 and O2 (7e-17), plant 2 in D1 (0.11), the four RESULTS 158 cases.
Failed: every group case, on gates; so the flat and Myers-Perry controls, and plant 2 in the group test, too. **I have seen run 1's group numbers** (witnesses and commutators), so this amendment
is not blind; it changes no bar, prediction, parameter of the physics or meaning of a verdict.

Causes, both mine:
1. **The numerical settings of section 4 cannot meet its own bars.** Taylor order 80 with steps of 0.4 of the radius truncates at about 0.4^80 = 1.5e-32, above the bars 1e-40 (det, flat closed form), and it feeds the
   agreement bar. Registered settings and bars were inconsistent.
2. **A bug in the code:** the loops were ordered by the argument measured with its cut pointing DOWN from the base point, where the singular points are; section 4's order needs the cut pointing up (no point
   lies there). So the product of loops was taken in a wrong order when points lie on both sides below the base, and the closure gate failed, as it should. (It passes where all points lie on one side.)

Changes, and only these:
- Taylor order 130 at 50 digits (0.4^130 = 2e-52) and 150 at 70 digits with steps 0.3 (4e-79). Bars unchanged.
- The order key is the argument of (c - b)/(-i). No other change to loops, base point, radius or gauge.
- The loop matrices are written to the output (30 digits), so that a later reader can recompute the test.
- **Two revert controls, which must FAIL their gate:** (R1) the old order key, on O1 at E = 5/4, must fail the closure gate; (R2) order 80 at 50 digits, on the same case, must fail the det gate.
Run 2 is the whole sequence of sections 1 to 5 with these, and its verdict is the reading. If run 2 fails a gate again, the verdict is INDETERMINATE and I stop and report; there is no A2 without the Bridge.
