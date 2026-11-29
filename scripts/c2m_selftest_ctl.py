#!/usr/bin/env python3
"""Addendum B2-2 controls: the proof-file self-test ALONE (no cover, no certificate) at one segment.
    R1_KC=... R1_HALF=... (and the C2-M environment) [B22_OLDSTEP=1] .venv313/bin/python -I -u scripts/c2m_selftest_ctl.py
Prints the self-test lines and 'SELFTEST PASS' or 'SELFTEST FAIL'; exit code 0 for PASS, 3 for FAIL.
The runner asserts the expected outcome: FAIL at E8 with B22_OLDSTEP=1 (must-fail), PASS at P3 with the scaled step
(no regression)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _nve_route1_segment_v7B as B            # noqa: E402
from flint import acb                           # noqa: E402

V, S6 = B.V, B.S6
kc = S6.KC
lau_c, laud_c = V.laurent(acb(kc)), V.laurent(acb(kc), True)
ok = B.selftest_B(kc, lau_c, laud_c)
print(f"SELFTEST {'PASS' if ok else 'FAIL'}  (R1_KC={os.environ.get('R1_KC')}, R1_HALF={os.environ.get('R1_HALF')}, "
      f"B22_OLDSTEP={os.environ.get('B22_OLDSTEP', '0')})", flush=True)
sys.exit(0 if ok else 3)
