# Ansatz Machine v1.5.0: release notes (DRAFT, 2026-12-03; not released, version number not decided)

**Status: the two small-k gaps of the paper's Theorem 1 are closed by a new certificate.**

## New
1. **The order-4 certificate near Kerr** (`scripts/_nve_c3_certify.py`; records `data/nve/fable_c3/run3/`): for every complex
   k with 0 < |k| ≤ 1/80 at spin 9/10 and 0 < |k| ≤ 1/320 at spin 3/10, F ≠ 0, tr M0 ≠ 0, tr M1 ∉ [−2, 2]. It keeps the
   k³ coefficient and compares the lasso with Kerr at a moved point. The proof is Appendix I of the preprint draft.
2. **Two checks:** `paper/checks/c3_algebra_check.py` (exact algebra for the k² and k³ coefficients) and
   `paper/checks/flint_series_check.py` (python-flint series at order 32).
3. **A segment certificate** on [1/10240, 1/5120] at spin 9/10, with its held-out check. It agrees with the new
   certificate inside its range; it adds no coverage.

## Recorded, not hidden
- The first run had one defect (a tail in the wrong scaling), found by a read of the code; fixed, retested and rerun.
  All runs are kept.
- One tightness control raised its alarm in every run; diagnosed, recorded with the diagnosis.
- A second defect, found by our own checklist: `iv_to_acb` was not outward-rounded. It fed only cross-checks, not the
  bound. Fixed, tested, and the full sequence rerun (run3, the reading): every record identical to run2 except timings.
- One hold check (H5) of the segment certificate could not be evaluated from its records.

## Not changed
Everything certified earlier. The limits of the paper's Theorem 1 (the applicability chain; four spins; one energy; [3, 4]
except possibly finitely many k; nothing off the axis) all stand.
