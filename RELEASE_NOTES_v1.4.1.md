# Ansatz Machine v1.4.1: release notes (RELEASE CANDIDATE, 2026-12-01; prepared, not released)

**Status: one stretch closed; software and certificates only; the paper is unchanged.** v1.4.0 certified spin 0.6
(E = 0.8) on [4, 30/7] except one stretch, U28 = [4.275, 30/7 − 1/500], which stayed numerical only. v1.4.1 closes it.
**At spin 0.6, every real k in [4, 30/7] is now covered by an interval certificate**
(`data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md`). Preprint version 2 (doi:10.5281/zenodo.24659299) is not
changed and does not use these certificates.

## Changelog since v1.4.0
1. **U28 closed (Addendum B2-7 of `data/nve/route1_check/C2_B2FIX_REGISTRATION.md`)**, registered before anything ran.
   - **Why U28 had failed:** its k-box (radius 17/8 of its half-width 61/14000, about 9.26e−3) reached 2.9e−3 past 30/7, where the start integrals
     stop being finite. Several top cells' glue crashed, and the cover stopped at R/20.
   - **The fix:** three segments in the geometry of P3 and the E chain, whose k-boxes stay below 30/7:
     - F3 = [4.275, 30/7 − 8/1000];
     - F2 = [30/7 − 8/1000, 30/7 − 4/1000];
     - F1 = [30/7 − 4/1000, 30/7 − 2/1000].
     Their floats entries come from the committed geometry rule, all with `geometry_ok` True.
   - **Result: all three pass the full bar.**
     - Each verdict is CERTIFIED (B2-5).
     - The ELL, M2 and M4 plants behave as required.
     - Engine gate B: 20/20, 22/22 and 18/18.
     - The order-140 M1 passes (worst point/(enclosure/100) at most 7.5e−25).
     - The prediction registered beforehand was 65% that all three certify.
   - **Joins:** read in exact rationals from each segment's own verdict line (`m1hp/u28_join_check.py`), they fill
     U28 exactly, from U27's top 171/40 to P3's bottom 30/7 − 1/500. The coverage audit, extended to F1–F3, finds no
     gap in [4, 30/7]. A drop-F2 control opens a gap exactly at F2.
   - **Run:** on the second machine, three lanes in parallel. Each took about 2 h 05 min, with a measured peak RSS of
     164 MiB per lane's whole process tree.
2. **Recorded, not hidden:**
   - **A false start.** The first launch passed each lane one malformed argument, and the runners exited at once with
     "usage". Nothing ran, and its logs are kept.
   - **A fail-closed regrade.** F3's first order-140 M1 grade stopped on a floats entry missing from the grading tree.
     It produced no result. The entry was added from the registration commit, and the grade was rerun.
   - **A reverted tool change.** A launch-guard change, which skipped virtualenv interpreters, was reverted, because
     those directories are not gitignored here.
3. **Evidence:**
   - The F1–F3 logs, covers, M1 and verdict records, lane, RSS and false-start logs: 76 files at their usual paths,
     sha256-matched against the second machine's copies (`release/EVIDENCE_MANIFEST_v1.4.1_additions.sha256`).
   - Their raw per-cell CAPD outputs (300 files, 13.3 MB) are not in git. They go to a new version of the raw-output
     dataset record as `ansatz-machine-v1.4.1-raw-cell-outputs-F1-F3.tar.gz` (4.2 MB, sha256
     0da8ab0574c8d0591782146c1618870f58387b0955cddfd070653fff49eaa2e7), checked against
     `release/RAW_EVIDENCE_MANIFEST_v1.4.1_additions.sha256` (0 mismatches on a fresh unpack).
   - v1.4.0's archive is unchanged.
4. **New tool:** `tools/rss_sampler.py` samples a lane's whole process tree with `ps` (Python standard library only).
   No new library was used.

## Not changed
- The preprint, its theorem and its numbers. ε_a and δ_a as tabulated.
- Spins 0.3, 0.8 and 0.9 on [4, 30/7]: still numerical only.
- Everything v1.4.0 certified, and its records. v1.4.0's coverage output (`coverage_audit.out`) is kept unchanged
  beside v1.4.1's (`coverage_audit_v141.out`).

## Known issues (unchanged from v1.4.0)
- Verify battery 122 needs its signature cache (`data/s122_cache`) to finish inside `--quick`'s 900 s. On a cold tree
  it reports UNDECIDED, which fails closed. Run `python scripts/122_ck_order2.py` once to build the cache.

## Limits (unchanged from the paper, §6)
- One energy (E = 0.8); the new certificates are at one spin (0.6).
- Only integrals meromorphic near the complexified orbit are excluded.
- The chain includes the author's own unrefereed Proposition 2 and Assumption (A).
- M1's independence from CAPD is in the integrator, arithmetic and error control. The problem statement it integrates
  (the equation, the c0 start integrals, the geometry) is shared, so M1 checks CAPD's enclosures, not the statement.
- These are not black holes, and non-integrability is not chaos.
- AI-assisted (paper §9). No external expert has reviewed this work.

## Software cited (unchanged from v1.4.0)
- CAPD (own build of master at 2f06098): Kapela, Mrozek, Wilczak and Zgliczyński, Commun. Nonlinear Sci. Numer. Simul.
  101 (2021) 105578, doi:10.1016/j.cnsns.2020.105578.
- MPFR 4.2.2: Fousse, Hanrot, Lefèvre, Pélissier and Zimmermann, ACM Trans. Math. Softw. 33 (2007) 13,
  doi:10.1145/1236463.1236468.
- GMP 6.3.0: T. Granlund and contributors, The GNU Multiple Precision Arithmetic Library, version 6.3.0 (released
  2023-07-30), https://gmplib.org (cited from its own pages; the site makes no citation request).
- FLINT 3.6.0 with Arb (Johansson, IEEE Trans. Comput. 66 (2017) 1281, doi:10.1109/TC.2017.2690633), through
  python-flint 0.9.0.
- mpmath 1.3.0, SymPy 1.14.0, NumPy 2.4.6 and SciPy 1.18.0, cited in full in the Zenodo description.

## AI assistance
This work was carried out with AI assistance: Claude (Anthropic) for code, analysis, literature checks and drafting,
and Gemini (Google) for hostile referee reads and cross-checks. AI outputs were treated as unverified until checked.
Every result reported as established was verified independently: by exact symbolic computation, exact linear algebra
over two finite fields, independent reimplementations and 50-digit numerics with must-fail controls,
interval-arithmetic certificates where stated, and sources read at source. Results not yet verified this way are
labelled as relayed, numerical or unverified. The author takes full responsibility for the content.
