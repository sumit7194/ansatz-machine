# Referee guide: claim, where it is proved, what can be run

For `main.pdf`, version 1. Commands from the root of https://github.com/sumit7194/ansatz-machine (commit 4214198 or later); Python 3.14.5 with sympy 1.14.0 and mpmath 1.3.0 (`ENVIRONMENT/requirements-lock.txt`). Run times on one laptop core.
Nothing numerical enters a proof.

| claim | proved in the paper | can be run | expected output | time |
|---|---|---|---|---|
| the metric is Ricci-flat | cited (Emparan and Reall 2006) | inside `ring_test.py` (exact, at rational points) | `Ricci-flat ...` OK; the planted error refused | seconds |
| the normal variational equation (6) | section 3, by AI on paper | `python data/ext/ring/derivation_check.py` | five OK, exponents listed (`derivation_check.out`) | seconds |
| the same, against the nonlinear equations | (not used) | inside `ring_test.py` (D1) | relative difference below 1e-12; the planted error refused | seconds |
| exponents, items (i)-(viii), and inequality (7) in all eight cases | sections 3 and 4, by AI on paper | `python data/ext/ring/theorem_check.py` | all OK, controls OK, `VERDICT PASS` (`theorem_check.out`) | seconds |
| density of the monodromy group (Lemmas 2 and 3) | section 4 | `python data/ext/ring/ring_test.py out.json` | O1, O2 `SL2`; O3 `ABELIAN`; `VERDICT PASS` (`run2/`) | about 9 min |
| the same at fresh parameters | (not used) | `python data/ext/ring/ring_rerun.py out.json` | 12 of 12 predictions, `VERDICT PASS` (`rerun/`) | about 8 min |
| the transverse block (Omega, kappa, b, m); remark (b); loops round -1, x_P, 1 | section 3; not proved; not proved | `python data/ext/ring/paper_checks.py` | all OK, `VERDICT PASS` (`paper_checks.out`) | about 1 min |
| Theorem 1 | section 5 (Morales-Ruiz and Ramis 2001, Theorem 7) | nothing to run | | read |
| Corollaries 1 and 2 | section 5 | nothing to run | | read |

From the flat bundle, `ring_test.py` and `paper_checks.py` need `_nve_monodromy.py` beside them (included); `paper_checks.py` also needs the folders `run2/` and `rerun/` of the repository.

What to attack first: Lemma 1 (holomorphy on the axis); the exponents at x = -1 and at infinity; the use of Theorem 7 on the infinite cover; the fibre argument in Corollary 2.
Not proved, stated as such: the density of loops round -1, x_P and 1 alone (section 6); remark (b)'s exponents (one parameter set).
