#!/usr/bin/env python3
"""Addendum B2-6: B2-2 item 4's lane-stop check, made to see a segment that NEVER RAN.
    python3 scripts/c2m_log_check2.py <segment log>
Exit 0 only if ALL of:
  - every check of scripts/c2m_log_check.py passes (no constructor refusal; every Traceback is M4's planted one, inside
    the '=== control M4' section, ending in the node-precision AssertionError) -- run as that script, unchanged;
  - the log holds '=== C2M_SEGMENT_DONE <label>' (the label from the log's own header) NOT followed by STOPPED/NOT_RUN;
  - a 'cover rc 0' line and a 'verdict rc' line.
Exit 4 otherwise (the lane must stop); exit 2 if the log is missing. (The old check passed a log holding only
'permission denied': a vacuous pass, B2-6.)"""
import os
import re
import subprocess
import sys

path = sys.argv[1]
try:
    text = open(path).read()
except OSError:
    sys.exit(2)
old = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "c2m_log_check.py"),
                      path], capture_output=True, text=True)
if old.returncode != 0:
    print(old.stdout.strip() or f"{path}: the old check failed (rc {old.returncode})")
    sys.exit(4 if old.returncode != 2 else 2)
why = []
m = re.match(r"=== C2-M segment (\S+) ", text)
if not m:
    why.append("no '=== C2-M segment <label>' header on the first line")
else:
    lbl = m.group(1)
    done = re.findall(rf"(?m)^=== C2M_SEGMENT_DONE {re.escape(lbl)}( \S+)?", text)
    if not done:
        why.append(f"no '=== C2M_SEGMENT_DONE {lbl}' line")
    elif any(x.strip() in ("STOPPED", "NOT_RUN") for x in done):
        why.append(f"the segment ended {[x.strip() for x in done]}")
if not re.search(r"(?m)^cover rc 0$", text):
    why.append("no 'cover rc 0' line")
if not re.search(r"(?m)^verdict rc \d+$", text):
    why.append("no 'verdict rc' line")
if why:
    print(f"{path}: NOT A COMPLETE SEGMENT: {'; '.join(why)}")
    sys.exit(4)
print(f"{path}: ok (complete segment)")
sys.exit(0)
