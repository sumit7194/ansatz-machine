# Hold criteria for the near-Kerr chain (recorded 2026-12-02, before P-b reported)

Written while P-b ran, before any of its output past the floats stage had been read. R = already in
`NEARKERR_P1_REGISTRATION.md`; J = the office's judgment. Anything added later is labelled post-result. The chain waits
for the Bridge's word after P-b in every case.

| id | kind | hold if |
|---|---|---|
| H1 | R | P-b is not CERTIFIED on every item (verdict, gate at registered settings, full controls, identical rerun, batteries, nesting "n/a"), or any MISS, ENGINE-UNRESOLVED, pin or read-only failure |
| H2 | R | measured cost per segment above 2x the 11.5 h projection, or the gate above 20 min per node for T2 + T3: report before the chain |
| H3 | J | (largest node radius + proved interpolation bound) / smallest abs(f) above 1/3 (at S2 about 7e-3) |
| H4 | J | the largest, over nodes and quantities x (F, tr M0, tr M1), of 100 abs(T3 - T2)_x / halfwidth_x above 0.1 (**wording fix made before P-b reported**: per node and per quantity. The first wording divided the largest change over the three by the smallest half-width over the three, at each node). The registered licence (100 x the change over all three <= the smallest half-width of all three, per node) is unchanged |
| H5 | J | worst abs(T3 value - ball centre) / half-width above 0.5 at any node |
| H6 | J | the segment certifies only after a split, or the chosen n is above 30: re-cost first |
| H7 | J | worst held-out distance above half the proved bound at any of the three held-out points. **Weak:** it can only fire on ball radii (S2 at Laurent order 190 would have fired it, 8.9e-5 against 1.12e-4, though it certified); reported as weak |
| H8 | J | the held-out check on P-b (`NEARKERR_H8_REGISTRATION.md`): a FAIL of arm A or B |
| H9 | J | adjacent segments' node balls do not overlap at a shared endpoint, for F, tr M0 or tr M1 (exact, from recorded files) |
| H10 | J | a FAIL of any arm of the common-mode and junction checks (`NEARKERR_COMMON_REGISTRATION.md`) |

Not a hold: a slow but in-budget run; wall time from the fleet limit.

**Theorem form used by the code** (ATAP Thm 8.2, read at source, `EPS_OFFICE_CHECK.md` B1): for the INTERPOLANT (not the
projection) through the Chebyshev extreme points cos(j pi/n), j = 0..n, on a function analytic with abs(f) <= M in the
Bernstein ellipse rho: the sup error on the segment is at most 4 M rho^-n / (rho - 1). The code's M is proved on the disc
abs(k - k_c) <= R, R = half (rho + 1/rho)/2, which contains the ellipse.

**What T3 refines relative to T2:** Taylor order per step 110 to 140; step factor 0.20 to 0.15; Laurent target 90 to 110
digits (and NW from it); working precision 70 to 90 digits.
**What T3 does NOT refine (the same in both):** E^2 as a 60-digit literal; the Newton tolerance 1e-45 on the singular
points (used for step control); the loops (lasso vertices, circle, R0); the Laurent construction's fixed contour offset
inside R0. None of these is measured as an error. So agreement of T2 and T3 does not certify the loops or the formula.
