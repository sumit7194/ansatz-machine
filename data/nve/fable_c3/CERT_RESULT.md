# The k³ certificate near Kerr: the registered runs' results (2026-12-03)

## THE READING: run3, after CERT_PLAN Amendment A2 (outward `iv_to_acb`)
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

## What is still open
- An independent, non-author read of the certificate code, started by the Bridge.
- The field-expert checklist.
- Sumit's decision on the theorem's coverage and on the credit line (CERT_PLAN §1).
- The chain is held, not cancelled, until the code read is back.
