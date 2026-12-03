# Black ring, rerun on fresh parameters: registration (4 December 2026, before its script)

Asked by the Bridge, because amendment A1 was written after run 1's numbers had been seen. Same code (`ring_test.py` at 12b97df, its functions imported unchanged), same gates, bars and verdict rules; only the parameters are new, and fixed here.
- **Balanced:** nu = 7/43, lambda = 2 nu/(1+nu^2) = 301/949, C the rational square root of lambda(lambda-nu)(1+lambda)/(1-lambda).
- **Unbalanced:** nu = 9/28, lambda = 3/4, C = 3/2.
- **Energies:** E = 7/5 and E = 9/10. **O2:** p_phi = 2/3. None of these was used before.
- Steps, per pair: Ricci-flat exactly at 2 rational points; the builder's q equal to the registered formula (O1, O2, both energies); D1 for O1 and O2 at E = 7/5 (bar 1e-12); group tests O1, O2, O3 at both energies. Base point i, loops, orders 130 and 150 as in A1.
- **Must fail:** 2C in the metric is refused by the Ricci check (each pair); the 2C^2 plant in q is refused by D1 (each pair, E = 7/5).
- **Predictions:** O1 SL(2), O2 SL(2), O3 ABELIAN, at both pairs and both energies (12 group cases). My confidence 97% each for O1 and O3, 95% for O2 (its exceptional cases are not hit: p_phi differs from C/lambda, the cubic has simple roots).
- **Verdict:** PASS if every check and every prediction holds; FAIL if a gate-passing case contradicts a prediction or the equation fails D1; INDETERMINATE if a gate fails. One run. No amendment without the Bridge. One core, through the fleet gate.
