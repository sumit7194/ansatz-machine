# Spin 0.6 (a = 3/5), E = 0.8, k ∈ [4, 30/7]: what the interval certificates cover (v1.4.1 RC)

**v1.4.1: [4, 30/7] is FULLY covered at spin 0.6.** In v1.4.0 one stretch, U28 = [4.275, 30/7 − 1/500], was not
covered. Three segments F3, F2 and F1 (Addendum B2-7 of `C2_B2FIX_REGISTRATION.md`, registered before they ran) now
fill it exactly.

**Derived from this tree's committed evidence**, by `coverage_audit.py`. The v1.4.1 output is
`coverage_audit_v141.out`; v1.4.0's is `coverage_audit.out`, kept unchanged. The audit reads each segment's certified
interval from that segment's OWN verdict line ("== v6 verdict == spin 3/5|k in [a, b]"), not from a manifest, and
checks the joins in exact rational arithmetic.

## Result (v1.4.1)
| piece | what covers it | status |
|---|---|---|
| [4, 171/40] = [4, 4.275] | U00 = [4, 4.005] and U01–U27 = [4 + i/100 − 1/200, 4 + i/100 + 1/200], 28 segments (U15 = the pilot Pmid) | **certified**, contiguous |
| [171/40, 3743/875] = [4.275, 30/7 − 8/1000] | F3 (B2-7) | **certified** (full bar, new M1) |
| [3743/875, 7493/1750] = [30/7 − 8/1000, 30/7 − 4/1000] | F2 (B2-7) | **certified** (full bar, new M1) |
| [7493/1750, 14993/3500] = [30/7 − 4/1000, 30/7 − 2/1000] | F1 (B2-7) | **certified** (full bar, new M1) |
| [14993/3500, 29993/7000] = [30/7 − 1/500, 30/7 − 1/1000] | P3, under the fixed code (control B5, `v7/b2_B5.log`) | **certified** |
| [30/7 − 1/1000, 30/7 − d₂₇], d₂₇ = 1/(1000·2²⁷) ≈ 7.45e−12 | E1–E27 | **certified**; all 27 pass the full bar (`m1hp/fullbar_chain_E1_E27.out`) |
| (30/7 − δ0, 30/7], δ0 = 1.3728776e−11 | the end-sliver certificate (`data/nve/rigour/RIGOUR_FIXES_RESULT.md`, Fix 2) | **certified** (interval arithmetic; v1.3.0) |

- **No gap.** The old U28 run (STOPPED, no verdict) stays on record and does not count.
- **Joins:**
  - Consecutive endpoints are equal exactly: U27 to F3, F3 to F2, F2 to F1, F1 to P3, and P3 through E27
    (`m1hp/u28_join_check.out`, `coverage_audit_v141.out`).
  - E27's top end, 30/7 − 7.450581e−12, lies inside the sliver: 1.843× inside with the rigour-fix δ0, and 1.783× with
    the independent cross-check δ0 = 1.32869e−11 (`data/nve/SPIN_PREREGISTRATION.md`, S2).
- **Controls (the audit can fail):**
  - dropping E14 from the full-bar table opens a gap exactly at E14 (`coverage_audit_control_dropE14.out`, v1.4.0);
  - dropping F2 opens a gap exactly at F2 (`coverage_audit_v141_control_dropF2.out`).

## What "certified" means here
- For every real k in the piece: F(k) ≠ 0, tr M0 ≠ 0 and tr M1 ∉ [−2, 2]. These are the conditions the paper's segment
  certificates prove, relative to the same chain of applicability results (the paper, §§3–6).
- Each segment passes its registered bar:
  - CERTIFIED with verdict rc 0;
  - M2F/M2T0/M2T1 ALARM and M4 trips;
  - engine gate B n/n;
  - M1 PASS: the old M1 for U00–U27, P3 and E1–E18; the order-140 M1 (B2-4) for E19–E27 and F1–F3;
  - from E20, and for F1–F3, also B2-5's ELL plant.
  E23's verdict stage is POST-RESULT (B2-5).

## What this does NOT claim
- **Anything at spins 0.3, 0.8 or 0.9 on [4, 30/7].** There, as in preprint version 2, the result is numerical only,
  apart from their own end slivers.
- **A change to preprint version 2.** Its statements are unchanged, and it does not use these certificates.
