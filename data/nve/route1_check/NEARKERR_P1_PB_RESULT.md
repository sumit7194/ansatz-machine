# Near-Kerr phase 1, lane P-b: result (2026-12-03)

**Records:** d681115 on personal/2026-12-02-nk-pb (data only); a byte-identical copy in this branch at 5173ba9 for H8.

## Outcome
- **The segment:** [1/10240, 1/5120] at spin 9/10 is CERTIFIED in phase 1's sense.
  - n = 26, ρ = 4.
  - |F/k²| ≥ 0.015817052 (proved error 7.764e-5).
  - |tr M0| ≥ 1.999999999.
  - |Im tr M1| ≥ 3.794162033.
- **Checks:** full controls passed, the rerun is identical, batteries ok, no alarm.
- **Run time:** 45,499 s on one core (2026-12-02 15:02 to 2026-12-03 03:41).

## Hold criteria (NEARKERR_CHAIN_HOLDS.md)
- **H1, H2, H3, H4, H6, H7:** clear.
  - H2: cost is 1.10× the projection; the gate took at most 9.8 min per node.
  - H3: 4.9e-3.
  - H4: 4.8e-51.
  - H6: certified at depth 0, n = 26.
  - H7: worst ratio 0.23 (tr M0).
- **H5:** fires literally (0.88), NOT EVALUABLE at the recorded precision.
  - The node balls are stored as printed strings whose midpoints are rounded to about 5e-16, against a recorded rad_F
    of 6.2e-17. So the distance from the centre is dominated by print rounding.
  - T3 lies inside every node ball, and T3 − T2 is about 1e-69.
  - The Bridge's ruling: H5 is recorded this way and not rewritten.
- **H8 (the registered held-out check, nkh8 at 5173ba9, records nk/h8/h8_pb*): PASS.**
  - Arm A PASS: at all 11 points (3 held-out, 8 ellipse points at ρ = 4), T3's F, tr M0 and tr M1 lie inside the
    recorded balls. |T3 − T2| ≤ 2e-69 against half-widths ≥ 8.6e-20, so no point is UNRESOLVED.
  - Arm B PASS: |T3| ≤ the proved M at every ellipse point. M's slack over the sampled max is 1.0 (tr M0) and 1.77
    (tr M1); F's is 1.65e13, which is slack, not a test.
  - Every control as stated: the value plants (±1.5 and ±0.5 half-widths) and the point plant are flagged, their twins
    are not, and the M plants fire. NO POWER: none.
  - As registered, this does not test the F/k² interpolation bound. The bound is 7.764e-5 and the largest recorded
    distance is 3.3e-7, so the ratio is 2.4e2; this carries no reading.

## Agreement with the k³ certificate (a statement of agreement, not a proof of either)
The k³ certificate (data/nve/fable_c3/CERT_RESULT.md, 9866eb5; the same numbers in run3) certifies (Z1)–(Z3) on 0 < |k| ≤ 1/80 at spin 9/10, which
contains this segment. Both methods say CERTIFIED on [1/10240, 1/5120], by independent routes: a Chebyshev interpolation
of Arb node values with the ATAP bound, and an order-4 analytic remainder bound in interval arithmetic.

## Lane note (for future lanes)
Store ball midpoints at full precision (not printed strings) so that H5 can be evaluated.
