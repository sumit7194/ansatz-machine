# C2-AN item 1 at spin 4/5: CHAIN CERTIFIED (Air, 2026-11-29)
**Run:**
- Registered in `C2_AN_REGISTRATION.md`, addendum C2-AN-3 (fba2fd0), after its non-author read.
- On the Air in its own directory `~/GitHub/ansatz-air-c2an`, from files hash-equal to fba2fd0 (`MANIFEST_C2AN_4_5.sha256` there).
- `c2an_job_air.sh c2an_4_5 ./c2an_4_5.sh`, PID 62833, 2026-11-29 03:44:22 – 03:58:53, rc 0. One core, nice 15; the pause-only guard never paused.
- Sequence: K1, K1c, K2, K3 (55 s together), then the chain (804.5 s).

**Records,** copied back with sha256 equal to the Air's:
- `c2/c2an_chain_4_5.json` and `c2/c2an_control_{K1,K1c,K2,K3}_4_5.json`;
- the logs in `air_c2an_4_5/logs/`.

**Environment:**
- MacBook Air M1;
- `.venv313` (Python 3.13.18, python-flint 0.9.0, Arb), ctx.prec 256;
- lassos from the Mac (Python 3.14.5, mpmath 1.3.0).

## Result
**For every real k in J = [2.895, 4.005], at spin 4/5 and E = 4/5:**
- **(a)** The circle polygon (route (i)'s 4/5 96-gon, R0 = 1.3382) is covered by boxes on which G1, G2, B(z²/a², k) and z² + a² are certified nonzero. So is **(b)** the link's capsule lasso. In both, c0 is continued along each word from R0.
- **(c)** Re P > 0 on [0, 1/R0], so the normalisation from +∞ is analytic in k.
- **(f)** The circle's lift is closed: every singular point of c0″ lies inside the polygon.
- **The whole square S = 2 ± 1.15(1 + i) is certified free of c0's singular points for every k in J,** not only the lassos. Every link cell and every gluing cell builds `SquareField`, whose box cover tiles the whole closed square (16 × 16 boxes, exact in binary, split to depth 4 on failure). On each box, B over the box × the k-ball and z² + a² must exclude 0, or the cell fails. So each lasso, which lies in S with margin 0.05, has a closed lift.
- **(d)** On every overlap O_i, the based straight-line homotopy L_i → L_{i+1} sweeps only certified-nonsingular boxes.

| | cells | refinement | min clearance of the lasso from r+ / p+ (float diagnostic) |
|---|---|---|---|
| 11 links (59/20 … 79/20) | 121 | none (all at level 0) | 0.146 / 0.142 at 59/20, falling to 0.134 / 0.119 at 79/20 (3/5: 0.148 / 0.143 to 0.082 / 0.070) |
| 10 gluings | 10 | none | — |

**Controls:** each refused through its named guard.
- **K1** (p+ of 69/20 placed on the lasso): refused by the lasso check, on edge 25, which ends at the planted vertex 26.
- **K1c** (the polygon R0 → 0.8i → R0): refused by the walk's singular-point guard at ia.
- **K2** (L(69/20) conjugated on the gluing 67/20 → 69/20): refused by the gluing, in quadrilateral 13.
- **K3** (k = 4.2): refused by the closed lift (|w| ≤ 8.871).

**Against the predictions of addendum C2-AN-3:**

| prediction | P | outcome |
|---|---|---|
| (a)–(c) and (f) pass for all 11 links | 85% | **held** |
| (d) passes for all 10 overlaps | 90% | **held** |
| K1, K1c, K2 and K3 refuse through the named guard | 90% | **held** |
| within the 3 h bar | 90% | **held**: 14.5 min |
| point estimate 20–40 min | — | missed, faster: 14.5 min |
| the guard never pauses | 90% | **held** |

**Footprint:** sampled every 600 s, 18 MB at most. Free memory on the Air was 34% at launch.

## The post-hoc ρ bound at 4/5, and the union
- **The bound.** The certified bound on B's roots over J's 0.01-cells is max |w| ≤ 1.2257 (C2_AN_RESULT.md, addendum). B does not depend on the spin. So at 4/5, ρ(k) = max(a, a·max|w|^{1/2}) ≤ 0.8 · 1.2257^{1/2} ≈ 0.8857, so ρ(k) < 0.886 on J (allowing for the rounding of 1.2257).
- **S is not inside Ω_k at 4/5,** because S reaches in to 0.85, which is less than that bound. Γ_k is the union Ω_k ∪ S, which is well defined:
  - S is certified free of singular points (above);
  - S ∩ Ω_k is connected and contains R0. Each of its points moves right horizontally, with |z| increasing, into the convex set S ∩ {Re z > ρ(k)} ⊂ Ω_k; this needs only ρ(k) < R0, which (f) gives.
  - So c0, single-valued on Ω_k and on the convex S, agrees on the overlap by the identity theorem from R0, and is single-valued on Γ_k.
- This argument is spin-general. The Bridge checked it (2026-11-29), and it replaces the note's 3/5-only remark in the write-up.

## What this establishes, and what it does not
- **It establishes the analyticity hypothesis at 4/5.** The circle-picture based pair (M0, M1) continues as ONE family over J with closed lifts. So F, tr M0, tr M1 and P_fin(tr M1) are each holomorphic on one connected complex neighbourhood of J.
- **J contains route (i)'s certified segment [2.9, 3.0] at 4/5,** with the same words: link 0's lasso equals the 4/5 production's 59/20 entry vertex for vertex (PROD_4_5_RESULT.md). There F ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2], so P_fin(tr M1) ≠ 0. None of the three conditions vanishes identically, and D ⊂ [3, 4] is finite **by the design note's argument**.
- **That argument is still under the final hostile read** (design note v3 and MRS_SECTION.md §5f). Until the verdicts are in, this record is the certificate of a HYPOTHESIS, not yet the theorem. As at 3/5.
- **It certifies no monodromy value.** D is not shown empty.
- **At 4/5, then:** (0, 3] is covered by route (i)'s interval certificates (PROD_4_5_RESULT.md). [3, 4] is "except finitely many k", conditional on the reads above. This record says nothing about (4, 30/7).
