# Spin 0.6 (a = 3/5), E = 0.8, k ∈ [4, 30/7]: what the interval certificates cover (v1.4.0, DRAFT)

**Derived 2026-11-30, read-only, from this tree's committed evidence**, by `coverage_audit.py`. Its output is in
`coverage_audit.out`. The audit reads each segment's certified interval from that segment's OWN verdict line
("== v6 verdict == spin 3/5|k in [a, b]"), not from a manifest, and checks the joins in exact rational arithmetic.

## Result
| piece | what covers it | status |
|---|---|---|
| [4, 171/40] = [4, 4.275] | U00 = [4, 4.005] and U01–U27 = [4 + i/100 − 1/200, 4 + i/100 + 1/200], 28 segments (U15 = the pilot Pmid) | **certified**, contiguous |
| [171/40, 14993/3500] = [4.275, 30/7 − 1/500] | U28 | **NOT certified**: its cover was not accepted (STOPPED), so there is no verdict |
| [14993/3500, 29993/7000] = [30/7 − 1/500, 30/7 − 1/1000] | P3, under the fixed code (control B5, `v7/b2_B5.log`) | **certified** |
| [30/7 − 1/1000, 30/7 − d₂₇], d₂₇ = 1/(1000·2²⁷) ≈ 7.45e−12 | E1–E27 | **certified**; all 27 pass the full bar (`m1hp/fullbar_chain_E1_E27.out`) |
| (30/7 − δ0, 30/7], δ0 = 1.3728776e−11 | the end-sliver certificate (`data/nve/rigour/RIGOUR_FIXES_RESULT.md`, Fix 2) | **certified** (interval arithmetic; v1.3.0) |

- **The one gap is U28**, width 61/7000 ≈ 8.71e−3. On it, the result is numerical only, as in preprint version 2.
- **Joins:**
  - Consecutive endpoints from P3 through E27 are equal exactly. U27's top equals 171/40, U28's bottom; P3's bottom
    equals 30/7 − 1/500, U28's top.
  - E27's top end, 30/7 − 7.450581e−12, lies inside the sliver: 1.843× inside with the rigour-fix δ0, and 1.783× with
    the independent cross-check δ0 = 1.32869e−11 (`data/nve/SPIN_PREREGISTRATION.md`, S2).
- **Control:** with E14 removed from the full-bar table, the audit reports a new gap exactly at E14's interval
  (`coverage_audit_control_dropE14.out`). So the audit can fail.

## What "certified" means here
- For every real k in the piece: F(k) ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2]. These are the conditions the paper's segment
  certificates prove, relative to the same chain of applicability results (the paper, §§3–6).
- Each segment passes its registered bar:
  - CERTIFIED with verdict rc 0;
  - M2F/M2T0/M2T1 ALARM and M4 trips;
  - engine gate B n/n;
  - M1 PASS: the old M1 up to E18 and for U00–U27 and P3, and the order-140 M1 (B2-4) from E19;
  - from E20, also B2-5's ELL plant.
  E23's verdict stage is POST-RESULT (B2-5).

## What this does NOT claim
- **Anything at spins 0.3, 0.8 or 0.9 on [4, 30/7].** There, as in preprint version 2, the result is numerical only,
  apart from their own end slivers.
- **Anything on U28.**
- **A change to preprint version 2.** Its statements are unchanged, and it does not use these certificates.
