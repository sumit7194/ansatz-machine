# Preprint bundle, version 2: Twisted Kerr-mass vacuum fields (NOT yet published)

The files below form the planned Zenodo Publication/Preprint record. The software, data and logs are in the separate
software record, Ansatz Machine v1.2.0 (doi:10.5281/zenodo.24593416), and in the repository
https://github.com/sumit7194/ansatz-machine.

| file | what it is |
|---|---|
| `main.pdf` | the preprint (19 pages): Theorem 1 with its hypotheses, the pieces, arithmetic and open rigour items, limits, reproducibility, process, AI assistance; Appendices A–H with the proofs |
| `checks/nve_derivation_check.py` | the independent symbolic check of Appendix A (36 identities, PASS/FAIL) |
| `SUMMARY.pdf` | one page for non-specialists, including what we do not claim |
| `REFEREE_GUIDE.md` | for each claim and each hypothesis of Theorem 1: the file, the command, the expected output and the run time |
| `RELEASE_NOTES_v2.md` | what changed since version 1 |
| `main.tex`, `SUMMARY.tex` | LaTeX sources (build: `tectonic -X compile main.tex`) |
| `fig_bounds_{3_10,3_5,4_5,9_10}.dat`, `make_figure_data.py` | Figure 1 data and the script that extracts it from the committed production logs |
| `SHA256SUMS.txt` | checksums of the files in this bundle |

**Status:** version 2 (DRAFT for reading), to be a new version of the Zenodo record (concept DOI
[10.5281/zenodo.24623410](https://doi.org/10.5281/zenodo.24623410); version 1.1:
[10.5281/zenodo.24646332](https://doi.org/10.5281/zenodo.24646332), 2026-11-29; version 1:
[10.5281/zenodo.24623411](https://doi.org/10.5281/zenodo.24623411), 2026-11-28, CC BY 4.0). `SHA256SUMS.txt` lists the files to be
uploaded. `EXPERT_CHECKLIST.md` is internal and is not uploaded.
**Author:** Sumit Pal (independent researcher, ORCID 0009-0000-9541-2793).
**AI-assisted:** see §8 of `main.pdf`. No external expert has reviewed this work.
