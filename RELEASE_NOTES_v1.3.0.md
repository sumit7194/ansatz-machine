# Ansatz Machine v1.3.0: release notes (2026-11-29; DRAFT until approved)

**Status: changed in kind.** v1.3.0 is the archive of preprint version 2 (`paper/main.pdf`), which states a
computer-assisted theorem. Relative to a stated chain of applicability results, the theorem covers most of the twist
range at four spins. The rest of the range is still numerical. The theorem, its hypotheses and its grades are in the
paper. `ARCHIVE_INDEX.md` maps each piece to its code and certificates, and `paper/REFEREE_GUIDE.md` gives the
commands, expected outputs and run times. The older claim texts in this tree (`data/nve/CLAIM_FAMILY_II.md`, claim
v3.1; `ONLY_KERR.md`) are kept as written. Where they differ from the paper, the paper governs.

## What changed since v1.2.0 (tag v1.2.0, 2026-11-27)
1. **The paper.** Preprint version 2, with its proofs in Appendices A–H. It was read by non-author AI readers, and
   the final read asked for minor fixes, which are made. No external expert has reviewed it. Appendix A's variational
   equation was re-derived independently; `paper/checks/nve_derivation_check.py` checks 36 identities.
2. **Segment certificates** (Arb interval arithmetic), merged in from `personal/2026-11-26-route1-check` at d0cab6c.
   Every real k is covered on [1/320, 3], [1/640, 3], [1/1280, 3] and [1/80, 2] at spins 0.3, 0.6, 0.8 and 0.9.
   Each production comes with predictions fixed before it ran (`PROD_SEAL*.md`), result records
   (`PROD_<spin>_RESULT.md`) and engine gates.
3. **[3, 4] by analyticity in k.** Its analyticity inputs are certified by box covers at all four spins
   (`C2_AN_*_RESULT.md`). Its lemmas are proofs by hand (Appendix F) and are not machine-checked.
4. **Two rigour fixes**, merged in from `personal/2026-11-29-rigour-fixes` at 8e88159.
   - Statement A's certifier now rounds outward throughout and certifies the branch of √(ND) along its lasso (a
     vertex test at every shared vertex, and a pin at the base point).
   - The end-sliver certificates now enclose every junction jump of their piecewise interpolant.
   - All six new controls behave as required.
   - **No published number changed.** ε_a rose by about 3e-7 relative and is unchanged as tabulated; δ_a is
     unchanged to eight digits. See `data/nve/rigour/RIGOUR_FIXES_RESULT.md`.
5. **One tree.** The paper's records were spread over three branches; here they are in one tree.
   `paper/make_figure_data.py` now reads its logs from the tree rather than from git, and its output is unchanged.
6. **One shipped data file, pinned.** `verify.sh` battery KT4 reads `data/kt_double_z_r3_d6_n1.pkl`, a
   checkpoint that `.gitignore` excludes, so a fresh tree lacked it and KT4 failed there. The file now ships in this
   tree, and KT4 checks its SHA-256 before loading it: 383578f6a994fd4b65bbbaa8d9d24cd61f8ff4dc97a5d4f08d619cecd951bc8c
   (MD5 4132e874b4b04a22d224b0abd4e70309).
   - Provenance: written 2026-09-03 21:08 by `scripts/_kt_double.py` (code at 24ccd5b, "checkpoint each zeta level")
     during the rank-3 sGB run of RESULTS §131 (result commit e637064). It is the level-1 zeta checkpoint.
   - It is loaded with the restricted unpickler of `scripts/_kt_ckcompare.py`.
   - Regenerating it means re-running that expansion, which took hours in September, so `verify.sh` does not do it.
   - A scan of every battery's data reads, following its local imports, found no other required input that a fresh
     tree lacks (`tools/scan_ignored_inputs.py`; output `data/v130_ignored_inputs_scan.txt`).
7. **`verify.sh` keeps each run's battery logs in its own directory** (`mktemp -d`). Before, every run wrote
   `/tmp/cm_verify_<n>.log`, so two runs at once (two checkouts or two sessions) overwrote each other's logs. Verdicts
   come from exit codes and were not affected, but a printed "tail of log" could belong to the other run.
   Must-fail control for item 6: `tools/kt4_pin_mustfail.sh` makes KT4 read a copy of the pinned file with one byte
   flipped, and requires exit 2.

## Not changed
- The numerical result over (0, 30/7] (50-digit counts) and its files.
- Statement A's ε_a as tabulated: 2.79e−3, 1.92e−3, 8.39e−4 and 1.06e−4.
- The end-sliver δ_a.

## Not included
- The spin-0.6 interval certificates on (4, 30/7) (`personal/2026-11-29-base2-fix`). They are unfinished, preprint
  version 2 does not use them, and they are planned for a later version.

## Limits (from the paper, §6)
- One energy (E = 0.8) and four spins.
- Only integrals meromorphic near the complexified orbit are excluded.
- The chain includes the author's own unrefereed Proposition 2 and Assumption (A).
- These are not black holes, and non-integrability is not chaos.
- AI-assisted (paper §9).
