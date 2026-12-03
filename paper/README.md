# Preprint bundle, version 3 DRAFT: Twisted Kerr-mass vacuum fields (NOT published)

The files below form the planned Zenodo Publication/Preprint record. The software, data and logs are in the separate
software record of version 2, Ansatz Machine v1.3.0 (doi:10.5281/zenodo.24658556); version 3's record does not exist yet. Repository:
https://github.com/sumit7194/ansatz-machine (tag v1.3.0).

| file | what it is |
|---|---|
| `main.pdf` | the preprint (25 pages): Theorem 1 with its hypotheses, the pieces, arithmetic per piece, limits, reproducibility, process, AI assistance; Appendices A–I with the proofs |
| `checks/nve_derivation_check.py` | the independent symbolic check of Appendix A (36 identities, PASS/FAIL) |
| `checks/c3_algebra_check.py`, `checks/flint_series_check.py` | exact checks behind Appendix I (the algebra of the k² and k³ coefficients; the series library) |
| `SUMMARY.pdf` | one page for non-specialists, including what we do not claim |
| `REFEREE_GUIDE.md` | for each claim and each hypothesis of Theorem 1: the file, the command, the expected output and the run time |
| `RELEASE_NOTES_v3.md`, `RELEASE_NOTES_v2.md` | what changed since version 2, and since version 1.1 |
| `main.tex`, `appendix_A.tex` … `appendix_I.tex`, `SUMMARY.tex` | LaTeX sources (main.tex \input's the nine appendices; build: `tectonic -X compile main.tex`) |
| `fig_bounds_{3_10,3_5,4_5,9_10}.dat`, `make_figure_data.py` | Figure 1 data and the script that extracts it from the committed production logs |
| `SHA256SUMS.txt` | checksums of the files in this bundle |

**Status:** version 3 draft, not published. Published: version 2, doi:10.5281/zenodo.24659299 (concept DOI
[10.5281/zenodo.24623410](https://doi.org/10.5281/zenodo.24623410); version 1.1:
[10.5281/zenodo.24646332](https://doi.org/10.5281/zenodo.24646332), 2026-11-29; version 1:
[10.5281/zenodo.24623411](https://doi.org/10.5281/zenodo.24623411), 2026-11-28, CC BY 4.0). `SHA256SUMS.txt` lists the files to be
uploaded. `EXPERT_CHECKLIST.md`, `EXPERT_CHECKLIST_K3.md` and `BLIND_CHECK_RULING_2026-12-03.md` are internal and are not uploaded.
**Author:** Sumit Pal (independent researcher, ORCID 0009-0000-9541-2793).
**AI-assisted:** see §9 of `main.pdf`. No external expert has reviewed this work.
