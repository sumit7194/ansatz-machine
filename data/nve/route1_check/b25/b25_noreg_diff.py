"""B2-5 control (i): the verdict stage under c2m_b25.py vs the original 993c9e6 run, for one segment.
Compared: the real verdict section's lines (self-test, proof file, node, condition, held-out, planted-zero, node-balls,
shrunken-M and OUTCOME lines), with ONLY timings, code stamps and the ellipse lines (sample timings and the ellipse
check's overestimate factors) excluded; plus every '|node' record's F/T0/T1 strings in the two node files.
The ellipse check must be True in the new run.   usage: b25_noreg_diff.py OLD_SEG_LOG NEW_VERDICT_LOG OLD_NODES NEW_NODES"""
import json
import re
import sys

old_log, new_log, old_nodes, new_nodes = sys.argv[1:5]


def section(path):
    t = open(path).read()
    a = t.index("=== verdict (full controls)")
    b = t.index("verdict rc", a)
    return t[a:b].splitlines()[1:]


def norm(ln):
    if ("ellipse" in ln and "rho=" in ln and " s, steps" in ln) or ln.strip().startswith("nt140:"):
        return None                     # ellipse sample lines (old: 'ellipseJ/8 rho=4.0: ...'; new key ends '|nt140')
    if ln.strip().startswith("proved M >= sampled"):
        return None                                              # checked separately below
    if ln.startswith("B2-5 verdict:"):
        return None
    ln = re.sub(r"\d+\.\d+ s,", "<t> s,", ln)                    # timings
    ln = re.sub(r"code [0-9a-f]{16}", "code <c>", ln)
    ln = re.sub(r"peak rss \d+ MB", "peak rss <m> MB", ln)
    return ln


o = [x for x in map(norm, section(old_log)) if x is not None]
n = [x for x in map(norm, section(new_log)) if x is not None]
diff = [(i, a, b) for i, (a, b) in enumerate(zip(o, n)) if a != b]
ell = [ln for ln in section(new_log) if ln.strip().startswith("proved M >= sampled")]
ell_ok = len(ell) == 1 and ": True " in ell[0]


def nodes(p):
    d = {}
    for ln in open(p):
        r = json.loads(ln)
        if "|node" in r["key"]:
            d[r["key"]] = (r["F"], r["T0"], r["T1"], r["k"])
    return d


on, nn = nodes(old_nodes), nodes(new_nodes)
ndiff = sorted(k for k in set(on) | set(nn) if on.get(k) != nn.get(k))
print(f"verdict lines compared: {len(o)} old, {len(n)} new; differing: {len(diff)}")
for i, a, b in diff:
    print(f"  line {i}:\n    old {a}\n    new {b}")
print(f"node records compared: {len(on)} old, {len(nn)} new; differing: {len(ndiff)} {ndiff[:3]}")
print(f"ellipse check in the new run: {ell[0].strip() if ell else 'MISSING'} -> {'True' if ell_ok else 'NOT TRUE'}")
ok = len(o) == len(n) and not diff and not ndiff and len(on) == len(nn) > 0 and ell_ok
print("B2-5 CONTROL (i):", "IDENTICAL (as required)" if ok else "NOT AS REQUIRED")
sys.exit(0 if ok else 3)
