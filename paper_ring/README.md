# Preprint bundle: geodesics of the neutral black ring (version 1)

| file | what it is |
|---|---|
| `main.pdf` | the preprint (8 pages): statements, proofs, limits and checks, AI assistance, references |
| `SUMMARY.pdf` | one page in plain language, including what it does not say |
| `REFEREE_GUIDE.md` | for each claim: where it is proved, or the command, expected output and run time |
| `main.tex`, `SUMMARY.tex` | LaTeX sources (build: `tectonic main.tex`) |
| `ring_test.py` (with `_nve_monodromy.py`, which it imports), `ring_rerun.py`, `paper_checks.py/.out`, `theorem_check.py/.out`, `derivation_check.py/.out`, `RING_REGISTRATION.md`, `RERUN_REGISTRATION.md`, `RING_RESULT.md` | the code, the plans made before the runs, and the result note: copies of `data/ext/ring` at commit 4214198 of the repository (https://github.com/sumit7194/ansatz-machine), which also has the outputs of the three runs (their `run.out` files begin with a line that carries a local path; the records are unedited) |
| `SHA256SUMS.txt` | checksums of the files. In the repository: `SHA256SUMS.txt` (paths from `paper_ring/`) and `SHA256SUMS_ZENODO.txt` (flat names); on Zenodo the latter is uploaded as `SHA256SUMS.txt` |

**Author:** Sumit Pal (independent researcher, ORCID 0009-0000-9541-2793). CC BY 4.0.
**AI-assisted:** see section 8 of `main.pdf`. No human expert has reviewed this work.

**Glossary for the plans and records:** "the Bridge" is the AI session that coordinates this and other projects; "Neon" is Gemini (Google); "the fleet gate" is a script that starts a job only when the machine has free processor time; "RESULTS 158" is section 158 of `RESULTS.md` in the repository (an earlier
test of the same method on four-dimensional metrics, whose four cases serve as controls here); "run 1", "run 2" and "rerun" are the three numerical runs; O1, O2, O3 are the orbits (plane y = -1 with p_phi = 0; with p_phi not 0; plane x = 1). Commit hashes inside the records are from a local branch; `data/ext/ring/README.md` maps them to the published ones.
