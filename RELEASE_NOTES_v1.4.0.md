# Ansatz Machine v1.4.0: release notes (2026-11-30)

**Status: software and certificates only; the paper is unchanged.** v1.4.0 adds interval certificates at spin 0.6
(E = 0.8) over most of the twist range k ∈ [4, 30/7], the range preprint version 2 treats numerically only. The
preprint (version 2, doi:10.5281/zenodo.24659299) is not changed by this release and does not use these certificates.
What is covered, and the one piece that is not, is in `data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md`.

## What is new
1. **Spin 0.6, k ∈ [4, 30/7]: interval certificates everywhere except one stretch.**
   - **Covered:** [4, 4.275] (28 segments U00–U27; U15 is the pilot Pmid) and [30/7 − 1/500, 30/7]. The second piece
     is made of P3 and the dyadic chain E1–E27, which joins the end-sliver certificate that v1.3.0 already had.
   - Each segment certifies, for every real k in it, F ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2]: the same conditions as the
     paper's segment certificates, relative to the same chain of applicability results.
   - **Not covered: U28 = [4.275, 30/7 − 1/500]** (width 8.7e−3). Its cover was not accepted near 30/7, and it holds no
     certificate. This stretch stays numerical only.
   - The joins are checked in exact rational arithmetic, from each segment's own verdict line, by
     `release/coverage_audit.py`. It has a must-fail control: removing E14 opens a gap exactly there.
   - E27 ends at 30/7 − 7.45e−12, inside the end sliver (30/7 − δ0, 30/7], δ0 = 1.3728776e−11 (a margin of 1.84×; 1.78×
     with the independent cross-check δ0 = 1.32869e−11).
2. **The E1–E27 chain**, [30/7 − 2d, 30/7 − d] with d = 1/(1000·2^j), j = 1..27, run as two lanes (Mac: odd j; Air:
   even j). All 27 pass the full registered bar (`m1hp/fullbar_chain_E1_E27.out`). Getting there took the fixes below,
   each registered before it was built (`data/nve/route1_check/C2_B2FIX_REGISTRATION.md`), each with controls that
   could fail.

## The fixes, and what failed on the way
- **B2-2: the self-test step** scales with the distance to 30/7. The old fixed step 1e−6 failed the self-test near
  30/7, a calibrated internal-consistency gate, not an out-of-sample test. **The first three runs of the old chain,
  D8, D9 and D10, were NOT CERTIFIED** for exactly that reason (self-test FAIL, with |D0 − FD| ≈ 5e−5). The lanes
  were stopped, and all 27 segments were rerun under the scaled step as E1–E27. The D-runs are kept as record.
- **B2-3: the CAPD glue refuses by name instead of crashing** near 30/7. A crash could never certify (it fails
  closed); this makes the refusal clean. E1 rerun under it is identical to before.
- **B2-4: control M1 at a resolved precision.** From E19 on, the old M1 FAILED: the independent reference value's
  ball (Taylor order 70, about 6e−7) had become wider than the CAPD enclosures it checks (1.1e−10 for T0 at E19).
  - In every failing cell the two balls overlapped and none were disjoint: a resolution failure, not a contradiction.
  - The new M1 recomputes the same reference at order 140, and requires the point ball to be at most 1/100 of the
    cell's narrowest enclosure, checked per cell.
  - Controls:
    - **agreement:** on all 18 segments graded by the old M1, the order-140 value lies inside the old ball, cell by cell;
    - **a planted shift** is caught (ALARM);
    - **a coarse reference** reproduces the old 14-cell FAIL on E19.
  - E19–E27 pass the new M1. The worst point/(enclosure/100) is 1.4e−13, against a limit of 1.
- **B2-5: the verdict's ellipse control at order 140.** At E23 the verdict ALARMED: "proved M below a sample".
  - All 8 samples overlapped M and none lay above it: the same resolution failure, inside the verdict. The lane
    stopped, failing closed as designed.
  - Only the 8 ellipse samples move to order 140. Nodes, held-out points, interpolation and the two-implementation
    engine gate stay at order 70, because the 50-digit gate engine is accurate to about 1e−23.
  - Controls:
    - **no-regression:** E21 is identical line for line;
    - **a must-fail plant** puts one sample above M and must ALARM; it now runs on every segment.
  - **E23's verdict stage was regraded after the ALARM was seen (post-result)**. Against the original run, only the
    OUTCOME line changed.
- **B2-6: a log check that sees a segment that never ran.**
  - The B2-5 deploy to the Air dropped the runners' executable bit: a content hash does not see a file mode.
  - So **E20, E22, E24 and E26 first failed at exec and are recorded NOT RUN (deploy mode defect)**. They were rerun
    and pass.
  - The old lane check passed those empty logs: a vacuous pass. The new check requires the segment to have run.
  - Deploys now write and verify content AND mode from git (`tools/air_deploy.sh`, `tools/air_verify.sh`).
- **A launch guard** (`tools/guarded_launch.sh`): a launch refuses unless HEAD equals the launch hash and the code is
  committed. It was added after one launch went ahead on uncommitted code; that run was stopped after 20 s and not used.

## Evidence in this tree
- Every segment's log, cover, M1 and verdict records are at their usual paths, copied from the three working copies
  with sha256 checked (`release/EVIDENCE_MANIFEST.sha256`, 1022 files). That includes the superseded D-runs, the
  lane and control logs, and the four NOT RUN logs.
- The raw per-cell CAPD outputs (6108 files, 269.7 MB) are not in git. They are published as their own Zenodo dataset,
  doi:10.5281/zenodo.24679069 (linked to this version's record), as
  `ansatz-machine-v1.4.0-raw-cell-outputs.tar.gz` (84.8 MB, sha256 1be2df01ef09482366c96bd3e31759887bed1b849bc59505b13dd323e3d793bc). Every file inside matches
  `release/RAW_EVIDENCE_MANIFEST.sha256`; this was checked by unpacking the archive into a fresh directory (0 mismatches).
- `verify.sh` on the prep commit 64855f1: ALL GREEN, 117 batteries (`release/verify_64855f1.log`).

## Not changed
- The preprint, its theorem and its numbers. ε_a and δ_a as tabulated.
- Spins 0.3, 0.8 and 0.9 on [4, 30/7]: still numerical only.

## Known issues
- **Verify battery 122** needs its signature cache (`data/s122_cache`) to finish inside `--quick`'s 900 s. On a cold
  tree it reports UNDECIDED, which fails closed. Run `python scripts/122_ck_order2.py` (no `--quick`, about 80 min)
  once to build the cache.
- **U28** is not certified (above).

## Limits (unchanged from the paper, §6)
- One energy (E = 0.8); the new certificates are at one spin (0.6).
- Only integrals meromorphic near the complexified orbit are excluded.
- The chain includes the author's own unrefereed Proposition 2 and Assumption (A).
- M1's independence from CAPD is in the integrator, arithmetic and error control. The problem statement it integrates
  (the equation, the c0 start integrals, the geometry) is shared, so M1 checks CAPD's enclosures, not the statement.
- These are not black holes, and non-integrability is not chaos.
- AI-assisted (paper §9). No external expert has reviewed this work.
