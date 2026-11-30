#!/usr/bin/env python3
"""Release prep: copy evidence files from a SOURCE tree into this tree at the SAME relative paths, never overwriting a
different file (reported as CONFLICT instead), and verify sha256 equality of every copy. Writes a manifest
(path, sha256, bytes, source tree). Exit 0 iff every file is copied or already identical and every hash matches.
    import_evidence.py SOURCE_TREE LIST_FILE MANIFEST_OUT"""
import hashlib
import os
import shutil
import sys

src, lst, man = sys.argv[1:4]
dst = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rows, conflicts, bad = [], [], []
for rel in [x.strip() for x in open(lst) if x.strip()]:
    s, d = os.path.join(src, rel), os.path.join(dst, rel)
    hs = h(s)
    if os.path.exists(d):
        if h(d) != hs:
            conflicts.append(rel)
            continue
    else:
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(s, d)
    if h(d) != hs:
        bad.append(rel)
    rows.append(f"{hs}  {os.path.getsize(d)}  {rel}  (from {os.path.basename(os.path.normpath(src))})")
with open(man, "a") as fh:
    fh.write("\n".join(rows) + ("\n" if rows else ""))
print(f"{len(rows)} files copied or identical; conflicts {len(conflicts)} {conflicts[:5]}; hash mismatches {len(bad)}")
sys.exit(0 if not conflicts and not bad else 3)
