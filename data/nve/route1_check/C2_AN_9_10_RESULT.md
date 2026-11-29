# C2-AN item 1 at spin 9/10: CHAIN CERTIFIED, anchor landed (Air, 2026-11-29)
**Run:**
- Registered in `C2_AN_REGISTRATION.md`, addendum C2-AN-5 (36992a0), after its non-author read.
- On the Air in `~/GitHub/ansatz-air-c2an`, from files hash-equal to the worktree at 36992a0 (`MANIFEST_C2AN_9_10.sha256` there, no empty-file hash).
- `c2an_job_air.sh c2an_9_10 ./c2an_9_10.sh`, PID 68871, 2026-11-29 04:41:13 – 05:11:45, rc 0. One core, nice 15; the pause-only guard never paused.
- Sequence: K1, K1c, K2, K3 (53 s together), then the chain (1774.7 s).

**Records,** copied back with sha256 equal to the Air's:
- `c2/c2an_chain_9_10.json` and `c2/c2an_control_{K1,K1c,K2,K3}_9_10.json`;
- the logs in `air_c2an_9_10/logs/`.

**Environment:**
- MacBook Air M1;
- `.venv313` (Python 3.13.18, python-flint 0.9.0, Arb), ctx.prec 256;
- lassos from the Mac (Python 3.14.5, mpmath 1.3.0).

## Result
**For every real k in J = [1.895, 4.005], at spin 9/10 and E = 4/5,** checks (a), (b), (c), (f) and (d) hold, exactly as stated in C2_AN_4_5_RESULT.md.
- The circle is route (i)'s 9/10 96-gon, R0 = 1.2639.
- **The whole square S = 2 ± 1.15(1 + i) is certified free of c0's singular points for every k in J,** by the box cover of the whole square in every link and gluing cell.
- ρ reaches about 0.99 (floats), so S ⊄ Ω_k, and Γ_k is the union, as at 4/5. The union argument needs ρ(k) < R0, which (f) certifies in every cell.
- **As required in advance by the addendum, (f) and (a)–(c) hold down to k = 1.895.**

| | cells | refinement | min clearance of the lasso from r+ / p+ (float diagnostic) |
|---|---|---|---|
| 21 links (39/20 … 79/20) | 231 at level 0; 224 passed outright | 7 cells of link 79/20 refined, all certified, deepest level 2 of 3 | 0.146 / 0.144 at 39/20, 0.142 / 0.129 at 79/20 |
| 20 gluings | 20 | none | — |

**The refinement, as predicted in development:**
- The circle check failed at level 0 on the 7 top cells of link 79/20: k_c = 3.94, 3.95, …, 4.00, on the polygon's last edges (85–92).
- Their 14 halves (half-width 0.0025) all certified except 4.0025. Its two halves (4.00125 ± 0.00125 and 4.00375 ± 0.00125, level 2) both certified.
- No cell outside link 79/20 was refined. The lowest refined k is 3.9375.
- This matches the addendum's diagnosis: a k-Taylor remainder that grows with path length near k_cross, not a singular point.

**Controls:** each refused through its named guard.
- **K1** (p+ of 69/20 on the lasso): refused by the lasso check, on edge 25, which ends at the planted vertex.
- **K1c** (R0 → 0.9i → R0): refused by the walk's singular-point guard at ia.
- **K2** (L(69/20) conjugated on the gluing 67/20 → 69/20): refused by the gluing, in quadrilateral 12.
- **K3** (k = 4.2): refused by the closed lift (|w| ≤ 8.871).

**Against the predictions of addendum C2-AN-5:**

| prediction | P | outcome |
|---|---|---|
| (a)–(c) and (f) pass for all 21 links, refinement allowed | 75% | **held** |
| every refinement is in link 79/20, none below | 80% | **held**, from k = 3.9375 |
| (d) passes for all 20 overlaps | 85% | **held**, all at level 0 |
| K1, K1c, K2 and K3 refuse through the named guard | 90% | **held** |
| within the 3 h bar | 90% | **held**: 30.5 min |
| point estimate 25–45 min | — | **held** |
| the guard never pauses | 90% | **held** |

**Footprint:** sampled every 600 s, 19 MB at most. Free memory on the Air was 32% at launch.

## The anchor: PENDING (as written at the chain's result; landed, see below)
- The chain's family contains route (i)'s 9/10 target segment [1.9, 2] (k_c 39/20 = link 0's k_c). The 9/10 production certifies that segment only when it reaches it. As this is written, that production has certified up to 8/5 and is running [8/5, 17/10].
- **When it certifies [1.9, 2],** two things are checked and appended here:
  - (i) its 39/20 floats entry equals link 0's lasso (`route1_floats_an_9_10.json`), vertex for vertex;
  - (ii) the segment is certified (F ≠ 0, tr M0 ≠ 0, tr M1 ∉ [−2, 2]).
  Then none of the three conditions vanishes identically on J, and D ⊂ [1.9, 4] is finite by the design note's argument.
- **If the production does not certify [1.9, 2],** the chain still stands, but it needs another anchor: one rigorous point value in J. That goes back to the Bridge.

## What this establishes, and what it does not
- **It establishes the analyticity hypothesis at 9/10 over [1.895, 4.005]:** one family with closed lifts, so F, tr M0, tr M1 and P_fin(tr M1) are each holomorphic on one connected complex neighbourhood of J.
- **It establishes no finiteness yet.** That needs the anchor (above), and the final hostile read of the design note v3 and §5f, as at the other spins.
- **It certifies no monodromy value.**
- **At 9/10, then:**
  - route (i) covers [ε_a, 8/5] so far and is running;
  - once the anchor lands and the reads clear, [2, 4] is "except finitely many k" from this one chain, covering both 9/10 gaps, [2, 3] and [3, 4];
  - nothing is said about (4, 30/7).

## The anchor: LANDED (appended 2026-11-29, after the 9/10 production exited)
The 9/10 production exited rc 0 at 2026-11-29 11:18:41. Its record is `PROD_9_10_RESULT.md`, with the outputs in
`air_prod_9_10/`, sha256 equal to the Air's. Both checks named above hold.
- **(i) The words.** The production's 39/20 floats entry (`air_prod_9_10/data/nve/eps/route1_floats_prod_9_10.json`)
  equals link 0's entry in `route1_floats_an_9_10.json` in every field except `sec`, the float generator's wall time
  (34.5 s against 35.3 s). No computation uses it; it enters only the run's identity hash (ENV6). *(Erratum, 2026-11-29: first written as "equals"; my first check
  compared only the fields listed below, and a recheck of every field found `sec`. The same holds at 3/10, 3/5 and 4/5.)*
  - The lasso is identical vertex for vertex (53 of 53).
  - So are spin, R0, F, T0, T1 and the points; geometry_ok is True in both.
  - So link 0's words are route (i)'s words on the anchor, with the same circle, base and normalisation.
- **(ii) The segment.** [19/10, 2] is CERTIFIED: F ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2] for every real k in it, with
  n = 20 and |f| ≥ 0.460.
  - Its engine gate passed 21 of 21 node values.
  - The batch rerun of every certified verdict was identical, and full controls passed for both modes.
- **So none of the three conditions vanishes identically on J, and D ⊂ [2, 4] is finite at 9/10,** by §5f (v-final,
  b40ca9d), whose 9/10 table row is updated to match.
- **Not changed by this:** no monodromy value is certified, and D is not shown empty. Nothing is said about (4, 30/7).
  The production's small-k gap (1.06e−4, 1.25e−2) is a separate matter, stated in `PROD_9_10_RESULT.md`. It does not
  touch [2, 4].
