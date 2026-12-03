# Zenodo record, version 4 (a new version of concept DOI 10.5281/zenodo.24623410; for upload on the go)

- **Resource type:** Publication / Preprint
- **Title:** Twisted Kerr-mass vacuum fields: non-integrability of geodesics along the symmetry axis. A computer-assisted proof
  for most of the twist range (finitely many possible exceptions), numerical on the rest (AI-assisted)
- **Creator:** Pal, Sumit (Independent researcher; ORCID 0009-0000-9541-2793)
- **Publication date:** at publication
- **Version:** 4 (new version of the same record; version 3 was 2026-12-03, doi:10.5281/zenodo.24784707)
- **Language:** English
- **Notes (disclosure):** Correction to versions 2 and 3. The copy of the paper archived in Ansatz Machine v1.5.0 (doi:10.5281/zenodo.24784223, `paper/main.pdf`) is version 3's
  text apart from §7; this PDF differs from it in the passages named after the abstract (`RELEASE_NOTES_v4.md`). The scripts of the correction are in
  `data/ext/domain` of the repository, not in that archive.
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0), as version 1
- **Files:**
  - `main.pdf` (the preprint, previewed on the page);
  - `SUMMARY.pdf` (one-page plain summary);
  - `REFEREE_GUIDE.md`, `README.md`, `SHA256SUMS.txt`;
  - the LaTeX source `main.tex` with its nine appendices `appendix_A.tex` … `appendix_I.tex` (main.tex \input's
    them), `SUMMARY.tex`, the figure data `fig_bounds_{3_10,3_5,4_5,9_10}.dat` and `make_figure_data.py`;
  - `checks/nve_derivation_check.py` (Appendix A's independent check; on Zenodo it appears as
    `nve_derivation_check.py`);
  - `checks/c3_algebra_check.py` and `checks/flint_series_check.py` (Appendix I's exact checks);
  - `RELEASE_NOTES_v4.md`, `RELEASE_NOTES_v3.md` and `RELEASE_NOTES_v2.md`;
  - `EXPERT_CHECKLIST.md` is internal and is NOT uploaded.
  - The record has few files, with no ZIP, so the preview works. The code lives in the software record below.

## Description (sections as they will appear)

**Correction to versions 2 and 3.** Versions 2 and 3 contain an error in the proof of one piece of the theorem, the end sliver (30/7 − δ_a, 30/7] at all four
spins. They said that the half-plane used there contains a piece of the physical lower axis; it does not, because the twist there is a different branch.
So on that piece neither the statement on the differential Galois group (over the meromorphic functions on the complexified orbit) nor the step to "no additional
integral" was proved as printed. Version 4 uses a bounded domain that goes round all the singular points of the twist, and proves both there relative to the same chain, over a
different surface. The exclusion on that interval is weaker than versions 2 and 3 implied: this argument excludes an integral only if it continues meromorphically along a surface that
reaches |z| of about 4e4 to 3e6 at the lower ends of the slivers, without bound as k → 30/7 from below. Every certificate (none was rerun), loop and number, and the set K_a, are unchanged.
Versions 1 and 1.1 do not contain the false sentence, and do not spell out the domain. The error was found by an AI session and confirmed by a second AI session that had not seen the finding.

**Result.** For a one-parameter family of stationary axisymmetric vacuum fields that keep Kerr's mass profile on the
symmetry axis and deform only the twist (k = 0 is Kerr; the axis data are real exactly for 0 ≤ k ≤ 30/7), at energy
E = 0.8 and spins a ∈ {0.3, 0.6, 0.8, 0.9} (M = 1), we prove, by a computer-assisted argument and relative to a stated
chain of applicability results, the following. For every real k in a set K_a, the ρ-equation (the L_z = 0 block of
the transverse variational equation along the L_z = 0 timelike geodesic on the lower symmetry axis) has differential
Galois group with identity component SL(2, C); the full first variational equation then has a non-abelian identity
component, and by the Morales–Ramis theorem the geodesic flow has no additional functionally independent first
integral, in involution with H, p_t and p_φ, meromorphic near the complexified orbit. K_a contains all of (0, 3] at
spins 0.3, 0.6 and 0.8; all of (0, 2] at spin 0.9; every k in [3, 4] ([2, 4] at a = 0.9) except possibly finitely many; and the end sliver (30/7 − δ_a, 30/7]. The
rest of (0, 30/7] is outside the theorem: numerical only, except that at spin 0.6 every real k in [4, 30/7] is covered by interval certificates
published in the software releases v1.4.0 and v1.4.1, which the theorem does not use; and at
a = 0.3 the stretch (30/7 − 1e−12, 30/7 − 7.37e−15] is covered by neither. The chain includes our own proof that
the off-axis metric exists near the orbit (Proposition 2, not yet independently checked) and the assumption that an
asymptotically flat solution with these axis data exists. The proofs are in the paper's appendices.

**Grades.**
- **Computer-assisted next to Kerr,** relative to the chain, for 0 < |k| ≤ ε_a, with ε_a = 2.79e−3, 1.92e−3, 8.39e−4,
  1.06e−4 (outward rounding throughout, the branch certified at every vertex and pinned).
- **Computer-assisted, at small k:** 0 < |k| ≤ 1/320 at spin 0.3 and 0 < |k| ≤ 1/80 at spin 0.9, by an order-4 remainder bound (new in
  version 3; its proof is by hand, read by AI sessions only).
- **Certified by computer-assisted interval arithmetic** for every real k in [1/320, 3], [1/640, 3], [1/1280, 3] and
  [1/80, 2] at a = 0.3, 0.6, 0.8, 0.9.
- **Computer-assisted, by analyticity in k:** every k in [3, 4] ([2, 4] at a = 0.9) except possibly finitely many.
  The analyticity hypothesis is certified by box covers; the lemmas are proofs by hand, not machine-checked.
- **Certified in interval arithmetic** at the end sliver near k = 30/7, including k = 30/7 (every junction jump of
  the interpolant enclosed).
- **Numerical only** (50-digit argument-principle counts): (4, 30/7 − δ_a] in this paper (at spin 0.6, see the software releases v1.4.0 and v1.4.1), and the finite exceptional sets; at a = 0.3, (30/7 − 1e−12, 30/7 − 7.37e−15] is not covered at all.

**Method.**
- Monodromy of the axis variational equation around two loops, with
  F = tr[M1, M0] − 2, tr M0, tr M1 and the finite-group traces as tests.
- Argument-principle counts over complex twist rectangles.
- Near Kerr: a closed-form k² coefficient and a certified remainder bound; at spins 0.3 and 0.9 also the k³ coefficient and an
  order-4 bound, with the lasso compared with Kerr at an affinely moved point.
- Over segments: Chebyshev interpolation of Arb node values, with a proved bound on a Bernstein ellipse.
- On [3, 4]: the monodromies continued in k as one holomorphic family over a chain of k-intervals (certified box
  covers of the loops and their homotopies), anchored by one certified segment, so the test functions have only
  isolated zeros.

**Verification.**
- Every node value of every certified segment was recomputed by an independent 50-digit implementation.
- Must-fail controls (a planted zero, a held-out node, a shrunken bound, a planted precondition) behaved as required.
- On [3, 4], four must-fail controls per spin (a singular point on a loop, a word through a branch point, a conjugated
  gluing, a k past the enclosure limit) each refused through its named guard.
- Certified verdicts reran byte-identically, and one certificate was reproduced on a second machine.
- The [3, 4] argument had two further hostile reads by AI sessions; both returned minor revisions, now made.
- Predictions were fixed before each run and committed, with hits and misses reported.
- Independent checks were made by separate AI sessions, as described below.
- The order-4 certificate: its must-fail controls (planted errors) were refused as intended; one tightness control raised its alarm in every run,
  for a recorded reason. The record is in the software release.

**Limits.**
- Four spins and one energy.
- Only integrals meromorphic near the complexified orbit are excluded; non-integrability is not chaos. On the end sliver that surface is continued round all the
  singular points of the twist (the outermost pair is at |z| = a·s_k, with s_k between 4.8e4 and 1.05e7 at the slivers' lower ends, unbounded as k → 30/7): the argument excludes an integral there only if it continues meromorphically along a surface that reaches that far.
- Nothing off the axis is checked, and these are not black holes.
- Part of the applicability chain is our own unrefereed proof (Proposition 2).
- The lemmas on [3, 4] are proofs by hand, read by AI sessions, not machine-checked; the exceptional sets are finite
  but not shown to be empty.
- (4, 30/7 − δ_a] is numerical only in this paper. At spin 0.6, interval certificates for every real k in [4, 30/7] (the same conditions, the
  same chain) are published in the software releases v1.4.0 and v1.4.1. They are separate from the theorem, which has not been extended to them, and the
  possible finitely many exceptions on [3, 4] remain.
- The order-4 bound rests on its proof (by hand) and on reads by AI sessions: an error of a factor of 300 in it would not be visible to its
  controls, and it has one implementation.
- No external expert has reviewed this work.

**AI assistance.**
- This work was carried out with AI assistance: Claude (Anthropic) for derivations, code, analysis and drafting, and Gemini
  (Google) for hostile referee reads of the version 2 argument (not of the new Appendix I).
- AI outputs were treated as unverified until checked: by interval-arithmetic certificates with must-fail controls, exact symbolic
  checks, sources read at source and, where one exists, an independent 50-digit implementation. Where a piece has no second
  implementation (the order-4 bound among them), the paper says so.
- The readers are AI systems, so their reads are not independent verification. No external expert has reviewed this
  work.
- The author takes full responsibility for the content.

**References.** The paper's reference list (in `main.pdf`) is given as related identifiers below: "cites" for the
papers, "references" for the software, each resolved at source.

## Keywords
Kerr metric; Carter constant; integrability; Morales–Ramis theory; differential Galois theory; monodromy;
stationary axisymmetric vacuum; Ernst equation; computer-assisted proof; interval arithmetic; geodesics;
AI-assisted research

## Related identifiers
| relation | identifier | what |
|---|---|---|
| isSupplementedBy | 10.5281/zenodo.24784223 (DOI) | Ansatz Machine v1.5.0: the code, certificates, logs and records, in one tree (its copy of the paper is version 3's text apart from §7) |
| isSupplementedBy | 10.5281/zenodo.24658556 (DOI) | Ansatz Machine v1.3.0: the archive of version 2 |
| isSupplementedBy | https://github.com/sumit7194/ansatz-machine/tree/v1.5.0 (URL) | repository at tag v1.5.0 |
| cites | 10.5281/zenodo.24678955 | Ansatz Machine v1.4.0 (spin 0.6 certificates) |
| cites | 10.5281/zenodo.24705100 | Ansatz Machine v1.4.1 (spin 0.6 certificates, last stretch) |
| cites | 10.1103/PhysRev.174.1559 | Carter 1968 |
| cites | 10.1103/PhysRevLett.11.237 | Kerr 1963 |
| cites | 10.1103/PhysRev.167.1175 | Ernst 1968 |
| cites | 10.1007/978-3-0348-8718-2 | Morales-Ruiz 1999 (book) |
| cites | 10.4310/MAA.2001.v8.n1.a3 | Morales-Ruiz and Ramis 2001 |
| cites | 10.1016/j.ansens.2007.09.002 | Morales-Ruiz, Ramis and Simó 2007 |
| cites | 10.5802/afst.1042 | Audin 2003 |
| cites | 10.1016/S0747-7171(86)80010-4 | Kovacic 1986 |
| cites | 10.1103/PhysRevD.88.064003 | Maciejewski, Przybylska and Stachowiak 2013 |
| cites | 10.1103/PhysRevD.88.108501 | Lukes-Gerakopoulos 2013, the Comment on it (arXiv:1310.1097) |
| cites | 10.1063/1.5133490 | Georgiev 2019 (arXiv:1906.07379) |
| cites | arXiv:1303.4904 | Salnikov 2013 |
| cites | 10.1007/s10883-014-9213-z | Salnikov 2014 (arXiv:1208.6252) |
| cites | 10.1016/j.cnsns.2025.109408 | Ishige and Takayasu 2026 |
| cites | 10.1016/j.jsc.2006.03.007 | van der Hoeven 2007 |
| cites | arXiv:1607.01967 | Mezzarobba 2016 |
| cites | 10.1145/3476446.3535503 | Chyzak, Goyer and Mezzarobba 2022 (arXiv:2205.08991) |
| cites | 10.1103/PhysRevD.78.102002 | Brink 2008 |
| cites | 10.1103/PhysRevD.85.124057 | Kruglikov and Matveev 2012 |
| cites | 10.1103/PhysRevD.86.044013 | Lukes-Gerakopoulos 2012 (arXiv:1206.0660) |
| cites | 10.1007/s10714-023-03170-z | Destounis and Kokkotas 2023 |
| cites | arXiv:2607.27129 | Ramond 2026 |
| cites | 10.1093/mnras/stu715 | Markakis 2014 |
| cites | 10.1103/PhysRevD.77.024035 | Gair, Li and Mandel 2008 |
| cites | 10.1103/PhysRevD.81.124005 | Lukes-Gerakopoulos, Apostolatos and Contopoulos 2010 |
| cites | 10.1088/0264-9381/9/11/013 | Manko and Novikov 1992 |
| cites | 10.1088/0264-9381/12/8/019 | Meinel and Neugebauer 1995 |
| cites | 10.1088/0264-9381/24/9/004 | Bäckdahl 2007 |
| cites | 10.1016/0022-0396(76)90028-0 | Baouendi and Goulaouic 1976 (not read; see the reference list) |
| cites | 10.1098/rspa.1981.0095 | Beig and Simon 1981 |
| cites | arXiv:0806.0016 | Chruściel and Costa 2008 |
| cites | 10.1137/130932132 | Trefethen and Weideman 2014 |
| cites | 10.1137/1.9781611975949 | Trefethen, ATAP (2019) |
| cites | 10.1109/TC.2017.2690633 | Johansson, Arb (2017) |
| references | 10.7717/peerj-cs.103 | SymPy (Meurer et al. 2017), version 1.14.0 |
| references | http://mpmath.org/ (URL) | mpmath 1.3.0 (the mpmath development team, 2023) |
| references | 10.1038/s41586-020-2649-2 | NumPy (Harris et al. 2020), version 2.4.6 |
| references | 10.1038/s41592-019-0686-2 | SciPy (Virtanen et al. 2020), version 1.18.0 |
| references | https://flintlib.org (URL) | FLINT 3.6.0 (the FLINT team, 2026), through python-flint 0.9.0 |
| cites | 10.1007/978-3-540-78862-1 | Hairer, Nørsett and Wanner 1993 (the DOP853 method) |

Every DOI above was resolved at Crossref, and the arXiv identifiers at the arXiv API, on 2026-11-28; Brink 2008, Kruglikov–Matveev 2012 and Lukes-Gerakopoulos 2012 (new in version 2)
at Crossref and the arXiv API on 2026-11-29; Audin 2003
(new in version 2) on 2026-11-29. Titles, venues and years match the reference list. Meinel–Neugebauer 1995, Bäckdahl 2007 and Beig–Simon 1981 (in the reference list, added here as identifiers) and the software and method entries (SymPy, NumPy, SciPy, Hairer–Nørsett–Wanner) were resolved at Crossref on 2026-11-29, and mpmath and FLINT in the forms their own sites request (mpmath.org, flintlib.org/citation.html), checked the same day.

Every DOI in this table was resolved again at Crossref, the arXiv identifiers at the arXiv API, the Zenodo DOIs at doi.org and the software sites, on
2026-12-03. The eight entries new in version 3 were looked up at Crossref or the arXiv API that day and read at source (passages or abstracts; see the referee guide).
