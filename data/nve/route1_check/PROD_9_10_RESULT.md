# Route (i) production at spin 9/10: result (Air, 2026-11-29)

**Office ansatz-machine (Claude Opus).** The seal is `PROD_SEAL.md` (9/10 rows), committed before launch with its
runners and manifest (019d7bc). Target [ε_a, 2], with ε_a = 1.06e−4 (claim v3.1). The seal said in advance that the
downward chain was expected to stop early, leaving a small-k gap to be stated plainly.

**Outputs:** copied back unchanged into `air_prod_9_10/`, with sha256 equal to the Air's copies (6 files). After the
run, the Air's code was checked against `air/MANIFEST_PROD.sha256`: 14 of 14 OK, with no empty-file hash.

**The run:**
- launched 2026-11-27 04:49:10 as PID 36459 (from `logs/guard_prod_9_10.log`);
- exited rc 0 at 2026-11-29 11:18:41;
- one Air core, nice 15, under the pause-only guard, which never paused.

## Result

**Certified: for every real k in [1/80, 2] at spin 9/10, F(k) ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2].** That does
**not** cover the target [ε_a, 2]. **There is a small-k gap at 9/10: (ε_a, 1/80) = (1.06e−4, 1.25e−2),** which no
certificate covers. The driver's last lines:

    full controls passed for every mode used: True ({'Fk2': True, 'F': True})
    batch rerun of every certified verdict: identical True
    REACH (identical reruns only): certified contiguous [1/80, 2] = [1.2500e-02, 2.0]; covers the target [eps_a, 2]: False

- **The downward chain** (mode F/k²): 3 dyadic segments certified, [1/20, 1/10], [1/40, 1/20] and [1/80, 1/40], all
  with n = 20.
  - The fourth, [1/160, 1/80] (k_c 3/320), **stopped by the radius-limited rule**: it fails even with zero
    interpolation error. The largest node radius was 2.676e−3 and the smallest |f| was 1.285e−2, a ratio of about 0.21.
    These two may come from different nodes; the rule tests both. The chain stopped there without splitting, as the
    seal's stop rule requires.
  - Its lowest certified bound: |F/k²| ≥ 1.09e−2 on [1/80, 1/40].
- **The upward chain** (mode F): 19 segments 0.1 wide, [1/10, 1/5] up to [19/10, 2], all certified at depth 0, with
  **no splits**. n is 18 or 20 throughout.
- **The engine gate:** 23 gate runs (one per certified segment; [1/20, 1/10] has two, the pilot's and production's),
  and 461 of 461 node values inside their enclosures.
- **Full controls:** passed on the first segment of each mode (Fk2, F).
- **No ALARM and no Traceback.**
- **Smallest proved lower bound:**
  - upward chain: |F| ≥ 1.51e−4 on [1/10, 1/5], where F ≈ c2 k² is small;
  - downward chain: |F/k²| ≥ 1.09e−2 on [1/80, 1/40].
- **The anchor segment [19/10, 2]:** certified, n = 20, |f| ≥ 0.460, in 6149 s. Its floats entry (39/20) is identical,
  vertex for vertex, to link 0 of the C2-AN chain at 9/10 (see `C2_AN_9_10_RESULT.md`).
- **Cost:**
  - wall time **54.5 h**;
  - downward segments about 10,200 s each (the pilot's [1/20, 1/10] checkpoint resumed in 398 s);
  - upward segments 6,123–16,119 s, falling steadily as k rises (16,119 s on [1/10, 1/5], about 6,100 s from 17/10);
  - peak footprint 89 MB.
- The log's first line, `nice(5) failed: operation not permitted`, also appears in 3/10's and 4/5's. It comes from
  `fp.sh` (the footprint logger), not the driver, which ran at nice 15 under `job.sh`.

## Against the seal (`PROD_SEAL.md`, the 9/10 rows)

| prediction | P | outcome |
|---|---|---|
| no ALARM, no engine miss, no gate stop | 90% | **HIT** |
| downward chain stops by the radius-limited rule (not DMAX), at k_c in [3/2560, 3/640] | 70% | **MISS**: the rule was right, but the stop came at k_c 3/320, above the window |
| reach, lower end in [1/1280, 1/320] | 70% | **MISS**: 1/80 |
| reach, upper end 2 (the upward chain completes) | 80% | **HIT** |
| batch rerun byte-identical, full controls passed per mode | 95% | **HIT** |
| wall time 2.5–4 days | 70% | 54.5 h (2.27 days): **MISS** (faster) |
| peak footprint under 150 MB | 95% | 89 MB: **HIT** |

- **The bottom miss.**
  - The seal expected the gap to be about [1e−4, 2e−3]. It is (1.06e−4, 1.25e−2), about six times wider at the top.
  - P4-r had rated k_c 3/320 as marginal at 9/10, with a **centre** ratio of 1.9e−2 (P4R_3_10_4_5_SEAL.md).
  - The production's stop compares the segment's **largest** node radius with its **smallest** |f|, which gives about
    0.21. That is ten times the centre ratio.
  - So the seal's window was set from a measure taken at the centre, and the segment failed on its worst node. Recorded
    as a calibration point: a radius taken at the centre does not predict the radius-limited rule, which tests the
    worst case.
- **The wall-time miss.** The pilots measured about 3 h 10 min per segment on a loaded Air. The upward segments
  averaged about 2.4 h (165,892 s over 19), and fell to about 1.7 h above k = 1.7. The seal's range was built from the pilots' cost
  without allowing for that fall.
- **The listed surprises:** none happened. No segment that P4-r called radius-limited certified, and there was no
  ALARM.

## What it means, and what it does not

- **At spin 9/10, [1/80, 2] is covered by interval certificates.** Statement A covers (0, ε_a]. Between them lies
  **(1.06e−4, 1.25e−2), which is not certified**. Stated plainly, as the seal required.
  - All of this is relative to the applicability chain, with registration §5A's settings.
  - It is part of region A, not all of it.
- **The anchor for the C2-AN chain at 9/10 is now in hand** (`C2_AN_9_10_RESULT.md`). With it, [2, 4] at 9/10 is
  "except finitely many k", by §5f.
- **Across the four tested spins** (3/10, 3/5, 4/5, 9/10), all four route-(i) productions have now finished. Their
  small-k gaps:
  - 3/5 and 4/5: none;
  - 3/10: the sliver [2.79e−3, 3.125e−3];
  - 9/10: (1.06e−4, 1.25e−2), the widest.
- **Claim v3.1 is unchanged.** Route (i) stays internal until notes say otherwise, on Sumit's go via the Bridge.

**Environment:**
- MacBook Air M1; one core at nice 15;
- arithmetic under `.venv313`: Python 3.13.18, python-flint 0.9.0;
- code v6, the engine gate and the driver, byte-identical to `air/MANIFEST_PROD.sha256` (checked after the run).
