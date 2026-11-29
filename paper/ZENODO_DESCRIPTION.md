# Zenodo record, version 1.1 (corrections; a new version of concept DOI 10.5281/zenodo.24623410; version 1 is 10.5281/zenodo.24623411)

- **Resource type:** Publication / Preprint
- **Title:** Twisted Kerr-mass vacuum fields: non-integrability of the axial geodesic flow. Numerical results, with
  computer-assisted certificates near Kerr and over part of the twist range (AI-assisted)
- **Creator:** Pal, Sumit (Independent researcher; ORCID 0009-0000-9541-2793)
- **Publication date:** at publication
- **Version:** 1.1 (corrections; version 1 was "draft 1", 2026-11-28)
- **Language:** English
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0), as version 1
- **Files:**
  - `main.pdf` (the preprint, previewed on the page);
  - `SUMMARY.pdf` (one-page plain summary);
  - `REFEREE_GUIDE.md`, `README.md`, `RELEASE_NOTES_v1.1.md`, `SHA256SUMS.txt`;
  - the LaTeX source `main.tex`, `SUMMARY.tex`, the figure data `fig_bounds_*.dat` and `make_figure_data.py`.
  - The record has few files, with no ZIP, so the preview works. The code lives in the software record below.

## Description (sections as they will appear)

**Version 1.1 corrects version 1 and makes no new claim.** The corrections are listed at the end of the preprint
(§8) and in `RELEASE_NOTES_v1.1.md`. In particular, version 1's summary said every certified number was recomputed
by a second, independent program; that was false (it holds for the segment certificates only).

**Result.** For a one-parameter family of stationary axisymmetric vacuum fields that keep Kerr's mass profile on the
symmetry axis and deform only the twist (k = 0 is Kerr; the range with real axis data is 0 ≤ k ≤ 30/7), we find the
following. The first-order normal variational equation along the L_z = 0 timelike geodesic on the lower symmetry
axis has a Zariski-dense monodromy group in SL(2, C) for every real k in (0, 30/7], at energy E = 0.8 and spins
a ∈ {0.3, 0.6, 0.8, 0.9} (M = 1), except at a = 0.3 on (30/7 − 1e−12, 30/7 − 7.37e−15], which neither the counts nor
the end-sliver certificate covers. By the Morales–Ramis theorem this rules out, at this numerical grade, any functionally independent
first integral beyond H, p_t and p_φ that is in involution with them and meromorphic near the complexified orbit.

**Grades.**
- **Numerical over the whole range** (except the stretch above): 50-digit argument-principle counts.
- **Computer-assisted next to Kerr,** relative to a stated chain of applicability results, for 0 < |k| ≤ ε_a, with
  ε_a = 2.79e−3, 1.92e−3, 8.39e−4, 1.06e−4 (mpmath interval arithmetic with floating-point glue; subject to one open rigour
  item).
- **Certified in interval arithmetic** at the end sliver near k = 30/7, including k = 30/7 (mpmath interval
  arithmetic seeded by a floating-point solution; subject to one open rigour item).
- **Certified by computer-assisted interval arithmetic (Arb)** for every real k in [1/640, 3] at a = 0.6 (with the
  above, all of 0 < k ≤ 3) and in [1/320, 3] at a = 0.3.

**Method.**
- Monodromy of the axis variational equation around two loops, with
  F = tr[M1, M0] − 2, tr M0, tr M1 and the finite-group traces as tests.
- Argument-principle counts over complex twist rectangles.
- Near Kerr: a closed-form k² coefficient and a certified remainder bound.
- Over segments: Chebyshev interpolation of Arb node values, with a proved bound on a Bernstein ellipse.

**Verification.**
- Every node value of every certified segment was recomputed by an independent 50-digit implementation. (This covers
  the segment certificates only; the near-Kerr and end-sliver certificates have no second implementation.)
- Must-fail controls (a planted zero, a held-out node, a shrunken bound, a planted precondition) behaved as required.
- Certified verdicts reran byte-identically, and one certificate was reproduced on a second machine.
- Predictions were fixed before each run and committed, with hits and misses reported.
- Independent checks were made by separate AI sessions, as described below.

**Limits.**
- Four spins and one energy.
- Only integrals meromorphic near the complexified orbit are excluded.
- Nothing off the axis is checked, and these are not black holes.
- Part of the applicability chain is our own unrefereed proof, which covers the Ernst potentials; the step to the
  full metric near the axis is a stated hypothesis.
- Two open rigour items, to be fixed in version 2: float rounding (and a float-tracked branch) in the near-Kerr
  certificate, and an unenclosed vertex hand-off in the end-sliver certificate.
- The twist range [3, 30/7 − δ0] is numerical only, except at a = 0.3 on (30/7 − 1e−12, 30/7 − 7.37e−15], which is
  covered by neither the counts nor a certificate.
- No external expert has reviewed this work.

**AI assistance.**
- This work was carried out with AI assistance: Claude (Anthropic) for code, analysis and drafting, and Gemini
  (Google) for hostile referee reads.
- The independent checks were done by separate AI sessions, not by human peer review.
- The author chose the questions, directed and reviewed the work, and takes full responsibility for the content.

## Keywords
Kerr metric; Carter constant; integrability; Morales–Ramis theory; differential Galois theory; monodromy;
stationary axisymmetric vacuum; Ernst equation; computer-assisted proof; interval arithmetic; geodesics;
AI-assisted research

## Related identifiers
| relation | identifier | what |
|---|---|---|
| isSupplementedBy | 10.5281/zenodo.24593416 (DOI) | Ansatz Machine v1.2.0: software, data and logs |
| isSupplementedBy | https://github.com/sumit7194/ansatz-machine (URL) | repository; the segment-certificate logs are on branch `personal/2026-11-26-route1-check` |
| cites | 10.1103/PhysRev.174.1559 | Carter 1968 |
| cites | 10.1103/PhysRevLett.11.237 | Kerr 1963 |
| cites | 10.1103/PhysRev.167.1175 | Ernst 1968 |
| cites | 10.1007/978-3-0348-8718-2 | Morales-Ruiz 1999 (book) |
| cites | 10.4310/MAA.2001.v8.n1.a3 | Morales-Ruiz and Ramis 2001 |
| cites | 10.1016/j.ansens.2007.09.002 | Morales-Ruiz, Ramis and Simó 2007 |
| cites | 10.1016/S0747-7171(86)80010-4 | Kovacic 1986 |
| cites | 10.1103/PhysRevD.88.064003 | Maciejewski, Przybylska and Stachowiak 2013 |
| cites | 10.1007/s10714-023-03170-z | Destounis and Kokkotas 2023 |
| cites | arXiv:2607.27129 | Ramond 2026 |
| cites | 10.1093/mnras/stu715 | Markakis 2014 |
| cites | 10.1103/PhysRevD.77.024035 | Gair, Li and Mandel 2008 |
| cites | 10.1103/PhysRevD.81.124005 | Lukes-Gerakopoulos, Apostolatos and Contopoulos 2010 |
| cites | 10.1088/0264-9381/9/11/013 | Manko and Novikov 1992 |
| cites | arXiv:0806.0016 | Chruściel and Costa 2008 |
| cites | 10.1137/130932132 | Trefethen and Weideman 2014 |
| cites | 10.1137/1.9781611975949 | Trefethen, ATAP (2019) |
| cites | 10.1109/TC.2017.2690633 | Johansson, Arb (2017) |

Every DOI above was resolved at Crossref, and the arXiv identifiers at the arXiv API, on 2026-11-28. Titles, venues
and years match the reference list.
