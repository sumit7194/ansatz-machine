#!/usr/bin/env python3
"""Rigour fix 2, must-fail controls (RIGOUR_FIXES_REGISTRATION.md, Amendment 1, item 5), on the spin-0.6 sliver at
E = 0.8 (tol_end = 1e-7), loop l1, exactly as run_zariski_sliver_proof sets it up.

  jump6  : a planted relative jump of 1e-6 at the middle vertex (next edge starts from Phi_left / (1 - 1e-6), so beta
           there is 1e-6) must raise rho_total by at least 1e-6 against the unplanted run of the same loop.
           Allowance, fixed before any run: 1e-12 (the planted run re-solves the later edges from a rescaled start, at
           iv.dps = 14), i.e. PASS iff rho_planted.b - rho_unplanted.b >= 1e-6 - 1e-12.
  jump15 : a planted jump of 0.15 must be refused by the eta < 0.1 test (DefectRefused).
Exit codes: 0 = the control behaved as required; 3 = it did not. Any other exception propagates (a crash is not a pass).
"""
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sliver_fixed", os.path.join(HERE, "sliver_closure_iv_fixed.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
iv, mp = S.iv, S.mp


def setup():
    iv.dps = 14
    mp.mp.dps = 14
    a = iv.mpf('0.6')
    E = iv.mpf('0.8')
    E2 = E * E
    mu2 = iv.mpf('1.0')
    L_max = iv.mpf('1e-4')
    l1, l2, l3 = S.build_loops_for_energy("0.8", is_kerr=False)
    all_pts = l1 + l2 + l3
    x_min = iv.mpf(min(p.real.a for p in all_pts))
    y_max = iv.mpf(max(max(abs(p.imag.a), abs(p.imag.b)) for p in all_pts))
    bnds = S.compute_c0_perturbation_bounds(x_min, y_max, a)
    Sb = S.compute_conditioning_basis(l1, float(a.mid), float(E2.mid), float(mu2.mid), is_kerr=False)
    pert = (bnds["C0"], bnds["C1"], L_max)
    return l1, a, E2, mu2, Sb, pert


def main():
    mode = sys.argv[1]
    t0 = time.time()
    l1, a, E2, mu2, Sb, pert = setup()
    run = lambda plant: S.certify_loop_ve1_iv(l1, a, E2, mu2, Sb, nsub=8, tol_loc=1e-7, is_kerr=False,
                                              pert_params=pert, plant=plant)
    if mode == "jump6":
        rho_u = run(None)[4]
        rho_p = run(1e-6)[4]
        inc = rho_p.b - rho_u.b
        ok = bool(inc >= iv.mpf('1e-6') - iv.mpf('1e-12'))
        print(f"CONTROL jump6: rho unplanted <= {iv.nstr(rho_u.b, 10)}, planted <= {iv.nstr(rho_p.b, 10)}, increase "
              f"{iv.nstr(inc, 10)} (required >= 1e-6 - 1e-12): {'PASS' if ok else 'FAIL'}   [{time.time() - t0:.0f} s]")
        return 0 if ok else 3
    if mode == "jump15":
        try:
            run(0.15)
        except S.DefectRefused as e:
            print(f"CONTROL jump15: refused as required ({e})   [{time.time() - t0:.0f} s]")
            return 0
        print(f"CONTROL jump15: NOT refused: FAIL   [{time.time() - t0:.0f} s]")
        return 3
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    sys.exit(main())
