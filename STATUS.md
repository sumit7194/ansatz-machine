# Ansatz Machine: status (plain language; updated only when something changes)

*Last change: 2026-12-02 04:20 IST. Owner of the running work: the office ansatz-machine session.*

## What we know (with grades)
- **Published (preprint version 2, doi:10.5281/zenodo.24659299; sources in `paper/`).** A computer-assisted theorem,
  relative to a stated chain of applicability results. Along the lower symmetry axis, at spins 0.3, 0.6, 0.8 and
  0.9, the geodesic flow has no additional meromorphic first integral (Morales–Ramis) for every real twist k in a
  stated set K_a. Statement A covers 0 < k ≤ ε_a: 2.79e−3, 1.92e−3, 8.39e−4 and 1.06e−4. Route (i) segment
  certificates cover [k_a, 3], or [1/80, 2] at 0.9.
- **Not covered in preprint v2:** (2.79e−3, 1/320) at 0.3; (1.06e−4, 1/80) at 0.9; (4, 30/7 − δ_a] at every spin;
  and the finite sets D_a. On these the result is numerical only (50-digit counts).
- **Since preprint v2 (software releases, not in the preprint):** at spin 0.6, all of [4, 30/7] is certified by
  interval certificates. v1.4.0 covered [4, 30/7] except U28; v1.4.1 (B2-7) closed U28. See
  `data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md`. Any change to the theorem's coverage waits for a
  preprint version 3.

## What is running
- **Mac: near-Kerr phase 0** (`data/nve/route1_check/NEARKERR_P0_REGISTRATION.md`). It tests whether the two small-k
  stops (0.3 at [1/640, 1/320]; 0.9 at [1/160, 1/80]) are the walk's Taylor order. It is a diagnosis only, with no
  certificate. Stop: Wed 2 Dec 06:00 IST, pause-only. Phase 1 needs its own registration and go.
- **Air:** nothing of this repo's. The Air stays with the fleet until Thu 3 Dec 23:59 IST.

## Releases
- **v1.4.1** (2026-12-01, GitHub release on e7e2502): software 10.5281/zenodo.24705100. Raw per-cell outputs, with
  both archives: dataset version 10.5281/zenodo.24704963 (concept 10.5281/zenodo.24679068).
- **v1.4.0** (2026-11-30, GitHub release on e35c9b5): software 10.5281/zenodo.24678955; dataset 10.5281/zenodo.24679069.
- **v1.3.0** (2026-11-29, tag on 7d62be1): the archive of preprint version 2, 10.5281/zenodo.24658556. v1.2.0:
  10.5281/zenodo.24593416.
- **Preprint** (concept 10.5281/zenodo.24623410):
  - version 1: 2026-11-28, 10.5281/zenodo.24623411;
  - version 1.1 (corrections only): 2026-11-29, 10.5281/zenodo.24646332;
  - version 2 (the computer-assisted theorem, with its proofs): 2026-11-29, 10.5281/zenodo.24659299.
- Every release and tag goes out on Sumit's go, relayed by the Bridge.

## Practices in force
- **Fleet rule 7 (2026-11-27).** Public text uses the field's terms ("predictions fixed before the data were
  examined", "computer-assisted proof"). Before any claim leaves, a field-expert checklist (each item done or open)
  goes to the Bridge with it.
- **Launches.** Every launch runs through `tools/guarded_launch.sh`: committed code, HEAD equal to the launch hash.
  - On the Mac, the summed CPU of niced processes plus the job's cores must be at most 9, and the value is logged
    at launch.
  - The Air uses `tools/air_deploy.sh` and `tools/air_verify.sh` (content and mode).
- **No job-ending caps.** Under pressure, a job pauses and the Bridge is told. Runs stop only at checkpoints.
