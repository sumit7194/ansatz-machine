# Black ring, one-day test: result (4 December 2026)

**Verdict of run 2, as registered (fe7ae8b, amendment A1 7be1fde; code 12b97df): PASS.** Run 1 was INDETERMINATE and stays on record (`run1/`).
Run 2: the whole sequence, one core, 506 s, through the gate; `run2/run.out`, `run2/result.json` (with the loop matrices). 25 checks of 25.
**Grade: evidence, not a theorem.** The content is the hand argument of the registration's sections 2 and 3; the numbers check it at three parameter choices.

| orbit | E = 5/4 | E = 4/5 | predicted |
|---|---|---|---|
| O1: y = -1, p_psi = p_phi = 0 | SL(2) | SL(2) | SL(2) |
| O2: y = -1, p_psi = 0, p_phi = 1/2 | SL(2) | SL(2) | SL(2) |
| O3: x = +1, p_phi = p_psi = 0 | ABELIAN | ABELIAN | ABELIAN |

- Gates (closure, determinant, 50 against 70 digits) for the six orbit cases: worst 6e-45, 8e-49, 6e-46. O3's even commutators are below 7e-45; O1's and O2's are of order 1e4 to 1e6.
- **Metric:** Ricci-flat exactly (15 components, balanced at 4 rational points, two unbalanced sets at 2, Myers-Perry at 2). Planted 2C: refused.
- **Equation:** the builder's q equals the registered formula (four cases); D1, nonlinear Hamilton equations against the normal equation: 7e-17 (bar 1e-12). Planted 2C^2 in q: refused by D1 (0.11);
  the group test does not see it (SL(2)), as registered.
- **Controls:** flat closed forms to 1e-51; Myers-Perry, two planes, with and without the second momentum: ABELIAN; RESULTS 158 K, Z solvable, A3, B3 not.
- **Revert controls of A1:** the old order key fails the closure gate (2.06); order 80 fails the determinant gate (2.9e-32).
- A re-read of the saved matrices by a separate few lines: every loop is a half-turn (M^2 = -1 to 2e-27, the 30 saved digits), as the exponents say.

## Weak points of the run, stated
1. A1 was written after I had seen run 1's group numbers (it changed no bar).
2. **The flat control's ABELIAN verdict is vacuous:** two finite points give one even word, so there is no pair to commute. What the flat control does test is the closed form. The Myers-Perry cases (three words) and O3 carry the weight.
3. The RESULTS 158 cases go through the same stepping code but without the closure gate (they use 158's derived-subgroup test).
4. Same author for the registration, builder, group code and D1. Neon rederived the equation, exponents and degree counts by hand (blind, public set-up; its own symbolic check did not finish); the Bridge rederived section 3 and the exponents symbolically.

## The transverse block, unreduced (hand; for the write-up)
Near y = -1 use regular coordinates u + i v = rho exp(i kappa psi), y = -1 - rho^2, kappa = (1-nu)/sqrt(1-lambda). We do not reduce by p_psi (the reduction at p_psi = 0 is singular on the
axis); p_psi = kappa (u p_v - v p_u). To second order in (u, v, p_u, p_v)
  H = (A0 p_x^2 + W0)/2 + (b/2)(p_u^2 + p_v^2) + (c/2)(u^2 + v^2) + Omega (u p_v - v p_u),
  b = (x+1)^2 (1-nu)/(2F), c = A1 p_x^2 + W1, Omega = C E (x+1)^2/(2 sqrt(1-lambda) F).
(The coefficient of p_psi^2 becomes b/rho^2 exactly with this kappa; Omega comes from the p_t p_psi term. Both were checked symbolically from the inverse metric, after run 2, in a few lines not kept as a script.) With zeta = u + i v and pi = p_u + i p_v:
  zeta' = b pi + i Omega zeta,   pi' = -c zeta + i Omega pi,
and the conjugate pair with -i Omega, treated as independent. With zeta = exp(i Theta) eta, Theta' = Omega, eta obeys the rho-equation. So the block is two copies of the rho-equation, each tensored with a rank-one
equation solved by a quadrature (Theta is a hyperelliptic integral, d Theta/dx proportional to (x+1)/sqrt(F G Pi)); ratios of solutions do not see it, so each copy maps onto PSL(2) and its identity component is not abelian, as in
the paper's full-block lemma. Reduce by t only (t(x) is multivalued round the loops); at p_phi = 0, phi is constant along the orbit, and the point x = 1, on the phi axis, is one of the points removed.

## What a theorem would exclude, and what not
- Excluded (draft): a further integral, independent of H, p_t, p_phi, p_psi and **in involution** with them, meromorphic in a neighbourhood of the complexified orbit O1 (the genus-2 curve minus the six points).
- **The loops go round x = -1/lambda (where F = 0, a curvature singularity) and x = -1/nu (the zero of G that is the horizon's root, in the variable x).** So an integral with an essential singularity or a branch cut
  there, not single-valued round those points, is **not** excluded.
- Not excluded: integrals that are only real-analytic; integrals not in involution. No statement about chaos, null rays, O3, or other rings. Exceptional energies: E^2 = 1 and E^2 = (1-lambda)/(1+lambda) (and E = 0).
- The static case nu = lambda (a logarithm at -1/lambda) was not run; by hand the group is still SL(2) (Neon agrees).

## To do before any claim
The theorem's text (covering step, removed points, block, involution), an attack on it, a fresh literature check (section 9 of the registration is not exhaustive), and a person who knows the field. **No priority is claimed.**

**Environment:** Python 3.14.5 (`.venv`), mpmath 1.3.0, sympy 1.14.0, macOS arm64, one core, nice 15 (10 asked; the shell adds 5).

## Correction (4 December 2026, while writing the theorem text)
The paragraph above on the class says that an integral "with an essential singularity or a branch cut" at x = -1/lambda or -1/nu is not excluded. That is right for a branch cut (not single-valued round the point) and **wrong for an
essential singularity with single-valued continuation**: those points are removed from the curve, the theorem asks for nothing there, and the monodromy lies in the Galois group over the meromorphic functions on the open curve. So the latter is excluded.
The paper says this (`paper_ring/main.tex`, "Limits, and what was checked").

## Rerun on fresh parameters (4 December 2026; registered in RERUN_REGISTRATION.md at 0a029ca, before its script f8e2237)
**PASS.** One run, one core, through the gate, 485 s (`rerun/`). Balanced (7/43, 301/949) and unbalanced (9/28, 3/4), E = 7/5 and 9/10, p_phi = 2/3 for O2. **12 of 12 predictions**, 18 of 18 checks; `ring_test.py` unchanged since 12b97df.
Gates over the 12 cases: closure below 6e-43, determinant 5e-48, 50 against 70 digits 2e-44. D1 at most 2e-16 (bar 1e-12); both planted errors refused at both pairs (0.017 and 0.32 for the second). O3's even commutators below 2e-40.
This removes weak point 1 above (the amendment was not blind), not the others.
