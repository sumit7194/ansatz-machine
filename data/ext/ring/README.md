# Black ring geodesics: code and records (December 2026)

The paper is in `paper_ring/`. The proofs do not use the numbers here; these are checks.

| file | what |
|---|---|
| `RING_REGISTRATION.md` | the plan, written and committed before the code: metric, orbits, equations by hand, tests, controls, predictions, meaning of each verdict; amendment A1 (after run 1) at its end |
| `derivation_check.py/.out` | symbolic check of the normal variational equations from the metric |
| `ring_test.py` | metric builder, exact Ricci check, nonlinear check (D1), monodromy test, controls, planted errors |
| `run1/` | first run: no verdict (INDETERMINATE); its settings could not meet its accuracy bars, and the loops were composed in a wrong order |
| `run2/` | second run, after amendment A1: PASS, every prediction met |
| `RERUN_REGISTRATION.md`, `ring_rerun.py`, `rerun/` | the same test at fresh parameters fixed beforehand: PASS, 12 of 12 predictions |
| `RING_RESULT.md` | the result note, with its weak points and one dated correction |
| `paper_checks.py/.out` | records of checks stated in the paper that had been made without being kept (the transverse block, the six-dimensional Myers-Perry exponents, the density of loops round -1, x_P and 1 at nine parameter sets); written and run on 4 December 2026 after the checks were first made, so not predictions |
| `theorem_check.py/.out` | exact symbolic check of the exponents and of the inequality behind the theorem, with controls (it also contains Kovacic's degree counts, as a second check) |

**Commit hashes.** The files were first committed on a local branch; here they were copied commit by commit, in order and with their dates, so the hashes named inside the records are the old ones:

| step | hash in the records | hash here |
|---|---|---|
| plan, before code | fe7ae8b | 7039309 |
| code, before run 1 | 48b54a7 | f3c50e9 |
| run 1 and amendment A1, before any change to the code | 7be1fde | 97e9ac8 |
| code with A1, before run 2 | 12b97df | de447ef |
| run 2 and its note | bff78a3 | 87ab3a4 |
| plan of the rerun, before its script | 0a029ca | 8d93953 |
| script of the rerun, before it ran | f8e2237 | 9c13deb |
| rerun and its note | 87631cc | bd7ba45 |

In the records "the Bridge" is the AI session that coordinates this and other projects, and "Neon" is Gemini (Google). `run*/run.out` begin with a line of the launch guard (it carries a local path).
