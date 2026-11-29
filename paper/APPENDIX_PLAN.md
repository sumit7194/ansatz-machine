# v2 rewrite (option (i)): appendices and fixes — working plan (internal; not uploaded)

Source of the reads: Opus (MAJOR REVISION) and Neon (REJECT as journal) on ba5b0be, relayed by the Bridge
2026-11-29; v1.1 corrections (8dd2865) carried over. Certificate branch: personal/2026-11-26-route1-check @ d0cab6c.

| appendix | content | source in the repo | status |
|---|---|---|---|
| A | derivation of (2) from the geodesic Hamiltonian; the full transverse block (L_z term, frame-dragging c(τ)); its Galois group (identity component non-abelian if the ρ-equation's is SL₂) | MRS_SECTION §2, §5b (corrected 2026-11-24); NVE_PREREGISTRATION (a) | derivation: independent sympy re-derivation by a subagent (in progress) |
| B | Proposition 2 (Ernst potentials by majorants) + the ω/γ lemma (analytic in ρ², O(ρ²); H_E analytic in (x, y)); elementary flatness on the outer segments | MRS_SECTION §4, §4b, §5 point 2 | drafted: appendix_B.tex (ω/γ lemma new) |
| C | the reduction by t; Lemma C (covering y² = P, algebraic gauge), with d/dt = ż d/dz and f0⁻ on the lower axis; MR 2001 Thm 5 (read at source by Opus: pp. 51–52, proved as Thm 13, App. B) — drop "secondhand" | MRS_SECTION §1, §6 | drafted: appendix_C.tex (with the full-block lemma) |
| D | e₋ = 1/e₊ for asymptotically flat data, with the assumption stated (F9); the k → 0⁺ real-axis caveat (F11) | MRS_SECTION §5, §5a | drafted: appendix_D.tex |
| E | Statement A: c2 closed form; the ε bound (exact SL₂ identity, Dyson bound); closed lift near k = 0 (|z| ≥ 1.2a, |kφ| < 1/2 on radial rays) | CLAIM_FAMILY_II, C2_ANALYTIC, EPS_EFFECTIVE; _nve_eps_certify.py | drafted: appendix_E.tex |
| F | §4.4 in full: Lemmas L (restricted to the axis-aligned square actually used; Neon's counterexample for general convex S), P, H, Cor F; π₁(W) → π₁(Γ_k) onto (removing f0 = 0) | MRS_SECTION §5f, §5c | drafted: appendix_F.tex |
| G | segment certificates: why the words are genuine monodromies (Laurent-disc precondition, |z| > a/0.9); node balls through the interpolant; θ-tiling; T1 ∉ [−2, 2] via Im T1 ≠ 0 | v2 interp/conditions/precondition (answers to Neon 13) | drafted: appendix_G.tex (F15 explained from PROD_3_5_RESULT.md) |

Other items: F10 (define "complexified Γ0" per piece), F11, F13 (ZV debate, abstracts read at source 2026-11-29 via the arXiv API: Kruglikov–Matveev arXiv:1111.4690,
PRD 85 124057 (2012), no integral polynomial in momenta of degree < 7 for ZV δ = 2; Brink arXiv:0807.1179, PRD 78
102002 (2008), orbit-crossing evidence that SAV geodesics might admit a quartic fourth constant; Lukes-Gerakopoulos:
the reader's arXiv:1311.6281 is 'Adjusting chaotic indicators to curved spacetimes' (no ZV in the abstract) — the ZV
paper is arXiv:1206.0660, 'The non-integrability of the Zipoy-Voorhees metric', PRD 86 044013 (2012); cite that), F15 (36 gate runs for 35
segments at 0.6: one is the pilot's duplicate), title ("axial geodesic flow" ambiguous), AI disclosure (models and
versions; common-mode risk; not a verification pillar), one Zenodo archive with the certificates, the lab-log material
out of the proof section.

Rigour fixes (each: registration addendum + non-author read + Bridge GO before code or runs):
1. Statement A: outward rounding in lb/ub, the float √2 in z2, interval branch tracking; rerun four spins.
2. End sliver: enclose the vertex hand-off; recompute δ0 at four spins.
Stale script headers: only after production (A) finishes.
