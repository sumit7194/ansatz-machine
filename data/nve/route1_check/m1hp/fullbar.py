#!/usr/bin/env python3
"""Grade C2-M segments against the FULL registered bar (Control B5 as amended by B2-4 and B2-5). Read-only.
Per segment:
  cover accepted (no STOP), M3 fired (refinement path FIRED; R/20 STOP FIRED), verdict OUTCOME CERTIFIED with rc 0,
  M2F/M2T0/M2T1 rc 3, M4 rc 1, engine gate B n/n, [B2-5 segments: ELL rc 3], and M1:
    old M1 PASS (segments before E19), or the NEW M1 (B2-4, order 140) PASS.
The verdict stage is read from the segment log, or, if a B2-5 verdict-stage log is given for that label (E23's
POST-RESULT regrade), from that log, and the grade is then labelled post-result.
    fullbar.py SEG_LOG_DIR NEW_M1_DIR LABEL[=B25_VERDICT_LOG] ...
"""
import json
import os
import re
import sys

seg_dir, m1_dir = sys.argv[1], sys.argv[2]


def stage(text, head):
    i = text.find(head)
    if i < 0:
        return None
    j = text.find("\n=== ", i + 1)
    return text[i:j if j > 0 else len(text)]


def grade(label, vlog=None):
    t = open(os.path.join(seg_dir, f"c2m_{label}.log")).read()
    v = open(vlog).read() if vlog else t
    r = {}
    r["done"] = f"C2M_SEGMENT_DONE {label}" in t and "COVER NOT ACCEPTED" not in t and "NOT_RUN" not in t
    r["M3"] = "refinement path FIRED; R/20 STOP FIRED" in t
    vs = stage(v, "=== verdict (full controls)") or ""
    r["verdict"] = "OUTCOME: CERTIFIED" in vs and "verdict rc 0" in v
    for pl, rc in (("M2F", 3), ("M2T0", 3), ("M2T1", 3), ("M4", 1)):
        r[pl] = f"control {pl} rc {rc}" in v
    b25 = "c2m_b25.py" in v or "verdict code" in v.splitlines()[0]
    if b25:
        r["ELL"] = "control ELL rc 3" in v
    m = re.search(r"ENGINE GATE B: (\d+)/(\d+) ", v)
    r["gateB"] = bool(m) and m.group(1) == m.group(2) and int(m.group(2)) > 0
    old = re.search(rf"C2-M control M1 {label}: (PASS|FAIL)", t)
    r["oldM1"] = old.group(1) if old else "NONE"
    p = os.path.join(m1_dir, f"m1hp_{label}_nt140.json")
    new = json.load(open(p))["verdict"] if os.path.exists(p) else "NONE"
    r["newM1"] = new
    # B2-7: the U28-split segments (labels F1-F3) are graded by the NEW M1, as registered; E19+ likewise
    m1ok = new == "PASS" if (label.startswith("F") or int(label[1:]) >= 19) else r["oldM1"] == "PASS"
    keys = ["done", "M3", "verdict", "M2F", "M2T0", "M2T1", "M4", "gateB"] + (["ELL"] if b25 else [])
    passed = all(r[k] for k in keys) and m1ok
    tag = " (verdict stage POST-RESULT, B2-5)" if vlog else (" (B2-5 verdict)" if b25 else "")
    print(f"{label}: {'PASSED' if passed else 'NOT PASSED'}{tag}; " + ", ".join(f"{k} {r[k]}" for k in keys)
          + f"; old M1 {r['oldM1']}; new M1 {new}")
    return passed


allp = True
for arg in sys.argv[3:]:
    lab, _, vl = arg.partition("=")
    allp &= grade(lab, vl or None)
sys.exit(0 if allp else 1)
