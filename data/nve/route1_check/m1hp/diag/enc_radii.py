"""READ-ONLY: per segment, the narrowest F/T0/T1 enclosure radius over the cover's leaves (parsed from the record strings)."""
import glob, json, os, re, sys
d = sys.argv[1]
def rad(s):
    m = re.search(r"\+/- ([0-9.e+-]+)\]", s)
    return float(m.group(1)) if m else 0.0
rows = []
for p in glob.glob(os.path.join(d, "c2m_E*_cover.json")):
    L = re.search(r"c2m_(E\d+)_cover", p).group(1)
    C = json.load(open(p))
    if C.get("stop") is not None or not C.get("leaves"):
        continue
    per = {q: min(min(rad(C["cells"][c]["rec"][q][0]), rad(C["cells"][c]["rec"][q][1])) for c in C["leaves"]) for q in ("F", "T0", "T1")}
    rows.append((int(L[1:]), L, per))
for _, L, per in sorted(rows):
    print(L, " ".join(f"{q} {v:.2e}" for q, v in per.items()), "min", f"{min(per.values()):.2e}")
