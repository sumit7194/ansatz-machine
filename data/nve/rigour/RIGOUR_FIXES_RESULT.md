# Rigour fixes 1 and 2: result (2026-11-29)

Registration: `data/nve/RIGOUR_FIXES_REGISTRATION.md` (4e90052, Amendment 1 dfc4736, record of implementation in this
commit). Code: 99961f4 + f367b95 (print-only), pushed before this write-up. Harness: `job.sh` (pause-only guard),
`controls.sh`, `spin_lane.sh`, all here.

**Environment:** Mac (Darwin 27.2.0, 10 cores, shared with other jobs at load ~7), Python 3.14 venv
(`conjecture_machine/.venv`), mpmath 1.3.0, scipy 1.18.0; one core per lane, nice 15; no pauses logged.

## Controls (run 2, f367b95): all six exact
| control | required | got |
|---|---|---|
| EPS_REFUSE=1 (3/5) | rc 0, "NO r" | rc 0, "NO r" |
| EPS_PLANT=branch | rc 6, vertex test | rc 6, refused at vertex 515 |
| EPS_PLANT=branch0 | rc 6, pin at b | rc 6, "not pinned to sqND" |
| EPS_PLANT=inward | rc 7, disjoint from independent recomputation | rc 7 |
| jump6 (0.6, E = 0.8, l1) | rho up by >= 1e-6 - 1e-12 | +1.0000072e-6, PASS |
| jump15 | eta < 0.1 refusal | refused, eta = 0.1619 |

Run 1 (99961f4): REFUSE and inward crashed at a print (`float()` of an interval sum) after the lasso, winding and
branch checks; logs in `ctl_run1_99961f4/`. Fixed in f367b95 (print only).

## Fix 1: Statement A, epsilon_a (`data/nve/eps/eps_<spin>_r2.out/.json`)
| spin | before (published run) | after (fix 1) | relative change | 3 s.f., rounded down |
|---|---|---|---|---|
| 3/10 | 2.799955e-3 | 2.799956e-3 | +3.2e-7 | 2.79e-3 (unchanged) |
| 3/5 | 1.925557e-3 | 1.925558e-3 | +3.2e-7 | 1.92e-3 (unchanged) |
| 4/5 | 8.398961e-4 | 8.398964e-4 | +3.1e-7 | 8.39e-4 (unchanged) |
| 9/10 | 1.063034e-4 | 1.063035e-4 | +3.0e-7 | 1.06e-4 (unchanged) |

Each epsilon_a grew slightly (the x1.0000001 inflations are gone); none shrank, so the epsilon stop rule cannot fire.
The branch certificate (vertex test at every shared vertex, pin at b) passed on every lasso at every spin. Winding
enclosures in iv: [1, 1] about r+ and p+, |w| < 6e-39 about r- and p-, at all four spins. Run time 128-149 s
(before: 79-87 s), under 3x.

## Fix 2: end sliver, delta_a (`t48b_*/out_*_r2.txt`)
| spin, E | delta0 before | delta0 after | largest junction jump beta | sum of beta (worst loop) | rho_total (worst loop) |
|---|---|---|---|---|---|
| 3/10, 0.8 | 7.3719242e-15 | 7.3719242e-15 | 1.7e-15 | 1.7e-15 | 6.4e-8 |
| 3/5, 0.8 | 1.3728776e-11 | 1.3728776e-11 | 2.5e-14 | 1.0e-13 | 4.5e-5 |
| 3/5, 1.5 | 1.9037176e-9 | 1.9037176e-9 | 1.7e-13 | 4.4e-13 | 1.0e-3 |
| 4/5, 0.8 | 2.407646e-10 | 2.407646e-10 | 2.3e-14 | 6.6e-14 | 4.0e-5 |
| 9/10, 0.8 | 3.6346594e-10 | 3.6346594e-10 | 3.6e-14 | 7.1e-14 | 4.5e-5 |

Columns 4-6 are over the certified (non-Kerr) loops; on the Kerr-control loops the largest jump is 1.1e-13. The jumps are 7 to 9 orders below rho_total, so delta0 is unchanged in every printed digit. The Kerr and wrong-tail
controls behave as before at every spin (Kerr enclosure contains 0 and is below the endpoint lower bound; the wrong
tail shrinks delta0 by 1e7 to 1e9). delta_a stays above 1e-12 at 3/5, 4/5, 9/10 (13.7x, 241x, 363x), so no stretch
reopens; at 3/10 delta0 is unchanged, so the uncovered stretch there is unchanged.

## Predictions (registered) against outcome
- epsilon_a unchanged at 3 s.f.: 85%. **Held** (all four).
- Branch certificate passes everywhere: 90%. **Held.**
- New controls fire, REFUSE still refuses: 95%. **Held** (after the print fix; run 1 crashed, recorded above).
- Run time at most 3x: 80%. **Held** (1.5-1.8x, on a loaded machine).
- Largest jump below 1e-12: 75%. **Held** (largest 1.7e-13, at 3/5, E = 1.5).
- delta_a unchanged as tabulated: 80%. **Held** (unchanged at 8 digits).
- Planted-jump control fires: 95%. **Held.**

**Net:** no published number changes; the two named rigour gaps are closed by the fixes as registered, with the
two departures recorded in the registration.
