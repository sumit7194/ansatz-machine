# Common-mode and junction checks near Kerr: registration (2026-12-02; approved by the Bridge; committed BEFORE the code, and before P-b reports)

**Status: registered.** A FAIL of any arm is a hold on the chain (H10). An UNRESOLVED arm is not a pass, and the chain
then waits for the Bridge's word on it. The k plant's NO POWER outcome is stated per spin and per quantity.

**Why det has no formula control.** The equation is v'' = q v with no first-derivative term, so det = 1 for EVERY q
(Abel). det tests the integration only. The formula test is the local traces: q = -(3/16)(G1'/G1 - G2'/G2)^2 gives
exponents 1/4 and 3/4 at each simple zero of G1 and of G2, so one simple loop has eigenvalues +-i, trace 0 and
M^2 = -I. q scaled by (1 + e) shifts that trace by about -4.7 e.

REGISTRATION. Script scripts/nk_common.py, new file, outside the pinned code, nkh8 worktree; certifies nothing; reads committed records only (not P-b). One k per spin, both at a recorded end node, so that a ball exists to compare with:
 - spin 0.9: k = 1/80, ball = S2 (order 140) node 0; loops = the PUBLISHED segment's, floats entry k_c 3/160, R0 1.2639;
 - spin 0.3: k = 1/320, ball = S1 (order 140) node 0; loops = the published entry k_c 3/640, R0 1.1492.
Engine: nk_gate's LauD and Walker at T2 and T3, singular points and extras walked from Kerr at the actual k, read-back checks as in the gate. Licence per evaluation: 100 |T3 - T2| <= the node's smallest half-width, else UNRESOLVED (no reading).
 Arms (FAIL of any is a hold, H10):
 J. JUNCTION: T3's F, tr M0, tr M1 with the published loops lie inside the recorded ball, zero tolerance, exact containment.
 D. DEFORMED LASSO: the same with a lasso redrawn at this k by capsule_lasso with the clearance radius multiplied by 0.6 and 40 points per cap; same containment.
 B. MOVED BASE: circle and lasso both based at R0 + 0.02, after checking in the run that no singular point or extra lies between the two circles; same containment.
 W. WINDING at the actual k, from the walked points: the circle holds every extra and no outer point; the lasso, in J, D and B, is (1, 0, 1, 0) about r+, r-, p+, p- and 0 about each extra.
 I. INTEGRATION: |det M0 - 1| and |det M1 - 1| at T3 <= the node's smallest half-width / 100 (the licence's own factor; the bare numbers are also printed).
 L. LOCAL: a based simple loop about r+ alone and about p+ alone (winding checked, 1 about one point, 0 about the rest): |trace| and |M^2 + I| entries <= the node's smallest half-width / 100.
 Controls, each must FAIL its arm while the unplanted twin passes:
 - wrong lasso: a lasso around r+ and p- (winding checked (1, 0, 0, 1)), at T3: outside the recorded ball (J's comparison). The single-point loop of L is a second one.
 - k plant: J's T3 evaluation at k + 1e-6, against the same ball: at least one quantity must leave it. Expected from measured values: at 0.3 (half-widths 1e-33 and 1e-29) every quantity; at 0.9 tr M1 (half-width 4e-13, shift about 2e-7) and, marginally, F (4e-10 against 1e-10). If it does not fire I say so and J reads NO POWER.
 - integration: Taylor order 12 at T3: |det - 1| exceeds arm I's limit.
 - wrong q: q scaled by (1 + 1e-6): arm L's trace exceeds its limit.
 - winding: the planted lasso fails arm W as a (1, 0, 1, 0) loop.
 Readings: J, D, B, W, I, L all pass with every evaluation resolved and every control as stated = "at one k per spin, the node value does not depend on the lasso or the base, the published loops and the new node agree, the integration is sound to 1% of the ball, and q has the exponents it should at r+ and p+". It does NOT test the rest of q, c0 beyond what the walked points and the trace use, other k, r- and p-, or anything between nodes. At 0.9 the balls are loose (half-widths about 1e-13 for the traces, 1e-10 for F), so it is a weaker test there; the bare numbers are reported too. Power limit: the second program's own formulas are shared with the first, so J, D and B cannot see a wrong common formula; L sees a wrong coefficient of the double pole, W a wrong geometry.
 Cost: about 3 (T2 + T3) pairs plus the local loops and controls per spin: about 30 min at 0.9, 13 min at 0.3, 1 core, niced gate and guarded launch. It does not depend on P-b and may run before P-b reports.
 Order within: 0.3 first (cheap).

**Environment:** the Mac; PY314 (`.venv`, mpmath) for the engine.
