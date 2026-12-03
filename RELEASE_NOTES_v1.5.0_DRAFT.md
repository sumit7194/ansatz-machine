# Ansatz Machine v1.5.0: release notes (DRAFT, 2026-12-03; not released; the version number is proposed and waits for confirmation)

**Status: the two small-k gaps of the paper's Theorem 1 are closed by a new certificate.**

## New
1. **The order-4 certificate near Kerr** (`scripts/_nve_c3_certify.py`; records `data/nve/fable_c3/run5/`, history in `CERT_RESULT.md`): for every complex
   k with 0 < |k| ≤ 1/80 at spin 9/10 and 0 < |k| ≤ 1/320 at spin 3/10, F ≠ 0, tr M0 ≠ 0, tr M1 ∉ [−2, 2]. It keeps the
   k³ coefficient and compares the lasso with Kerr at a moved point. The proof is Appendix I of the preprint draft.
2. **Two checks:** `paper/checks/c3_algebra_check.py` (exact algebra for the k² and k³ coefficients) and
   `paper/checks/flint_series_check.py` (python-flint's series against exact references).
3. **A segment certificate** on [1/10240, 1/5120] at spin 9/10, with its held-out check. It agrees with the new
   certificate inside its range; it adds no coverage.

## Recorded, not hidden
- The first run had one defect (a tail in the wrong scaling), found by a read of the code; fixed, retested and rerun.
  All runs are kept.
- One tightness control raised its alarm in every run; diagnosed, recorded with the diagnosis.
- A second defect, found by our own checklist: `iv_to_acb` was not outward-rounded. It fed only cross-checks, not the
  bound. Fixed, tested, and the full sequence rerun: every record identical except timings.
- Reads of the text, the reused code and the changes then found no wrong step, but lines not rigorous as written and checks weaker than stated.
  Closed in two amendments, with tests, and the sequence rerun twice (run4, run5). run5, the reported run, has no value different from run4; run4's
  largest move was 2.9e-9 relative, outward, in one diagnostic.
- One hold check (H5) of the segment certificate could not be evaluated from its records.

## Limits of the new certificate
Its proof is by hand and read by AI sessions only; there is one interval implementation; and an error of a factor of 300 in its
remainder bound would not be visible to its controls (`paper/appendix_I.tex`).

## To do at release
The software DOI, `.zenodo.json`, `CITATION.cff`, the raw-evidence dataset (if any), `docs/zenodo_description_v1.5.0.html`, a full `verify.sh`.

## Not changed
Everything certified earlier. The limits of the paper's Theorem 1 (the applicability chain; four spins; one energy; [3, 4]
except possibly finitely many k; nothing off the axis) all stand. At spin 0.6, the certificates of v1.4.0 and v1.4.1 on [4, 30/7] are unchanged and stay separate from Theorem 1.
