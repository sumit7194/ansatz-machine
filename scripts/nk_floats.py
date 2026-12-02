#!/usr/bin/env python3
"""Near-Kerr phase 1 (amendment A5): run the production floats script UNCHANGED, on the lane's floats file, atomically,
and with the unhashed-code check at its end.

  - The production `_nve_route1_floats.py` reads its whole output file, computes, then truncates and rewrites it in
    place, so a crash mid-write leaves a torn file. Here it writes a temporary copy (R1_FLOATS + ".partial", seeded from
    the lane file), and only a clean finish replaces the lane file (fsync, then os.replace). A crash leaves the lane file
    as it was.
  - At the end, the process must have loaded nothing from scripts/ outside nk_p1_code.FILES (exit 4 otherwise), as the
    other phase 1 processes do. The production floats process had no such check (the A4 cold read, finding 4).
    NVE_SPIN R1_R0 R1_FLOATS=<lane file name, relative to data/nve/eps> <.venv python> -I -u scripts/nk_floats.py k_c ...
"""
import os
import runpy
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_p1_code as CODEDEF               # noqa: E402

EPS = os.path.join(os.path.dirname(HERE), "data", "nve", "eps")


def main():
    name = os.environ["R1_FLOATS"]
    lane, part = os.path.join(EPS, name), os.path.join(EPS, name + ".partial")
    if os.path.exists(lane):
        shutil.copyfile(lane, part)
    elif os.path.exists(part):
        os.remove(part)
    os.environ["R1_FLOATS"] = name + ".partial"
    sys.argv = [os.path.join(HERE, "_nve_route1_floats.py")] + sys.argv[1:]
    rc = 0
    try:
        runpy.run_path(sys.argv[0], run_name="__main__")
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        os.environ["R1_FLOATS"] = name
    extra = CODEDEF.unhashed()                 # A6: the guard runs BEFORE the lane file is replaced
    if extra:
        print(f"UNHASHED CODE: the floats run loaded {extra}, outside nk_p1_code.FILES; the lane file is NOT "
              f"replaced; exit 4", flush=True)
        return 4
    if rc == 0:
        with open(part, "r+b") as fh:
            os.fsync(fh.fileno())
        os.replace(part, lane)
    return rc


if __name__ == "__main__":
    sys.exit(main())
