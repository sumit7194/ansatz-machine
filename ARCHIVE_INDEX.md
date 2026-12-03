# Ansatz Machine v1.5.0: archive index

This release is the archive of **preprint version 3**, *Twisted Kerr-mass vacuum fields: non-integrability of geodesics along
the symmetry axis* (`paper/main.pdf`, 26 pages). It holds the paper's code, certificates, logs and records in **one tree**. The
published copy is on the preprint record (concept DOI 10.5281/zenodo.24623410). It is the version of record, and it cites this archive by its
DOI; the copy in `paper/` is the same text except in §7.

**Statement of record.** The theorem, its hypotheses and its grades are the ones in `paper/main.pdf` (Theorem 1, §3).
Older claim texts kept in this tree, such as `data/nve/CLAIM_FAMILY_II.md` (claim v3.1, "numerical, not a theorem")
and `ONLY_KERR.md`, are earlier statements, kept as written for the record. Where they differ from the paper, the
paper governs.

## Where each claim lives (full map: `paper/REFEREE_GUIDE.md`)
| piece (Table 1 of the paper) | proof | code | certificates and records |
|---|---|---|---|
| the variational equation and its reduction | Appendices A–D | `paper/checks/nve_derivation_check.py` (36 checks) | `data/nve/MRS_SECTION.md` |
| Statement A, 0 < k ≤ ε_a | Appendix E | `scripts/_nve_c2_certify.py`, `scripts/_nve_eps_certify.py` | `data/nve/eps/eps_<spin>_r2.out/.json`; `data/nve/rigour/` |
| **new in v1.5.0:** the order-4 certificate at small k, spins 0.9 and 0.3 | Appendix I | `scripts/_nve_c3_certify.py`, `scripts/c3_selftest_sites.py`, `tools/c3_cert_lane5.sh` | `data/nve/fable_c3/run5/` (the reported run), `CERT_RESULT.md`, `CERT_PLAN.md` there |
| segment certificates, up to k = 3 (2 at spin 0.9) | Appendix G | `scripts/_nve_route1_segment_v6.py`, `_nve_route1_production.py`, `_nve_route1_engine_gate.py` | `data/nve/route1_check/PROD_<spin>_RESULT.md` and the `air_prod_<spin>/` logs |
| [3, 4] by analyticity in k | Appendix F | `scripts/_nve_c2an.py` | `data/nve/route1_check/C2_AN_*_RESULT.md` |
| the end sliver and k = 30/7 | Appendix H | `data/nve/t48b_fixed/`, `t48b_spin/`, `t48b_s4/` | `*_r2.txt` there; `data/nve/rigour/` |
| the numerical result over (0, 30/7] | §4.1 | (as in v1.2.0) | (as in v1.2.0) |
| **new in v1.4.0 and v1.4.1, not in the paper:** spin 0.6, all of [4, 30/7] (v1.4.0: [4, 4.275] and [30/7 − 1/500, 30/7]; v1.4.1 closed [4.275, 30/7 − 1/500] with F1–F3, Addendum B2-7) | (the paper's segment conditions; registrations `C2_PROD_REGISTRATION.md`, `C2_B2FIX_REGISTRATION.md`) | `scripts/_nve_c2m.py`, `scripts/c2m_b25.py`, `scripts/c2m_m1hp.py`, `scripts/_nve_c2_capd.py` | `data/nve/route1_check/release/` (coverage audit, evidence manifest); `v7/c2m_<label>.log`; `m1hp/fullbar_chain_E1_E27.out`; raw per-cell outputs: dataset doi:10.5281/zenodo.24679069 |

## How the tree was made (v1.3.0; v1.4.0 to v1.5.0 are commits on top of it)
The tree is `main` (v1.2.0 and preprint v1 at 348744b) with three branches merged in, in this order:
- `personal/2026-11-26-route1-check` at d0cab6c: segment certificates, the [3, 4] chain, and their records;
- `personal/2026-11-29-rigour-fixes` at 8e88159: outward rounding and the branch certificate in Statement A, the
  junction jumps in the end sliver, with their controls; no published number changed;
- `personal/2026-11-29-preprint-v2` at d96fc99: the paper, after its final non-author read.

Two kinds of conflict came up. `docs/JOURNAL.md` was resolved as the union of both sides' entries, and
`paper/README.md` was taken from v2. One file was edited after the merges: `paper/make_figure_data.py` now reads its
logs from this tree instead of from git, and its output is byte-identical to the committed figure data.

**Not included:** the spin-0.6 interval certificates on (4, 30/7) (branch `personal/2026-11-29-base2-fix`). That
work is unfinished, and preprint version 2 does not use it.

## Environments
- Counts and Statement A: Python 3.14.5, mpmath 1.3.0, sympy 1.14.0, numpy 2.4.6.
- End sliver: the same Python, plus scipy 1.18.0.
- Segment certificates and the [3, 4] inputs: Python 3.13 with python-flint 0.9.0 (Arb).
- See `ENVIRONMENT/` and `paper/REFEREE_GUIDE.md` for the commands, expected outputs and run times.
