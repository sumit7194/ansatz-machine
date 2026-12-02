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
import json
import os
import re
import runpy
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import nk_p1_code as CODEDEF               # noqa: E402

EPS = os.path.join(os.path.dirname(HERE), "data", "nve", "eps")


HASHED = re.compile(r"_([0-9a-f]{16})\.json$")


def main():
    name = os.environ["R1_FLOATS"]
    m = HASHED.search(name)                    # A8: the lane file's name carries the code hash it was made for; this
    own = CODEDEF.codehash()                   # process's own code must hash to it, at the start and before the
    if not m or m.group(1) != own:             # replace, or nothing is written (exit 4)
        print(f"CODE MISMATCH: floats file {os.path.basename(name)} is for code {m.group(1) if m else '(none)'}, this "
              f"process's code is {own}; nothing written; exit 4", flush=True)
        return 4
    CODEDEF.require_codehash("nk_floats")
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
    if CODEDEF.codehash() != own:              # A8: the code did not change during the computation
        print(f"CODE CHANGED during the floats run (was {own}); the lane file is NOT replaced; exit 4", flush=True)
        return 4
    if rc == 0:
        d = json.load(open(part))              # A8: stamp every entry computed in this run with the code's hash
        for kc in sys.argv[1:]:
            d[kc]["nk_codehash"] = own
        with open(part, "w") as fh:
            json.dump(d, fh, indent=1)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(part, lane)
    return rc


if __name__ == "__main__":
    sys.exit(main())
