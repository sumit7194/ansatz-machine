#!/usr/bin/env python3
"""Near-Kerr phase 1: the ONE definition of "the code that runs" (NEARKERR_P1_REGISTRATION.md amendment A4).

Used by BOTH
  - nk_v6p1's STAMP (the code base every state record, proof file, node file and verdict file is written under, and
    that the production's chain() compares on resume), so a change to ANY file here gives fresh records and a resume
    refuses the old ones; and
  - nk_p1.codehash() (what the battery file must carry for batteries_ok), so the batteries vouch for exactly this.
Before A4 the stamp covered only production v6 + nk_v6 + nk_v6p1 (not the gate, the driver or the gate's engine), and
the code hash missed the Arb arithmetic (_nve_route1_proto) and the engine's helpers (the cold read, finding 1 and 2).

FILES is the set of local modules the phase 1 processes load, MEASURED at run time on 2026-12-02 (nk_v6p1 prove /
verdict, nk_p1, nk_gate, _nve_route1_floats), plus this file and the two battery files (a battery change must also
orphan the battery file and any record). A5 adds the batteries' helpers (_nve_route1_t6, _nve_route1_production_test)
and the floats wrapper nk_floats.py. It is not trusted as measured: every phase 1 process
checks at its end that it loaded nothing from scripts/ outside FILES (`unhashed()`), and fails if it did (nk_v6p1:
exit 4 from an atexit hook; nk_gate: exit 2 before its verdict; nk_p1: before writing an outcome).
The interpreter environment is part of the hash: python, mpmath (and its arithmetic backend), python-flint, sympy, numpy,
numba and gmpy2 versions ("absent" if not installed; A5) of BOTH interpreters
(PY313 runs prove / verdict / the driver, PY314 runs the gate and the floats), read by running each one.
"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("_nve_lower.py", "_nve_lower_hp.py", "_nve_lower_k307.py", "_nve_lower_kc.py", "_nve_monodromy.py",
         "_nve_route1_engine_gate.py", "_nve_route1_floats.py", "_nve_route1_production.py",
         "_nve_route1_production_test.py", "_nve_route1_proto.py", "_nve_route1_t6.py",
         "_nve_route1_segment_v2.py", "_nve_route1_segment_v3.py", "_nve_route1_segment_v4.py",
         "_nve_route1_segment_v5.py", "_nve_route1_segment_v6.py", "_nve_spin_scan.py", "_ts_edge.py", "_ts_edge2.py",
         "_ts_tangle.py", "nk_floats.py", "nk_gate.py", "nk_p1.py", "nk_p1_b9.py", "nk_p1_batteries.py", "nk_p1_code.py",
         "nk_p1_props.py", "nk_v6.py",
         "nk_v6p1.py")
_ENV = {}
_PROBE = ("import sys, importlib, mpmath, mpmath.libmp\nout = ['python', sys.version.split()[0], 'mpmath', mpmath.__version__,"
          " 'mpmath-backend', mpmath.libmp.BACKEND]\nfor m in ('flint', 'sympy', 'numpy', 'numba', 'gmpy2'):\n"
          "    try:\n        out += [m, importlib.import_module(m).__version__]\n    except ImportError:\n"
          "        out += [m, 'absent']\ntry:\n    import flint\n    out += ['FLINT-C', flint.__FLINT_VERSION__]\n"
          "except (ImportError, AttributeError):\n    out += ['FLINT-C', 'absent']\nprint(' '.join(out))")


def interpreters():
    """-> 'PY313: python ... ; PY314: python ...' (cached per process). Both interpreters must be named."""
    if "s" not in _ENV:
        parts = []
        for name in ("PY313", "PY314"):
            exe = os.environ.get(name)
            assert exe, f"{name} must be set: the code hash includes both interpreters' versions"
            out = subprocess.run([exe, "-I", "-c", _PROBE], capture_output=True, text=True)
            assert out.returncode == 0, f"{name} version probe failed: {out.stderr[-200:]}"
            parts.append(f"{name}: {out.stdout.strip()}")
        _ENV["s"] = "; ".join(parts)
    return _ENV["s"]


def codehash(dirpath=HERE, files=FILES):
    """sha256 over (name, bytes) of every file in FILES and the interpreters' versions -> 16 hex digits."""
    h = hashlib.sha256()
    for f in sorted(files):
        h.update(f.encode() + b"\0" + open(os.path.join(dirpath, f), "rb").read() + b"\0")
    h.update(interpreters().encode())
    return h.hexdigest()[:16]


def require_codehash(where):
    """A8: if the run's hash is given (NK_CODEHASH, set by the driver for every stage), this process's own code must
    hash to it; otherwise exit 4. Closes a code edit made (and perhaps reverted) during a run: every stage process
    compares the code it actually loaded with the run's."""
    want = os.environ.get("NK_CODEHASH")
    if want:
        own = codehash()
        if own != want:
            print(f"CODE MISMATCH in {where}: this process's code hashes to {own}, the run's is {want}; exit 4",
                  flush=True)
            sys.stdout.flush()
            os._exit(4)
    return want


def pinned(root, want):
    """A8 (the Bridge): a phase 1 job runs only from a checkout pinned at its registered commit. -> (ok, reason).
    ok iff the code at HEAD is the code of `want` (A9: HEAD itself may move by data-only commits) and scripts/ and
    tools/ have no uncommitted change (modified, staged or untracked). Data and log files may change; code may not."""
    if not want:
        return False, "no registered commit given (NK_COMMIT)"
    git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True)
    h = git("rev-parse", "HEAD")
    if h.returncode:
        return False, f"not a git checkout: {h.stderr.strip()[:120]}"
    head = h.stdout.strip()
    if len(want) < 7:
        return False, f"registered commit {want!r} is too short"
    w = git("rev-parse", "--verify", "--quiet", f"{want}^{{commit}}")
    if w.returncode:
        return False, f"the registered commit {want} is not in this checkout"
    if head != w.stdout.strip():
        # A9: HEAD may move (records are committed next to runs) only if the CODE is identical to the registered
        # commit's; a commit that touches scripts/ or tools/ is refused
        d = git("diff", "--quiet", w.stdout.strip(), head, "--", "scripts", "tools")
        if d.returncode:
            return False, f"HEAD {head[:12]} differs from the registered commit {want} in scripts/ or tools/"
    st = git("status", "--porcelain", "--untracked-files=all", "--", "scripts", "tools")
    if st.returncode or st.stdout.strip():
        return False, f"uncommitted code in the checkout: {st.stdout.strip().splitlines()[:3]}"
    return True, (f"pinned at {want[:12]}" + ("" if head == w.stdout.strip() else f" (HEAD {head[:12]}, same code)")
                  + ", scripts/ and tools/ clean")


def readonly_code(root):
    """A10: the code is read-only for the run: scripts/ and tools/ and everything in them are not writable by this
    process (the lane runner and the battery runner make them so). -> (ok, reason)."""
    w = []
    for d in ("scripts", "tools"):
        top = os.path.join(root, d)
        if not os.path.isdir(top):
            return False, f"{d}/ missing"
        for base, dirs, files in os.walk(top):
            dirs[:] = [x for x in dirs if x != "__pycache__"]
            for p in [base] + [os.path.join(base, f) for f in files]:
                if os.access(p, os.W_OK):
                    w.append(os.path.relpath(p, root))
    return (not w), ("scripts/ and tools/ read-only" if not w else f"writable code: {w[:3]} ({len(w)} paths)")


def quarantine(paths, why):
    """A9: rename each existing record path p to p + ".codechanged" (a resume never finds it), and say so."""
    moved = []
    for p in paths:
        if p and os.path.exists(p):
            os.replace(p, p + ".codechanged")
            moved.append(os.path.basename(p))
    print(f"QUARANTINED ({why}): {moved}", flush=True)
    return moved


def unhashed():
    """The local modules (from this scripts/ directory) loaded in this process that are NOT in FILES."""
    out = set()
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None) or ""
        if os.path.dirname(os.path.abspath(f)) == HERE and os.path.basename(f) not in FILES:
            out.add(os.path.basename(f))
    return sorted(out)


if __name__ == "__main__":
    print(codehash(), interpreters())
