# Held-out check on P-b (H8): registration (2026-12-02; approved by the Bridge with changes, arm C dropped; committed BEFORE the code and before P-b reports)

**Status: registered.** Runs after P-b reports, green or not. A FAIL of arm A or B is H8, a hold on the chain. This
script certifies nothing, and the pinned code (c0bf2a0) is not touched. P-b's records are read only after P-b reports,
from a committed copy, in a worktree of its own.

**What runs.** `scripts/nk_heldout.py` evaluates the second program (`nk_gate`'s own engine steps and read-back checks,
at T2 and T3) at the 11 points of the segment that the gate does not read: the three held-out t = -5/8, 1/8, 3/4 (real
k) and the 8 ellipse points at the proof's rho (complex k). k is taken from each recorded ball, not recomputed. A
must-work check on B1's committed records (spin 3/5, [1, 1.1], the same 11 points) runs FIRST: the P-b check is void
unless every B1 reading and control is as stated.

**Arm A, VALUE.** T3's F, tr M0 and tr M1 lie inside the ball program's recorded ball, zero tolerance, with the gate's
own exact containment, at all 11 points. Licensed per point by 100 |T3 - T2| <= the smallest half-width of that record's
balls (the gate's rule); otherwise the point is UNRESOLVED: no reading, reported, not a pass. A read-back mismatch
stops the run.

**Arm B, BOUND ON THE ELLIPSE.** |T3| <= the proved M at every ellipse point, for F/k^2 (F divided by k^2 as the
certificate does), tr M0 and tr M1. M is the verdict file's (rounded up to 4 digits).

**Must-fail controls (each must FAIL, and its twin must pass), on the run's own values:**
- value plant: at t = 1/8, T3's F and then tr M1 set to ball centre + 1.5 half-widths (real part): flagged by A. At 0.5
  half-widths: not flagged.
- point plant: T3 at t = 1/8 compared with the t = 3/4 record: flagged by A. With its own record: not.
- M plant: M shrunk by 100 for tr M0 and tr M1, and by 1.5 for tr M0: flagged by B. Unshrunk: not. A shrink that does
  not fire makes the whole arm read **NO POWER**, not PASS (a quantity with slack above the shrink is named). F is exempt; its slack is printed.

**What each arm can see (measured on non-P-b records, stated so that a pass is not over-read).**
- Arm A compares values, so its power is the recorded ball half-width, for F and for both traces, at real and complex
  points alike (B1: about 2e-30 for F, 1e-33 for the traces; P-b's F is expected near 2e-16 from P-a).
- Arm B has power for the traces: the proved M exceeds the sampled maximum by 1.0-1.1 times (tr M0) and 2-13 times
  (tr M1). For F/k^2 the proved M exceeds the sampled maximum by about 1e5 (B1), 5.8e9 (S2) and 6.9e10 (S1), so for F
  arm B sees only an M that is too small by that factor. That is slack, not a test.
- Nothing here tests the F/k^2 interpolation bound: at order 140 the true error at the held-out points is at most
  1.3e-28 against a proved 2.2e-3 (B1), and at most 2.3e-22 against 2.8e-4 (S1). The shrink factor that the held-out
  points could still pass is printed in one line of the record (bound / recorded upper distance), and carries no reading.

**Reading of a pass:** "the second program agrees with P-b at 11 points it was not built on, and M holds at the ellipse
points for both traces." It does NOT test the F/k^2 bound or anything between the points. A FAIL: H8, reported at once.
UNRESOLVED points or a NO POWER arm: reported as such, not a pass and not a hold.

**Cost.** 11 points at about 6.5 min (T2 + T3 at 0.9, the table's estimate) = about 1.2 core-hours; B1's check first. 1 core,
niced gate and guarded launch. No change to any pinned file, no release.

**Environment:** the Mac; PY314 (`.venv`, mpmath) for the engine.
