"""READ-ONLY: E19 M1 failure diagnosis. Recompute the centre point value of chosen cells; compare with the cover's F/T0/T1
enclosures: contained? overlapping? distance vs radii. Writes nothing in the tree."""
import json, os, sys
sys.path.insert(0, "scripts")
import _nve_c2m as M
from flint import acb, arb
C = json.load(open(os.environ["M1HP_COVER"]))
for cid in sys.argv[1:]:
    cell = C["cells"][cid]; ex = cell["exact"]
    f_ = lambda t: arb(int(t.split()[0])) * arb(2) ** int(t.split()[1])
    c = acb(f_(ex["re"]), f_(ex["im"]))
    k = acb(c.real.mid(), c.imag.mid())
    r = M.V.evaluate(k.real, k.imag, M.S6.REF)
    print(f"== {cid} centre {k} sec {r['sec']}")
    for q in ("F", "T0", "T1"):
        e = acb(arb(cell["rec"][q][0]), arb(cell["rec"][q][1])); v = acb(arb(r[q][0]), arb(r[q][1]))
        d = e - v
        print(f"  {q}: enc {e}\n      val {v}\n      contained {e.contains(v)} overlaps {e.overlaps(v)} |enc-val| {abs(d)}")
