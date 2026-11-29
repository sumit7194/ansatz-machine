#!/usr/bin/env python3
"""Addendum B2-2, item 4 (amendment 1: match M4's planted Traceback by its exact site, not by a count).
    python3 scripts/c2m_log_check.py <segment log>
Exit 0: no refusal, and every Traceback is M4's planted one (inside the '=== control M4' section, ending in the
node-precision AssertionError). Exit 4: a constructor refusal ('k outside (0, 30/7]') or any other Traceback; the lane
must stop. Exit 2: the log is missing."""
import re
import sys

path = sys.argv[1]
try:
    text = open(path).read()
except OSError:
    sys.exit(2)
if "k outside (0, 30/7]" in text:
    print(f"{path}: constructor refusal"); sys.exit(4)
sections = re.split(r"(?m)^(?==== )", text)
bad = []
for sec in sections:
    n = sec.count("Traceback (most recent call last)")
    if n == 0:
        continue
    head = sec.splitlines()[0] if sec else ""
    if head.startswith("=== control M4") and n == 1 and "AssertionError: node precision" in sec \
            and "_nve_c2m.py" in sec and "node_precision" in sec:
        continue
    bad.append(head or "(before the first section)")
if bad:
    print(f"{path}: unexpected Traceback in section(s): {bad}"); sys.exit(4)
print(f"{path}: ok"); sys.exit(0)
