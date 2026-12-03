# Ansatz Machine: status (plain language; updated only when something changes)

*Last change: 2026-12-04 (the black ring preprint published; preprint version 4, a correction to versions 2 and 3, published). Owner of the running work: the office ansatz-machine session.*

## What we know (with grades)
- **Published (preprint version 2, doi:10.5281/zenodo.24659299; sources in `paper/`).** A computer-assisted theorem,
  relative to a stated chain of applicability results. Along the lower symmetry axis, at spins 0.3, 0.6, 0.8 and
  0.9, the geodesic flow has no additional meromorphic first integral (Morales–Ramis) for every real twist k in a
  stated set K_a. Statement A covers 0 < k ≤ ε_a: 2.79e−3, 1.92e−3 and 8.39e−4 at 0.3, 0.6 and 0.8, and ε_0.9 (about 1e−4) at 0.9; the exact values are in the paper's table of constants (`paper/main.tex`). Route (i) segment
  certificates cover [k_a, 3], or [1/80, 2] at 0.9.
- **Not covered in preprint v2:** (2.79e−3, 1/320) at 0.3; (ε_0.9, 1/80) at 0.9; (4, 30/7 − δ_a] at every spin;
  and the finite sets D_a. On these the result is numerical only (50-digit counts).
- **Since preprint v2 (software releases, not in the preprint):** at spin 0.6, all of [4, 30/7] is certified by
  interval certificates. v1.4.0 covered [4, 30/7] except U28; v1.4.1 (B2-7) closed U28. See
  `data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md`. Any change to the theorem's coverage waits for a
  preprint version 3.

## Published (2026-12-04): a second preprint, the black ring
- **10.5281/zenodo.24798058** (all versions 10.5281/zenodo.24798057; `paper_ring/`, `data/ext/ring/`). Near a complexified orbit through the hole of the neutral
  black ring, the geodesic flow has no five meromorphic integrals in involution; no irreducible Killing tensor, of any rank, with components rational in x and y.
  A proof by AI on paper, with exact checks and numerical evidence; read by AI sessions and Gemini only. The class is limited (the orbit is continued round spatial
  infinity and unphysical points); nothing about chaos, null orbits, or integrals that are only smooth outside the ring. No priority claimed; the search was not exhaustive.

## Published (2026-12-04): preprint version 4, a correction to versions 2 and 3
- **10.5281/zenodo.24794461.** Versions 2 and 3 had an error in the proof of one piece of the theorem, the end sliver (30/7 − δ_a, 30/7] at the four spins: the
  half-plane used there contains no piece of the physical lower axis. Version 4 uses a bounded domain that does, and the step is proved relative to the same chain;
  what is excluded on that piece is weaker than versions 2 and 3 implied. No certificate, loop or number changes (`paper/RELEASE_NOTES_v4.md`, `data/ext/domain/`).
- No new software release: v1.5.0's copy of the paper is version 3's text apart from §7.

## Published (2026-12-03): preprint version 3 and software v1.5.0
- **The two small-k gaps are closed by a new certificate** (an order-4 remainder bound; `data/nve/fable_c3/CERT_RESULT.md`):
  0 < |k| ≤ 1/80 at spin 0.9 and 0 < |k| ≤ 1/320 at spin 0.3, every complex k. Sumit has decided that the theorem adopts it.
- Preprint version 3 (10.5281/zenodo.24784707) and software v1.5.0 (10.5281/zenodo.24784223) were published on 2026-12-03, on Sumit's go
  (`paper/EXPERT_CHECKLIST_K3.md`).
- **The brute-force chain is not launched;** it stays on file as an option. Its pilot segment at spin 0.9, [1/10240, 1/5120], is
  certified, and its held-out check passed (`data/nve/route1_check/NEARKERR_P1_PB_RESULT.md`).

## What is running
- Nothing of this repo's, on the Mac or the Air.

## Releases
- **v1.5.0** (2026-12-03, GitHub release on 5877048): the archive of preprint version 3, software 10.5281/zenodo.24784223.
- **v1.4.1** (2026-12-01, GitHub release on e7e2502): software 10.5281/zenodo.24705100. Raw per-cell outputs, with
  both archives: dataset version 10.5281/zenodo.24704963 (concept 10.5281/zenodo.24679068).
- **v1.4.0** (2026-11-30, GitHub release on e35c9b5): software 10.5281/zenodo.24678955; dataset 10.5281/zenodo.24679069.
- **v1.3.0** (2026-11-29, tag on 7d62be1): the archive of preprint version 2, 10.5281/zenodo.24658556. v1.2.0:
  10.5281/zenodo.24593416.
- **Preprint** (concept 10.5281/zenodo.24623410):
  - version 1: 2026-11-28, 10.5281/zenodo.24623411;
  - version 1.1 (corrections only): 2026-11-29, 10.5281/zenodo.24646332;
  - version 2 (the computer-assisted theorem, with its proofs): 2026-11-29, 10.5281/zenodo.24659299;
  - version 3 (the two small-k stretches closed; software archive v1.5.0, 10.5281/zenodo.24784223): 2026-12-03,
    10.5281/zenodo.24784707;
  - version 4 (a correction to versions 2 and 3): 2026-12-04, 10.5281/zenodo.24794461.
- **Second preprint** (the black ring; concept 10.5281/zenodo.24798057): version 1, 2026-12-04, 10.5281/zenodo.24798058. No software release.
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
