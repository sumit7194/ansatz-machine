# The k³ certificate near Kerr: the registered runs' results (2026-12-03)

## THE READING: run5, after CERT_PLAN Amendment A4 (the Bridge, 2026-12-03)
**Run:** the full registered sequence at 25bb86c, 15:25 to 16:06, one lane, one core, through the niced gate (limit 8),
controls first, into run5/ (741c2f3).

**Reading: R1 at spin 9/10 and at spin 3/10.**
- 9/10: certified on 0 < |k| ≤ 1/80, (Z1) margin 3.5205370. 3/10: certified on 0 < |k| ≤ 1/320, margin 1950.4739.
- Every control was refused as registered, and no control carries a revert. K2: 1/80 is refused; certified only to
  1.4416e-4, below the zero at 1.6253e-4.
- The winding of L about (r+, r−, p+, p−) is within 1e-15 of (1, 0, 1, 0). Closure ratios are 1 to within 8e-25 (circle)
  and 8e-20 (lasso), and −1 is excluded.
- **K6: ALARM (K6, literal), for the same item only** (ℓ̂1 at 9/10; the cross-loop cause is below). The c2 and c3 balls
  contain the grade's values (computed at 60 digits, stored to 40).
- Tests: selftest_npb, selftest_ivconv and selftest_a3 pass and every revert fails; the call-site tests, 26 of 26; the
  series check, 40 of 40; the algebra check, 5 of 5.

**Against run4, every field of every JSON (`tools/c3_run_compare.py`, `run5/compare_run4.out`):** no value differs. Added
fields only: inputs, versions, and plant, modules and spin in the three NO_R records. The Bridge repeated the comparison.

**History of the runs (all kept).**
| run | code | why it was run | against the run before |
|---|---|---|---|
| first | c1ca9cf | the registered run | |
| run2 | a76a0ab | the code read: a tail in the wrong scaling | margins at the largest radii moved as the reader predicted |
| run3 | cf355c1 | A2: `iv_to_acb` was not outward (checklist D7) | identical apart from timings |
| run4 | b9980ee | A3: two fresh reads of the text and the reused pieces (enclosures outward throughout, inputs pinned, winding, strip and closure checks) | rounding-size moves; the homotopy sup at two grid rows of 3/10 up by 1.9e-9 and 2.9e-9 |
| run5 | 25bb86c | A4: the read of A3's diff (call-site tests, exact verdict strings, records) | no value differs |

**run4's two shifts** were isolated before run4 was accepted (script and output in post_result/, commit d155a66): the 1.0000001 factor on the
homotopy radius. A3 had predicted about 1e-16, which was wrong for that field; A3 carries a dated note.

**Two findings of the new tests about themselves** (A4, before run5):
1. The planted inward cos and sin went uncaught at first: the test process had widened them several times over, because each copy
   of the module hardened an already hardened function. Each copy now starts from mpmath's own functions.
2. One control of the cap-1 series check had no power at one of its three centres (the crude ball is too wide there). It is
   now tested at the other two, and the output says so.
Also before run4: the first verdict line for the two branch plants was vacuous (it looked for a word that the message prefix
always contains). It was found in the smoke test and replaced by each plant's own refusal string.

**What the controls cannot see:** Appendix I, last paragraph. The order-4 bound rests on its proof and on the reads.

---

## run3, after CERT_PLAN Amendment A2 (outward `iv_to_acb`), superseded as the reading by run4 and run5
**What changed:** the field checklist (D7) found that `iv_to_acb` (mpmath.iv to Arb) is not outward. It feeds only the ω
gate and K4's overlaps of X and m. Amendment 592380e, then code cf355c1, then the run.
- **The test:** `selftest_ivconv` PASSES at 9/10 and 3/10, and FAILS under its revert (on ω, I₋, I₀ and one planted
  interval). `selftest_npb` PASSES, and FAILS under its revert, as before.

**The run:** the full registered sequence at cf355c1, 13:10 to 13:50, one lane, one core, through the niced gate (limit
8), controls first, into run3/.

**Reading: R1 at spin 9/10 and at spin 3/10.** Every control was refused as registered, and no control carries a revert.
- 9/10: certified on 0 < |k| ≤ 1/80, (Z1) margin 3.521. 3/10: certified on 0 < |k| ≤ 1/320, margin 1950.47.
- K2: 1/80 is refused; certified only to 1.4416e-4, below the zero at 1.6253e-4.
- **K6: ALARM (K6, literal), again, for the same item only** (ℓ̂1 at 9/10, 0.9998 of the grade float; the cross-loop
  cause is below).

**Against run2, record by record (every JSON):** identical except for the timing fields. The expectation stated in A2
(same verdicts) is now measured: the conversion changed no recorded value and no verdict.

---

## run2 (the first corrected run), superseded as the reading by run3 above
**What changed:**
- The independent, non-author code read (TheBridge fleet/reads/opus_coldread_c3_certificate_code_2026-12-03.md) found
  ONE defect: the order-8 tails of σ and σ_A used ‖Φ_K(b)‖ unscaled where ‖Φ_K(b)T‖ (u0-scaled) is needed. The factor
  is 1.105 at 9/10 and 1.009 at 3/10.
- Fixed at a76a0ab, with `selftest_npb`: it PASSES on the fix and FAILS under its revert (rc 0 and 1, run2/cert_lane.log).
- Also from the read:
  - [CR1] is checked at every reported grid radius;
  - C3_REVERT is recorded in every JSON and refused in a main run;
  - the docstring now gives the strip argument.

**The run:** the whole registered sequence was rerun at a76a0ab (`_nve_c3_certify.py` sha256 7ed4f086…ec62d), 04:23 to
05:07, controls first, into run2/.
- The lane's START line hashes tools/c3_cert_lane.sh (copied from the first lane), not c3_cert_lane2.sh. The latter is
  committed at a76a0ab.

**Controls:** all refused as registered, and no control carries a revert (run2/controls_verdict.json: OK).
- K2: 1/80 is refused; the run certifies only to 1.4416e-4, below the zero at 1.6253e-4.

**Reading: R1 at spin 9/10 and at spin 3/10.**
- 9/10: certified on 0 < |k| ≤ 1/80.
  - The (Z1) margin at the target is 3.521: E_C 2.316e-7, E_L 3.927e-7 (the first run had 3.926e-7).
  - The largest grid radius is 0.022448, with margin 1.0274 (homotopy checked there). The reader predicted about 1.027.
- 3/10: certified on 0 < |k| ≤ 1/320, with margin 1950.47.
  - The largest grid radius is 4.3558e-2, with margin 1.1864 (homotopy checked there). The reader predicted about 1.186.

**K3:**
- 9/10: holds at all four radii (bound/truth 2,479–3,004), with power.
- 3/10: holds at 1/320, 1/100, 1/50 and 1/20; not evaluable at 1/10, 1/5 and 0.28.

**K6: ALARM (K6, literal), again, for the same item.**
- ℓ̂1 at 9/10 is 0.9998 of the grade float, for the same cross-loop cause as below.
- The other items bound their floats.
- Bound inflation is 1.022 (9/10) and 1.0105 (3/10). A1's ε3/t³ = 0.205 against 0.196: PASS.

**Records:** run2/ (this commit). The first run's records and its K6 ALARM line below stay in the record.

---

# The first registered run (c1ca9cf), superseded as the reading by run2, then run3

**Plan:** CERT_PLAN.md (b7836d3) + Amendment A1 (0d70c57). **Code:** `scripts/_nve_c3_certify.py`, sha256
45ff0a28…ed80, at c1ca9cf. **Records:** 750c801 (this directory). **Run:** 03:00 to 03:40, one lane, 1 core, through the
niced gate, controls first; nothing was edited while it ran (`cert_lane.log` holds the HEAD and the script hashes).

## Reading
**R1 at spin 9/10 and at spin 3/10, as registered, with one recorded exception (K6, below).**
- 9/10: (Z1)–(Z3) are certified for every complex k with 0 < |k| ≤ 1/80.
  - The (Z1) margin is 3.52: E_C = 2.32e-7 and E_L = 3.93e-7, against |c2|t² = 2.48e-6.
  - The largest passing radius on the t-grid is 0.02245.
- 3/10: certified on 0 < |k| ≤ 1/320, with (Z1) margin 1950.

## Controls (`controls_verdict.json`: OK)
- K1, the even plant, at 9/10 and 3/10: the c2 and c3 enclosures contain 0; NO r at both.
- K4, s1flip, at 9/10: the Ξ overlap fails; NO r.
- K5, homplant, at 9/10: sup|η| 0.286 > dist 0.149; NO r.
- K5, branchflip, at 9/10: √(ND) does not return round L; NO r.
- K2 at 227/250:
  - The true zero is at |k| = 1.6253e-4 (`zero_227_250.json`).
  - 1/80 is refused. The certificate reaches only r = 1.4416e-4, below the zero.

## K3: the certified bound against the engine's true remainder
- 9/10, at 1/200, 1/80, 1/50 and 0.0236: the bound holds at every radius (bound/truth 2,479–2,980), and bound/1e4
  falls below the truth (power).
- 3/10, at 1/320, 1/100, 1/50 and 1/20: the bound holds at every radius.
- 3/10, at 1/10, 1/5 and 0.28: NOT EVALUABLE, being outside R_S (accepted by the Bridge before the run).

## K6: ALARM (K6, literal)
**K6's literal comparison failed for one item.** At 9/10 the certified ℓ̂1 is 2.63148, below the grade's float value of
2.63198. By the plan's letter, a failed control is an ALARM, and this record says so.

**Post-result diagnosis, accepted by the Bridge as explaining a tightness check, not a soundness one** (K6 tests how
close the certified constants are, not whether they bound):
- The grade's float used a true-arc capsule; the certificate uses the registered capsule polygon (24 chords per cap).
  The two loops are homotopic but different, and ℓ̂1 is a loop-dependent integral.
- The homotopy-invariant matrices agree: X, Y, Ξ, S1 and D⁻¹S1D to 1e-9 or better, and Ξ̂ to 5e-6 (its enclosure width).
- On the same polygon the float ℓ̂1 is 2.61134, which the certified 2.63148 bounds (1.008×). See
  `post_result/k6_l1hat_same_loop.{py,out}`.

The other K6 items:
- the certified bound is 1.022× the float bound at 9/10 (1/80) and 1.010× at 3/10 (1/320);
- ε2, ε3, ε̂2, σ and σ_A are each within 1.00–1.07× their floats;
- A1's tightness check passes: ε3/t³ = 0.205 against 0.196.

## What is still open (2026-12-03, evening)
- The proof of the bound (Appendix I) is by hand: AI reads only, not machine-checked, no human check.
- One interval implementation.
- The release: prepared, on Sumit's word.
