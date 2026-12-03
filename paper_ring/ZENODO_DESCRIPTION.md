# Zenodo record (new)

- **Resource type:** Publication / Preprint
- **Title:** Geodesics of the neutral black ring: no complete set of meromorphic integrals in involution near a complexified orbit (AI-assisted)
- **Creator:** Pal, Sumit (Independent researcher; ORCID 0009-0000-9541-2793)
- **Publication date:** at publication
- **Version:** 1
- **Language:** English
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Notes:** AI-assisted; not externally reviewed. The code and records are in this record and in the repository (data/ext/ring at commit 4214198); they are not in the software archive Ansatz Machine v1.5.0.

## Description (sections as they will appear)

**Result.** For timelike geodesics of the neutral, singly spinning black ring of Emparan and Reall, for all parameters 0 < ν ≤ λ < 1 (static ring included, balance not used) and every real energy, we prove that the geodesic flow has no five functionally independent first integrals that are in involution and meromorphic near a complexified orbit. The orbit runs through
the hole of the ring in the fixed plane of ∂_ψ, with zero angular momenta (at low energies only its complexified curve exists). It follows that every Killing tensor of any rank whose components in (t, x, y, φ, ψ) are rational functions of x and y is a polynomial in the metric and the three Killing vectors: there is no irreducible one of this form.

**Method.** The normal variational equation along the orbit is a Fuchsian equation which, in the generic case, has six singular points of exponent difference exactly 1/2. Its monodromy group is Zariski-dense in SL(2, C) by an elementary degree bound (which goes back to Kovacic), for all parameters and energies, whatever the accessory coefficients. The Morales–Ramis theorem (Morales-Ruiz and Ramis 2001,
Theorem 7) is applied in the ten-dimensional phase space, on the abelian cover of the orbit on which the time is single-valued.

**Limits.**
- An excluded integral must be meromorphic near the complexified orbit, continued all the way round spatial infinity and round points outside the physical range, and come back unchanged; and the five must be in involution. So the question that Igata, Ishihara and Yoshino called open in 2015 is answered only in that class. At generic energies a neighbourhood of the physical segment alone gives no first-order obstruction. Integrals that are only smooth or real-analytic on the exterior are not excluded.
- Killing tensors: components rational in x and y only. A square root that branches along the plane itself is not covered.
- Nothing is said about chaos, null orbits, other planes, or doubly spinning or charged rings.
- The search for earlier work was not exhaustive (theses and non-arXiv journals only weakly). We claim no priority for the method, and no novelty for the group lemma.

**Checks.**
- The equation and all exponents were derived by AI on paper and rederived by exact computer algebra from the metric; the metric is Ricci-flat exactly at rational points; planted errors were refused.
- Numerical monodromy (50 and 70 digits), with predictions fixed and committed before each run, agrees at every parameter set, including a repeat at fresh parameters (12 of 12). The first run ended without a verdict, for two recorded faults, which were fixed after its numbers had been seen (no accuracy bar was changed); the repeat at fresh parameters was planned for that reason. These numbers are evidence only; the proofs do not use them.
- A separate AI session recomputed the equation and the group with its own code (not archived).

**AI assistance.**
- This work was carried out with AI assistance: Claude (Anthropic) for derivations, code, checks, literature search and drafting, and in separate sessions for reading and an independent recomputation; Gemini (Google) for an independent derivation of the equation and for hostile reads of the drafts.
- AI outputs were treated as unverified until checked: by exact symbolic computation, controls that must fail, predictions fixed before the runs, and reading the cited sources (some in full in the parts used, some only in abstract; Carter's and Kovacic's papers were not read).
- The readers are AI systems, so their reads are not independent verification. No human expert has reviewed this work. The author takes full responsibility for the content.

## Keywords
black ring; Emparan-Reall metric; geodesics; integrability; Morales–Ramis theory; differential Galois theory; monodromy; Killing tensor; hidden symmetry; five-dimensional black holes; AI-assisted research

## Related identifiers
| relation | identifier | what |
|---|---|---|
| isSupplementedBy | https://github.com/sumit7194/ansatz-machine/tree/421419871935a0d3a790d97fd6e09e04e18d640f/data/ext/ring (URL) | the code and records |
| cites | 10.1103/PhysRev.174.1559 | Carter 1968 |
| cites | 10.1103/PhysRevLett.98.061102 | Page, Kubizňák, Vasudevan and Krtouš 2007 |
| cites | 10.1103/PhysRevLett.88.101101 | Emparan and Reall 2002 |
| cites | 10.1088/0264-9381/23/20/R01 | Emparan and Reall 2006 |
| cites | 10.1103/PhysRevD.78.064039 | Hoskisson 2008 |
| cites | 10.1088/0264-9381/26/8/085016 | Durkee 2009 |
| cites | 10.1103/PhysRevD.92.124037 | Chervonyi 2015 |
| cites | 10.1103/PhysRevD.86.104002 | Grunau et al. 2012 |
| cites | 10.1103/PhysRevD.83.047501 | Igata, Ishihara and Takamori 2011 |
| cites | 10.1103/PhysRevD.91.084042 | Igata, Ishihara and Yoshino 2015 |
| cites | 10.1103/PhysRevD.102.044019 | Igata 2020 |
| cites | 10.1088/0264-9381/32/5/055002 | Houri and Yasui 2015 |
| cites | 10.4310/MAA.2001.v8.n1.a3 | Morales-Ruiz and Ramis 2001 |
| cites | 10.1103/PhysRevD.88.064003 | Maciejewski, Przybylska and Stachowiak 2013 |
| cites | 10.1016/S0747-7171(86)80010-4 | Kovacic 1986 (not read; through Abbasi) |
| cites | arXiv:2211.00804 | Abbasi 2022 |
| cites | 10.2307/121044 | Gallo, Kapovich and Marden 2000 |
| cites | 10.1016/j.crma.2010.10.024 | Ayoul and Zung 2010 |
| references | 10.7717/peerj-cs.103 | SymPy (Meurer et al. 2017), version 1.14.0 |
| references | http://mpmath.org/ (URL) | mpmath 1.3.0 |
