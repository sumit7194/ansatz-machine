# Preprint version 4 (December 2026): a correction to versions 2 and 3

Version 3: doi:10.5281/zenodo.24784707. Version 2: doi:10.5281/zenodo.24659299.

## What was wrong (versions 2 and 3)
Theorem 1's last interval, the end sliver (30/7 − δ_a, 30/7], uses loops in a half-plane. Appendix H said that this half-plane contains a
piece of the physical lower axis, and Appendix C repeated it. It does not: the twist continued straight in the half-plane is a different branch
from the physical one, which is continued round all its singular points. So on the end sliver, at all four spins, neither the statement on the
differential Galois group (over the meromorphic functions on the complexified orbit) nor the step to "no additional integral" was proved as printed.
Versions 1 and 1.1 do not contain the false sentence: they say only that the loops lie in a disc free of the twist's singularities, and they do not spell out
the domain on which the Morales–Ramis theorem is applied. It was found on 4 December 2026 by an AI session re-examining
the loops' domains, and confirmed by a second AI session that had not seen the finding.

## What changed
1. **The domain (Appendices B, C, H).** A bounded domain that goes round all the singular points of the twist, contains every loop and contains a piece
   of the physical lower axis. Over it both are proved, relative to the same chain of applicability results.
2. **What is excluded on the end sliver is weaker than versions 2 and 3 implied (after Theorem 1, Limits, and the spin 0.6 remark).** The argument
   excludes an integral only if it continues meromorphically along a different surface, which for k < 30/7 goes round a pair of singular points at |z| = a·s_k, with s_k between
   4.8e4 and 1.05e7 at the lower ends of the slivers (|z| from about 4e4 to 3e6) and without bound as k → 30/7; at k = 30/7 the pair is absent. The theorem holds over
   any connected open subdomain that contains the loops and a piece of the lower axis on which the orbit runs. A path that crosses the imaginary axis at most once, inside the
   pair, does not give one (proved in Appendix H).
3. **Smaller corrections.** The tree of Appendix B met the square of Appendix F at spin 0.9 (it is now explicit and avoids it at every spin, with an exact bound). The half-plane is not free of
   the twist's singularities for k < 4 or for complex k, which concerns the numerical counts only. The twist's sign on the lower axis jumps at
   k = 30/7 (the equation sees its square). The domains of Appendix C are now cut off at a large radius, as that appendix requires.

## Not changed
- Every certificate, loop and number; the statement of Theorem 1 and the set K_a; the other pieces of the theorem, whose domains already reach the
  physical lower axis.
- The limits of version 3: the applicability chain (Proposition 2 is our own and not independently checked; Assumption (A) is assumed); four spins and
  one energy; finitely many possible exceptions on [3, 4] ([2, 4] at 0.9); (4, 30/7 − δ_a] numerical only in this paper.

## Where to look
- `data/ext/domain/` in the repository, at commit 48291cc: the argument, the scripts and their output; and dated notes in `data/nve/MRS_SECTION.md`, whose
  sections 1 and 4 had the right domain (up to the tree's crossing at spin 0.9). These are newer than the software archive v1.5.0, whose copy of this paper
  is version 3's text apart from §7. There is no new software release.
- The correction is a hand argument with script checks, read by AI sessions only. No certificate was rerun, and no external expert has reviewed it.
