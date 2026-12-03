# Referee guide: claim → file → expected output → run time

For the preprint `paper/main.pdf`, version 4 (December 2026), a correction to versions 2 and 3 (`RELEASE_NOTES_v4.md`). Paths are relative to the repository root
(https://github.com/sumit7194/ansatz-machine).
- **One tree:** every path below exists in Ansatz Machine v1.5.0 (tag `v1.5.0`, doi:10.5281/zenodo.24784223), except `data/ext/domain/` (§5b), which is newer and is on the repository's main branch. That archive's copy of the paper is version 3's text apart from §7. The marks say where each record was first written, for its history only:
  - `main`: the counts, the end sliver and Statement A (also in the earlier v1.2.0 archive, doi:10.5281/zenodo.24593416);
  - `[branch]`: the segment certificates (§4.3), the analyticity chain (§4.4) and the proofs of §4.4, from
    `personal/2026-11-26-route1-check` at `d0cab6c`; the commits named per row are where each record was first written;
  - `[rigour]`: the rigour fixes of 2026-11-29 (Statement A's outward rounding and branch certificate; the sliver's
    junction jumps), with their reruns of ε_a and δ_a and the controls, from `personal/2026-11-29-rigour-fixes`, code
    at `f367b95`, results at `8e88159`.
- **Environment:**
  - counts and Statement A: Python 3.14.5 with mpmath 1.3.0, sympy 1.14.0 and numpy 2.4.6
    (`ENVIRONMENT/requirements-lock.txt`);
  - route (i): Python 3.13.18 with python-flint 0.9.0, in a separate venv.
- Run times are on one laptop core (Apple M1 or M-series). Every script's docstring repeats its own command.

## 1. The numerical result over (0, 30/7] (Table 2, last rows; §4.1)

| claim | command | expected output | run time |
|---|---|---|---|
| counts on (0, 4.05], spin 0.6 | `.venv/bin/python scripts/_nve_lower_kc_count.py` (resumable; finite-group case `_nve_lower_kc_finite.py`) | `data/nve/gapb.out`, `gapb_verdict.json`: F has Kerr's double zero at 0, and everything else is zero-free | hours |
| counts on [3.95, 30/7 − 10⁻¹²], spin 0.6 | `.venv/bin/python scripts/_nve_lower_hp_count.py` | `data/nve/window.out`, `window_verdict.json`: zero-free | hours |
| endpoint k = 30/7, spin 0.6 | `.venv/bin/python scripts/_nve_lower_k307.py` | `data/nve/k307_A1r2.out`, `k307_A1_verdict.json`: verdict under post-unblinding amendment A1 (`K307_PREREGISTRATION.md`); `k307_A1.out` is the first A1 run, which crashed. The certified grade at k = 30/7 rests on the end sliver (Appendix H) | minutes |
| counts and endpoint at spins 0.3, 0.8, 0.9 | `NVE_SPIN=4/5 .venv/bin/python scripts/_nve_spin_scan.py run` (and 3/10, 9/10) | `data/nve/spin_run_*.out/.json` | up to a few hours per spin |
| end sliver, spin 0.6 (E 0.8 and 1.5) | `data/nve/t48b_fixed/sliver_closure_iv_fixed.py` | `data/nve/t48b_fixed/out_fixed_r2.txt` (with the junction jumps enclosed; `out_fixed.txt` is the run before the fix, same δ0): δ0 = 1.37e−11 (E 0.8), 1.9e−9 (E 1.5) | 3–15 min |
| end sliver, spins 0.8, 0.9 and 0.3 | `T48_GEO=data/nve/t48b_spin/geo_<spin>.json python data/nve/t48b_spin/sliver_spin.py`; `data/nve/t48b_s4/sliver_s4.py` | `data/nve/t48b_spin/out_{4_5,9_10}_r2.txt` (δ0 2.4e−10, 3.6e−10); `data/nve/t48b_s4/out_3_10_r2.txt` (7.37e−15; 7.3719242e−15 in the file); the `out_*.txt` without `_r2` are the runs before the fix, same δ0 | 3–15 min each |
| degenerate cases (post hoc) | `scripts/_nve_spin_locate.py`, `_nve_spin_kstar.py`, `_nve_spin_locateA.py`, `_nve_ac.py` | `data/nve/spin_locate_4_5.out`, `spin_kstar_4_5.out`, `spin_locateA_9_10.out`, `ac_secant.out`, `ac_circle.out` | minutes |

## 2. Statement A (§4.2)

| claim | command | expected output | run time |
|---|---|---|---|
| c2 formula and value | `NVE_SPIN=3/5 .venv/bin/python scripts/_nve_c2_analytic.py` | `data/nve/c2/analytic_3_5.out`: c2 ≈ 0.1935 + 0.0985i, \|c2\| ≈ 0.217 | seconds |
| c2 ≠ 0, interval-certified | `NVE_SPIN=3/5 .venv/bin/python scripts/_nve_c2_certify.py` | `data/nve/c2/certify_3_5.out`: VERDICT c2 != 0 CERTIFIED | about 10 s |
| must-fail control | `NVE_SPIN=3/5 C2_PLANT=holo .venv/bin/python scripts/_nve_c2_certify.py` | `certify_3_5_PLANTED_mustfail.out`: refused | about 10 s |
| ε_a, interval-certified | `NVE_SPIN=3/5 EPS_TAG=_r2 .venv/bin/python scripts/_nve_eps_certify.py` (`[rigour]`) | `data/nve/eps/eps_3_5_r2.out`: VERDICT ... epsilon = r = 1.925558e-03 (tabulated, rounded down: 1.92e−3) | 2–3 min |
| ε_a and sliver controls | `zsh data/nve/rigour/controls.sh` (`[rigour]`) | `data/nve/rigour/logs/controls.log`: ALL CONTROLS EXACT: YES (refusal, branch, pin, inward, two planted jumps) | about 4 min |
| independent checks | `scripts/_nve_c2_sympy_check.py`, `_nve_c2_engine_check.py`, `_nve_eps_office_tailcheck.py`, `_nve_eps_office_polycheck.py` | `data/nve/c2_sympy_check.out`, `c2_engine_check.out`, `eps_office_*.out` | minutes |

The other spins are the same commands with `NVE_SPIN=3/10, 4/5, 9/10` and `EPS_R0` = 1.1492, 1.3382, 1.2639.

## 2b. The order-4 bound at small k, spins 0.9 and 0.3 (§4.2, Appendix I)

Interpreter: Python 3.13 with python-flint 0.9.0 and mpmath 1.3.0. Plan and amendments: `data/nve/fable_c3/CERT_PLAN.md`.
Results: `data/nve/fable_c3/CERT_RESULT.md`. Run the commands from the repository root with that interpreter as `python`, and with no `C3_*`,
`EPS_*` or `C2_*` variable set beyond those shown (the script refuses stray ones).

| claim | command | expected output | run time |
|---|---|---|---|
| spin 0.9, 0 < \|k\| ≤ 1/80 | `NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=run C3_TARGET=1/80 C3_OUT=out_9_10.json python -I -u scripts/_nve_c3_certify.py` | `VERDICT spin 9/10 ... CERTIFIED ...; target 1/80 passed: True`, margin 3.52 (records: `run5/cert_9_10.json/.out`) | about 6 min |
| spin 0.3, 0 < \|k\| ≤ 1/320 | `NVE_SPIN=3/10 C3_R0=1.1492 C3_U0=0.7 C3_MODE=run C3_TARGET=1/320 C3_OUT=out_3_10.json python -I -u scripts/_nve_c3_certify.py` | `target 1/320 passed: True`, margin 1950 (`run5/cert_3_10.json/.out`) | about 4 min |
| the whole sequence, controls first | `zsh tools/c3_cert_lane5.sh` (writes `run5/`; the paths at its top name the interpreters) | `controls all refused as registered`, then `LANE_DONE` (`run5/cert_lane.log`) | about 40 min |
| a true zero inside (must refuse) | `run5/cert_227_250.json`, `run5/zero_227_250.json` | 1/80 refused; certified only to 1.4416e-4, below the zero at 1.6253e-4 | 5 min |
| c2 and c3 algebra, exact | `python -I paper/checks/c3_algebra_check.py` | 5 lines, all PASS (two are controls) | seconds |
| the series library, exact references | `python -I paper/checks/flint_series_check.py` | `ALL PASS` (40 checks) | seconds |
| the tests of the code | `C3_MODE=selftest_npb`, `selftest_ivconv`, `selftest_a3` (each with its `C3_REVERT`); `python -I scripts/c3_selftest_sites.py` | PASS; each revert or mutation FAILS its own test (`run5/selftest_*.out`) | about 2 min |
| what the controls cannot see | Appendix I, last paragraph | an error of 300× in the remainder bound is not visible to them | read |

## 3. Interval certificates over segments (§4.3, Table 3, Figure 1)

| claim | where | expected output | run time |
|---|---|---|---|
| spin 0.3: every real k in [1/320, 3] | `[branch]` `data/nve/route1_check/PROD_3_10_RESULT.md` (b3e7494); log `air_prod_3_10/data/nve/eps/route1_prod_3_10.out` | 34 `CERTIFIED` segments, one `STOP RULE (radius-limited)` at [1/640, 1/320], `REACH ... [1/320, 3]` | 14.1 h |
| spin 0.6: every real k in [1/640, 3] | `[branch]` `data/nve/route1_check/PROD_3_5_RESULT.md` (f7b8e55); log `air_prod_3_5/data/nve/eps/route1_prod_3_5.out` | 35 `CERTIFIED` segments; `batch rerun ... identical True`; `REACH ... [1/640, 3] ... covers the target [eps_a, 3]: True` | 15.9 h |
| spin 0.8: every real k in [1/1280, 3] | `[branch]` `data/nve/route1_check/PROD_4_5_RESULT.md` (c7a3b6b); log `air_prod_4_5/data/nve/eps/route1_prod_4_5.out` | 36 `CERTIFIED` segments; `REACH ... [1/1280, 3] ... covers the target [eps_a, 3]: True` | 36.2 h |
| spin 0.9: every real k in [1/80, 2] | `[branch]` `data/nve/route1_check/PROD_9_10_RESULT.md` (64d24f0); log `air_prod_9_10/data/nve/eps/route1_prod_9_10.out` | 22 `CERTIFIED` segments, one `STOP RULE (radius-limited)` at [1/160, 1/80], `REACH ... [1/80, 2] ... covers the target [eps_a, 2]: False` | 54.5 h |
| the engine gate (independent 50-digit node check) | inside each log above: `ENGINE GATE: n/n node values inside their enclosures` | one per certified segment, every one n/n | minutes per segment |
| predictions fixed before the runs | `[branch]` `PROD_SEAL.md` (0.6 and 0.9), `PROD_SEAL_3_10_4_5.md` (0.3 and 0.8) | compare with the "Against the seal" tables in the result files | n/a |
| rerun a production | `PY313=.venv313/bin/python PY314=.venv/bin/python NVE_SPIN=3/5 R1_R0=1.35 PROD_TOP=3 PROD_EPS=1.92e-3 .venv313/bin/python -I -u scripts/_nve_route1_production.py` (on `[branch]`). 0.3: `NVE_SPIN=3/10 R1_R0=1.1492 PROD_EPS=2.79e-3`; 0.8: `NVE_SPIN=4/5 R1_R0=1.3382 PROD_EPS=8.39e-4`; 0.9: `NVE_SPIN=9/10 R1_R0=1.2639 PROD_TOP=2 PROD_EPS=1.06e-4` | the same log, with byte-identical verdicts | 14–55 h |
| Figure 1 data | `python3 paper/make_figure_data.py` (it reads the four logs above from this tree; no git needed) | `paper/fig_bounds_{3_10,3_5,4_5,9_10}.dat` (34, 35, 36 and 22 segments) | seconds |
| loop validity (circle closes while it encloses all branch points) | `[branch]` `NVE_SPIN=<a> python scripts/_closure_check.py`; record `CLOSURE_STOPC_RESULT.md` (06a256a) | `closure_stopc/closure_*.out`: CLOSES up to k_cross, DOES NOT CLOSE beyond | 74 s per spin |

## 4. [3, 4] by analyticity in k (§4.4, Table 4)

| claim | where | expected output | run time |
|---|---|---|---|
| the lemmas (Appendix F: Lemmas F.1–F.3, Corollary F.4) | the paper's Appendix F, in full; working record `[branch]` `data/nve/MRS_SECTION.md` §5f | hand proofs; read by two hostile readers (verdicts recorded in §5f's status lines) | read |
| the design, its hostile reads and the registered checks | `[branch]` `data/nve/route1_check/C2_ANALYTICITY_DESIGN.md`, `C2_AN_REGISTRATION.md` (addenda C2-AN-1 … C2-AN-5), `C2_AN_READ.md` | the checks (a)–(f) and the controls K1, K1c, K2, K3, fixed before each run | read |
| the chain at spin 0.6 | `[branch]` `NVE_SPIN=3/5 R1_R0=1.35 .venv313/bin/python -I -u scripts/_nve_c2an.py run`; record `C2_AN_RESULT.md`; output `data/nve/route1_check/c2/c2an_chain_3_5.json` | `CHAIN CERTIFIED`: 11 links, 121 cells, 10 gluings, no refinement | about 12 min |
| the chain at 0.3, 0.8, 0.9 | the same with `NVE_SPIN=3/10 R1_R0=1.1492`, `4/5 R1_R0=1.3382`, `9/10 R1_R0=1.2639`; records `C2_AN_3_10_RESULT.md`, `C2_AN_4_5_RESULT.md`, `C2_AN_9_10_RESULT.md`; outputs `c2/c2an_chain_{3_10,4_5,9_10}.json` | `CHAIN CERTIFIED` at each; at 0.9, 21 links with 7 cells of the top link refined (deepest level 2 of 3) | 11–30 min |
| the controls | `scripts/_nve_c2an.py K1|K1c|K2|K3` with the spin's environment; outputs `c2/c2an_control_*.json` | each `REFUSED (as it must, through the named guard)` | about 1 min |
| the anchor's words equal the chain's link 0 | at 0.3, 0.6, 0.8: the production's 59/20 floats entry against `data/nve/eps/route1_floats_an_<spin>.json`'s; at 0.9, the 39/20 entry (`air_prod_9_10/data/nve/eps/route1_floats_prod_9_10.json` against `route1_floats_an_9_10.json`), recorded in `C2_AN_9_10_RESULT.md` | identical, vertex for vertex | seconds |

## 5. Where each hypothesis of Theorem 1 is proved or cited (§3, "The hypotheses")

The paper now contains every proof (Appendices A–I). The repo sources are the working records they came from.

| # | hypothesis | proved in the paper | repo source / check | status |
|---|---|---|---|---|
| 0 | equation (2) is the L_z = 0 block of the first variational equation | Appendix A | `paper/checks/nve_derivation_check.py` (independent re-derivation; 36 identities, PASS/FAIL, ~25 s) | derived independently; symbolic check |
| 1a | Proposition 2: the off-axis Ernst potentials near the orbit | Appendix B, Prop. B.1 | `[branch]` `data/nve/MRS_SECTION.md` §4b (with dated notes of 2026-12-04 on the tree); control `scripts/_nve_prop2_majorant_control.py` | **our own proof, not independently checked** |
| 1b | ω, γ = O(ρ²), holomorphic in ρ²; metric and H_E holomorphic in (x, y) | Appendix B, Lemma B.2 | — | **new, by hand, unread** |
| 1c | e₋ = 1/e₊ on the lower axis | Appendix D, Lemma D.1, under Assumption (A) | `[branch]` `data/nve/MRS_SECTION.md` §5; `scripts/_nve_t51_axis_check.py` | (A) assumed, not established |
| 1d | the reduction by t, the covering and gauge | Appendix C, Lemma C.2 | `[branch]` `MRS_SECTION.md` §1, §6 | Morales-Ruiz–Ramis 2001, Thm 5 |
| 2 | density criterion; the full transverse block | §2, Lemma 2.1; Appendix C, Lemma C.1 | `[branch]` `MRS_SECTION.md` §5b, §5f | proofs by hand |
| 3a | Statement A | Appendix E | `main` `scripts/_nve_c2_certify.py`, `_nve_eps_certify.py`; §2 of this guide | computer-assisted (outward rounding, branch certified; `[rigour]` `data/nve/rigour/RIGOUR_FIXES_RESULT.md`) |
| 3a′ | the order-4 bound at spins 0.9 and 0.3 | Appendix I | §2b of this guide; `data/nve/fable_c3/CERT_RESULT.md` | computer-assisted (Arb); **proof by hand, AI reads only, not machine-checked; one implementation** |
| 3b | the segment certificates | Appendix G | `[branch]` `scripts/_nve_route1_segment_v6.py`, `_nve_route1_production.py`, `_nve_route1_engine_gate.py`; §3 of this guide | computer-assisted (Arb) |
| 3c | the end sliver and k = 30/7 | Appendix H | `[rigour]` `data/nve/t48b_fixed/`, `t48b_spin/`, `t48b_s4/` (`*_r2.txt`) | certified (junction jumps enclosed); **the domain is corrected in version 4** (§5b), by hand |
| 4 | the [3, 4] piece | Appendix F | `[branch]` `scripts/_nve_c2an.py`; §4 of this guide | inputs certified by box covers; lemmas by hand, **not machine-checked** |
| 5 | scope | §6 (Limits) | — | stated limits |

## 5b. The correction of version 4: the end sliver's domain (Appendices B, C, H)

| claim | where | expected output | run time |
|---|---|---|---|
| the half-plane's real piece carries another branch of the twist than the physical lower axis; the squares differ; the loops lie to the right of the tree; the tree avoids the [3, 4] domain at spin 0.9 | `.venv/bin/python data/ext/domain/domain_check_v2.py` (from the repository root) | `data/ext/domain/domain_check_v2.out`: every line OK, `VERDICT PASS` (planted cases refused) | about 20 s |
| the exact bound on the branch points, the turning point, and that a path crossing the imaginary axis once inside the far pair arrives on another branch | `.venv/bin/python data/ext/domain/text_check.py` | `data/ext/domain/text_check.out`: every line OK, `VERDICT PASS` | about 40 s |
| the argument, with verdicts stated before the script, and its corrections | `data/ext/domain/DOMAIN_ARGUMENT.md` | hand argument; read by AI sessions only | read |

**Literature check (F13).** The Zipoy–Voorhees references were read at source (abstracts via the arXiv API, DOIs at
Crossref, 2026-11-29). A reader's suggested arXiv:1311.6281 is "Adjusting chaotic indicators to curved spacetimes",
which does not concern ZV in its abstract; the ZV paper cited is arXiv:1206.0660 (PRD 86, 044013).

## 6. Not in the paper's results (in progress, or out of scope)
- **(4, 30/7 − δ_a] at spin 0.6:** every real k in [4, 30/7] is covered by interval certificates published in the software releases v1.4.0
  (10.5281/zenodo.24678955) and v1.4.1 (10.5281/zenodo.24705100): `data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md`. They are
  not part of Theorem 1, which does not use them.
- **(4, 30/7 − δ_a] at the other spins:** numerical only.

**Literature (version 3).** The papers added to the introduction were read at source on 2026-12-03: Salnikov 2013 and 2014, Ishige and Takayasu 2026,
van der Hoeven 2007, Mezzarobba 2016, Chyzak, Goyer and Mezzarobba 2022, and the Comment on the Zipoy–Voorhees
paper (its arXiv version in full); Georgiev 2019 by its abstract and first page. DOIs were looked up at Crossref. The search
(arXiv, and the citing papers of six) was not exhaustive.
