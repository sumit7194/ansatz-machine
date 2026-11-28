# Route (i) production at spin 4/5: result (Air, 2026-11-29)

**Office ansatz-machine (Claude Opus).** The seal is `PROD_SEAL_3_10_4_5.md` §4, committed before launch with its
manifest (3ca2294; runner in 8d94f79). The scope was Sumit's decision (a), via the Bridge: [ε_a, 3], with any small-k
gap stated plainly.

**Outputs:** copied back unchanged into `air_prod_4_5/`, with sha256 equal to the Air's copies (6 files).

**The run:**
- launched 2026-11-27 15:01:59 as PID 53409 (from `logs/guard_prod_4_5.log`);
- exited rc 0 at 2026-11-29 03:11:32;
- one Air core, nice 15, under the pause-only guard, which never paused.

## Result

**Certified: for every real k in [1/1280, 3] at spin 4/5, F(k) ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2].** That covers the
target [ε_a, 3], since 1/1280 = 7.8125e−4 < ε_a = 8.39e−4. **There is no small-k gap at 4/5.** The driver's last lines:

    batch rerun of every certified verdict: identical True
    REACH (identical reruns only): certified contiguous [1/1280, 3] = [7.8125e-04, 3.0]; covers the target [eps_a, 3]: True

- **The downward chain** (mode F/k²): all 7 dyadic segments certified, [1/1280, 1/640] up to [1/20, 1/10], with
  n = 18–22.
  - The lowest, [1/1280, 1/640], certified with |F/k²| ≥ 7.33e−2. P4-r had measured the Arb radius of F at its lower
    end as 1.05e−2 of |F|, a quarter of 3/10's 4.32e−2 at its own lowest segment, where 3/10 then stopped
    radius-limited.
- **The upward chain** (mode F): 29 segments 0.1 wide, [1/10, 1/5] up to [29/10, 3], all certified at depth 0, with
  **no splits**.
  - n is 16 from k = 1/5 to 21/10, then rises: 18, 18, 18, 20, 20, 22, 24, 26 and **38 on [29/10, 3]**, just under the
    driver's n > 40 split rule, as the top check found.
  - [29/10, 3] found the top check's checkpoint on disk (17 dq records and 1 row of the same code hash) and still took
    5230 s, the longest segment.
- **The engine gate:** 36 of 36 gate runs, one per certified segment; 700 of 700 node values inside their enclosures.
- **Full controls:** passed on the first segment of each mode (Fk2, F).
- **No ALARM and no Traceback.**
- **Smallest proved lower bound:**
  - upward chain: |F| ≥ 1.66e−3 on [1/10, 1/5], where F ≈ c2 k² is small;
  - downward chain: |F/k²| ≥ 7.33e−2 on [1/1280, 1/640].
- **Cost:**
  - wall time **36.2 h**;
  - downward segments 73–95 min each; upward 41–68 min, and 87 min for the top one;
  - peak footprint 90 MB.
- The log's first line, `nice(5) failed: operation not permitted`, also appears in 3/10's. It comes from `fp.sh`
  (the footprint logger), not the driver, which ran at nice 15 under `job.sh`.

## Against the seal (`PROD_SEAL_3_10_4_5.md` §4)

| prediction | P | outcome |
|---|---|---|
| no ALARM, engine miss or gate stop | 90% | **HIT** |
| the downward chain certifies to the bottom (reach [1/1280, 3], no gap) | 40% | **this happened** |
| it stops radius-limited at [1/1280, 1/640]; gap [8.39e−4, 1.56e−3] | 45% | did not happen |
| it stops higher | 15% | did not happen |
| the upward chain completes to 3 | 75% | **HIT** |
| splits on the upward chain: 0–4 | 70% | 0: **HIT** |
| n on the upward chain within [14, 40] on every unsplit segment | 80% | 16–38: **HIT** |
| batch rerun byte-identical, full controls passed per mode | 95% | **HIT** |
| wall time 40–80 h | 70% | 36.2 h: **MISS** (faster) |
| peak footprint < 150 MB | 95% | 90 MB: **HIT** |
| stop rules: k = 2 by 11-29 18:00, k = 3 by 12-01 00:00 | — | k = 2 at 11-28 17:05, k = 3 at 11-29 03:11 |

- **The wall-time miss.** The seal's 45–55 h assumed an average n of about 25. The real average was about 18,
  because n stayed at 16 until 21/10 and only the last segment reached 38. Prove cost scales with n, so the outside-view
  ×1.5 was not needed.
- **The bottom gap.** I put 45% on a radius-limited stop at the bottom and 40% on full reach. The full reach was the
  better-supported reading: P4-r's radius ratio at the bottom was 1.05e−2 at 4/5, a quarter of 3/10's 4.32e−2.
  Recorded as a calibration point: I under-weighted my own P4-r number.

## What it means, and what it does not

- **At spin 4/5, (0, 3] is covered by interval certificates with no gap.**
  - Statement A covers (0, ε_a]; this production covers [1/1280, 3], which overlaps it.
  - All of this is relative to the applicability chain, with registration §5A's settings.
  - It is part of region A, not all of it; the top (k > 3) is not covered at 4/5 by this run.
- **Across the four tested spins** (3/10, 3/5, 4/5, 9/10), this is the third route-(i) production to finish. 3/10 has
  its sliver [2.79e−3, 3.125e−3]; 9/10 is still running on the Air.
- **Claim v3.1 is unchanged.** Route (i) stays internal until notes say otherwise, on Sumit's go via the Bridge.

**Environment:**
- MacBook Air M1; one core at nice 15;
- arithmetic under `.venv313`: Python 3.13.18, python-flint 0.9.0;
- floats under `.venv`: Python 3.14.10;
- code v6, the engine gate and the driver, byte-identical to `MANIFEST_PROD_4_5.sha256`.
