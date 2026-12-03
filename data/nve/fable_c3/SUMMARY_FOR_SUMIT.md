# For Sumit, morning of 2026-12-03: the near-Kerr gap is closed by a new method (one page)

## In one paragraph
The theorem had a gap at spin 9/10: between Statement A's radius (ε_0.9, paper Table 1) and k = 1/80, F ≠ 0 had to be
shown by brute force (interval segment certificates, about 71 core-hours still to run). There was a smaller gap of the
same kind at spin 3/10. Overnight both gaps were closed by a different route: an analytic bound, made rigorous in
interval arithmetic, that certifies F ≠ 0 (and the two trace conditions) for **every complex k with 0 < |k| ≤ 1/80 at
spin 9/10**, and 0 < |k| ≤ 1/320 at spin 3/10. The run took about 40 minutes on one core. Nothing public has moved.

## How
1. **The mathematics, from Fable 5.2** (your personal session, 2026-12-02, answering our brief):
   - a closed formula for the k³ coefficient of F;
   - a way to "tame" the lasso, by following the moving singular points with an affine change of variable;
   - an explicit order-4 remainder bound.
2. **Our blind grade** (no Fable code trusted):
   - Its c3 formula agrees with our 50-digit engine to about 21 digits at five spins, and both drop-a-term controls
     fail by more than 100%.
   - Its bound lies above the engine's true remainder at every point tested.
   - A cold, independent read of the bound (arranged by the Bridge) found no failing step and five conditions the text
     leaves unstated; all five were made requirements.
3. **Our interval certificate:**
   - The plan was approved before any code, plus one amendment made on measurement: exact k-expansion to 8th order.
   - Every number in the certificate is a ball (Arb).
   - The code was tested end to end at a spin that was not a target before the real run.

## The controls (all behaved)
- **A spin with a true zero of F inside** (227/250, zero at |k| ≈ 1.63e-4): the certificate refuses 1/80 and certifies
  only to 1.44e-4. It stops just short of the real zero.
- **Planted errors are refused by the check meant to catch each one:** a twist with no k³ term, a sign flip, a shifted
  loop and a branch flip.
- **Revert tests (at spin 3/5; corrected 2026-12-03):** with its check switched off, the sign flip and the shifted loop
  pass, so that check does the work. The branch flip is still refused (by the overlap checks), and the larger shift is
  refused earlier (by the box test). The first version of this line said every plant passes; that was wrong.
- **The certified bound against the truth:** it lies above the engine's true remainder by a factor of 2,500–3,000 at
  9/10.
- **The earlier brute-force segment P-b agrees.** It finished at 03:41, CERTIFIED on [1/10240, 1/5120], which lies
  inside the new range, by an independent method.

## One recorded exception
Under the plan's letter, one tightness check is an ALARM (K6, literal). A certified constant came out 0.02% below its
floating-point reference. The cause is that the two were computed on slightly different, equivalent loops. On the same
loop the certified value does bound it (1.008×). The Bridge accepted this as a tightness issue, not a soundness one,
and the record states both.

## A defect found by the independent code read, and its fix
- **The finding:** an independent, non-author read of the certificate code (arranged by the Bridge) found ONE defect,
  and no other.
- **The defect:** two small tail terms (the order-8 tails of σ and σ_A) used the norm of the Kerr basis in the wrong
  scaling. They were too small by a factor of about 1.1 at spin 9/10 and 1.01 at 3/10.
- **Effect:** it does not change either verdict. At the targets these tails are at most 1e-6 of the budget. The
  reader's hand recomputation moves the margin at the largest reported radius only slightly: 9/10 from about 1 + 3.2e-2 to
  1.027, 3/10 from 1.197 to 1.186.
- **The fix:** done, with a test that fails on the old line. The reader's other points are also done: the homotopy
  check now runs at every reported radius, the revert switch is recorded in every record, and the docstring is fixed.
- **The rerun:** the whole registered sequence was rerun on the fixed code, controls first. Both runs stay in the
  record; the corrected one is the reading. **Result: the same reading.**
  - 9/10 is certified to 1/80 (margin 3.52) and 3/10 to 1/320 (margin 1950).
  - All controls behave as before.
  - The margins at the largest radii are 1.027 and 1.186, exactly as the reader predicted.

## What remains before anything public
- The independent code read: done (one defect, fixed, above).
- The field-expert checklist (done/open).
- Your decisions, below.

## The Bridge's ruling on the chain (2026-12-03, about 05:15)
- **The brute-force chain is NOT launched.** The 9/10 and 3/10 gaps are closed by the corrected k³ certificate, read as
  registered (R1 at both spins). Its code was read independently, and its one defect was fixed and rerun.
- P-b's segment agrees, by an independent method.
- **The chain stays on file as an option, not a plan.** If you want a second, brute-force confirmation of either gap
  before anything public, it can be run then (about 71 core-hours for both).
- The held-out check H8 on P-b has finished as registered: PASS on both arms, every control as stated.

## The decisions asked of you
1. **Coverage:** should the theorem (paper Table 1 and the claim) adopt this certificate for spin 9/10 on
   0 < |k| ≤ 1/80 and spin 3/10 on 0 < |k| ≤ 1/320? Before or after the optional brute-force confirmation above?
2. **Credit**, wording proposed in CERT_PLAN §1: "The k³ coefficient formula, the affine-shift taming of the lasso and
   the order-4 remainder bound used here are due to Fable 5.2 (an Anthropic model)… checked blind against the 50-digit
   monodromy engine… The interval certificate is this project's implementation." Keep, change or drop?
3. **Release:** whether and when this goes into a preprint revision and a software release.

**Records:** branch personal/2026-12-02-nk-h8.
- Plan: b7836d3, 0d70c57.
- Grade: 0f87cc7.
- Code: c1ca9cf; corrected at a76a0ab.
- Runs: 750c801 (first), 9866eb5 (corrected: the reading).
- Summary of the result: data/nve/fable_c3/CERT_RESULT.md.

## Added 2026-12-03, 14:00
- **Your decisions are in** (coverage yes; credit by model family; release prepared, not published), and the draft
  follows them.
- **A second defect, in cross-checks only:** one conversion was not rounded outward. Fixed, with a test that fails on the
  old line, and the whole sequence rerun (run3). Every record is identical to run2 except for timings.

## Added 2026-12-03, evening
- **run5 is the reading.** Same results: 9/10 to 1/80 (margin 3.52), 3/10 to 1/320 (margin 1950). Three more reads of the text and code found
  nothing wrong, and gaps in rigour, checks and wording. All are closed; no verdict changed.
- **Where to be most careful:** the order-4 bound rests on its proof (by hand, AI reads only). The controls could not see an error of a
  factor of 300 in it. The paper says so.
- **Still yours:** the version number (v1.5.0 proposed), whether spin 0.6 on [4, 30/7] goes into the theorem, outside readers, and publishing.
