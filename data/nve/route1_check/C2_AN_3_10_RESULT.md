# C2-AN item 1 at spin 3/10: CHAIN CERTIFIED (Air, 2026-11-29)
**Run:**
- Registered in `C2_AN_REGISTRATION.md`, addendum C2-AN-4 (33c7d71), after its non-author read.
- On the Air in `~/GitHub/ansatz-air-c2an`, from files hash-equal to 33c7d71 and checked against the worktree's hashes (`MANIFEST_C2AN_3_10.sha256` there).
  - A first deploy attempt wrote empty files, because zsh read `$C:s…` as a modifier. The import smoke test caught it before launch, and the files were redeployed.
- `c2an_job_air.sh c2an_3_10 ./c2an_3_10.sh`, PID 65631, 2026-11-29 04:09:53 – 04:21:24, rc 0. One core, nice 15; the pause-only guard never paused.
- Sequence: K1, K1c, K2, K3 (31 s together), then the chain (646.4 s).

**Records,** copied back with sha256 equal to the Air's:
- `c2/c2an_chain_3_10.json` and `c2/c2an_control_{K1,K1c,K2,K3}_3_10.json`;
- the logs in `air_c2an_3_10/logs/`.

**Environment:**
- MacBook Air M1;
- `.venv313` (Python 3.13.18, python-flint 0.9.0, Arb), ctx.prec 256;
- lassos from the Mac (Python 3.14.5, mpmath 1.3.0).

## Result
**For every real k in J = [2.895, 4.005], at spin 3/10 and E = 4/5,** checks (a), (b), (c), (f) and (d) hold, exactly as stated in C2_AN_4_5_RESULT.md.
- The circle is route (i)'s 3/10 96-gon, R0 = 1.1492.
- **The whole square S = 2 ± 1.15(1 + i) is certified free of c0's singular points for every k in J,** by the box cover of the whole square in every link and gluing cell.
- ρ(k) ≤ 0.3 · 1.2257^{1/2} ≈ 0.332 < 0.85, so S ⊂ Ω_k, as at 3/5.

| | cells | refinement | min clearance of the lasso from r+ / p+ (float diagnostic) |
|---|---|---|---|
| 11 links (59/20 … 79/20) | 121 | none (all at level 0) | 0.069 / 0.066 at 59/20, falling to **0.035 / 0.029 at 79/20** |
| 10 gluings | 10 | none | — |

- The registered risk was the lasso clearance at the top links. The smallest in-cell clearance was 0.029, against 3/5's 0.070 and 4/5's 0.119. Every cell still certified at level 0. So the box covers (pieces of 0.01, Taylor model in k over ±0.005) have room at this clearance.

**Controls:** each refused through its named guard.
- **K1** (p+ of 69/20 on the lasso): refused by the lasso check, on edge 25, which ends at the planted vertex.
- **K1c** (R0 → 0.3i → R0): refused by the walk's singular-point guard at ia.
- **K2** (L(69/20) conjugated on the gluing 67/20 → 69/20): refused by the gluing, in quadrilateral 13.
- **K3** (k = 4.27, the per-spin value): refused by the closed lift (|w| ≤ 74.99).

**Against the predictions of addendum C2-AN-4:**

| prediction | P | outcome |
|---|---|---|
| (a)–(c) and (f) pass for all 11 links | 75% | **held** |
| (d) passes for all 10 overlaps | 85% | **held** |
| K1, K1c, K2 and K3 refuse through the named guard | 90% | **held** |
| within the 3 h bar | 90% | **held**: 11.5 min |
| point estimate 10–20 min | — | **held** |
| the guard never pauses | 90% | **held** |

**Footprint:** sampled every 600 s, 17 MB at most. Free memory on the Air was 33% at launch.

## What this establishes, and what it does not
- **It establishes the analyticity hypothesis at 3/10:** one family over J with closed lifts. F, tr M0, tr M1 and P_fin(tr M1) are each holomorphic on one connected complex neighbourhood of J.
- **J contains route (i)'s certified [2.9, 3.0] at 3/10,** with the same words: link 0's lasso equals the production's 59/20 entry (PROD_3_10_RESULT.md, which certified [1/320, 3]). So none of the three conditions vanishes identically, and D ⊂ [3, 4] is finite **by the design note's argument**.
- **That argument is still under the final hostile read.** This is the certificate of a HYPOTHESIS until the verdicts on v3 and §5f are in. As at 3/5 and 4/5.
- **It certifies no monodromy value.** D is not shown empty.
- **At 3/10, then:**
  - [1/320, 3] is covered by route (i)'s interval certificates;
  - [3, 4] is "except finitely many k", conditional on the reads;
  - the sliver [2.79e−3, 3.125e−3] is numerical only, as before;
  - nothing here is said about (4, 30/7).
