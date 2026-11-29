# Preprint version 2 (29 November 2026): what changed since version 1.1

Version 1.1 (bf30d3e, tag preprint-v1.1; doi:10.5281/zenodo.24646332, under concept DOI 10.5281/zenodo.24623410) corrected version 1 and made no new claim. Version 2
adds a **computer-assisted theorem** over most of the twist range (Theorem 1), relative to a stated applicability
chain, and contains its proof (Appendices A–H). It was rewritten after two hostile reads of an earlier v2 draft
(ba5b0be), which found the core mathematics sound where they checked it but the paper not self-contained.

## New
1. **Theorem 1** names the object exactly: the ρ-equation (the L_z = 0 block of the transverse variational equation)
   has Galois identity component SL(2, C) over the meromorphic functions on the complexified Γ0, for every k in K_a;
   the full first variational equation then has a non-abelian identity component (Lemma C.1, the full-block lemma);
   Morales–Ramis 2001 then excludes an additional functionally independent first integral, in involution,
   meromorphic near the complexified orbit. K_a and everything it does not cover are named in the statement.
2. **The proofs are in the paper:**
   - A: the derivation of equation (2) from the geodesic Hamiltonian, re-derived independently and checked by
     `paper/checks/nve_derivation_check.py` (36/36 PASS, including a Kerr control and two sabotage controls);
   - B: Proposition 2 (our majorant proof for the Ernst potentials; not yet independently checked) and a **new**
     Lemma B.2 (ω, γ = O(ρ²) and holomorphic in ρ²; the metric and H_E holomorphic in regular coordinates);
   - C: the reduction by t, the full transverse block, Lemma C (covering and gauge), and "the complexified Γ0"
     defined per piece;
   - D: e₋ = 1/e₊ under an explicitly stated Assumption (A), and the k → 0⁺ real-axis caveat;
   - E: Statement A (c2, the ε bound, the closed lift near k = 0);
   - F: [3, 4] by analyticity in k in full, with Lemma L restricted to the axis-aligned square used (a reader's
     counterexample shows the general-convex form is false);
   - G: the segment certificates (why the words are genuine monodromies, node balls, the θ-tiling);
   - H: the end sliver and k = 30/7.
3. **Segment certificates at spins 0.8 and 0.9**, and the [3, 4] argument at all four spins (as in the earlier
   draft).
4. **Literature:** the Zipoy–Voorhees line (Brink 2008; Kruglikov–Matveev 2012; Lukes-Gerakopoulos 2012, PRD 86
   044013, arXiv:1206.0660; Maciejewski–Przybylska–Stachowiak 2013).

## Changed
- Title: "non-integrability of geodesics along the symmetry axis" (the earlier "axial geodesic flow" was ambiguous).
- Morales–Ruiz–Ramis 2001, Theorem 5, is cited for the covering step without the earlier "secondhand" caveat (read
  at source by a reader of the earlier draft: pp. 51–52, proved as Theorem 13 in Appendix B there).
- Process material (predictions fixed before the data, AI reads, corrections) is in its own section (§8), out of the
  proof sections; AI reads are stated as sharing common-mode risks with the AI that wrote the code, not as
  verification.
- AI disclosure names the models (§9).
- All ten corrections of version 1.1 are carried over.
- After the final non-author read (an AI read, of 08ef78a: minor fixes): §2 now says the end-sliver loops are three loops
  in the open half-plane Re z > 0 (no disc); Appendix C's meaning of "the complexified Γ₀" points to its four loop
  domains (the half-plane one had been omitted); file paths and DOIs that ran into the margin now break.
- The two rigour items that version 1.1 named as open are closed (§5; registration, code f367b95 and results 8e88159 on
  `personal/2026-11-29-rigour-fixes`): Statement A's certifier rounds outward throughout and certifies its branch (vertex test, pin at the
  base point); the end sliver encloses every junction jump. No number changed: ε_a rose by about 3e-7 relative and is
  unchanged as tabulated, δ_a is unchanged to eight digits; all six new controls behave as required.

## Not changed
- Statement A's ε_a, the segment certificates, the end-sliver δ_a and the numerical counts.
- No external expert has reviewed this work.

## Open
- (4, 30/7 − δ_a] at spin 0.6 by interval certificates is running; not part of version 2.
- One archive holding the paper, code and certificates (Ansatz Machine v1.3.0) is to be released with this version.
