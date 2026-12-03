"""The k^3 certificate's registered run (CERT_PLAN.md + A1; the Bridge's GO 2026-12-03): the control gate and K6.
    python -I scripts/c3_controls_verdict.py controls   -> exit 0 if every control refused as registered, else 3 (ALARM)
    python -I scripts/c3_controls_verdict.py k6         -> K6 (inflation over the grade's floats) from the main runs
Reads data/nve/fable_c3/cert_*.json; writes data/nve/fable_c3/controls_verdict.json or k6.json."""
import json
import os
import re
import sys

G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nve", "fable_c3")
D = os.environ.get("C3_RUNDIR") or G                          # the run's records; the grade's floats stay in fable_c3/


def load(name):
    p = os.path.join(D, name)
    return json.load(open(p)) if os.path.exists(p) else None


def controls():
    rows = {}
    for sp in ("9_10", "3_10"):                               # K1: even plant, must refuse; c2, c3 enclosures contain 0
        r = load(f"cert_{sp}_even.json")
        rows[f"K1 {sp}"] = bool(r and r.get("verdict") == "NO_R" and r.get("c2_contains_0") and r.get("c3_contains_0"))
    r = load("cert_9_10_s1flip.json")                          # K4: the Xi overlap must fail, NO r
    rows["K4 s1flip 9_10"] = bool(r and r.get("verdict") == "NO_R" and r.get("K4", {}).get("Xi") is False)
    r = load("cert_9_10_homplant.json")                        # K5: the homotopy check must fail, NO r
    rows["K5 homplant 9_10"] = bool(r and r.get("verdict") == "NO_R" and r.get("homotopy", {}).get("ok") is False)
    r = load("cert_9_10_branchflip.json")                      # K5: the branch must not return round L, NO r
    rows["K5 branchflip 9_10"] = bool(r and r.get("verdict") == "NO_R"
                                          and r.get("why") == "sqrt(ND) does not return to itself round L (branch)")
    # K5 (A3 item 6): lasso_boxes must refuse each plant by its OWN test (the vertex sum; the pin at b)
    for pl, own in (("epsbranch", "the branch may flip"), ("epsbranch0", "is not pinned to sqND")):
        r = load(f"cert_9_10_{pl}.json")
        why = str(r.get("why", "")) if r else ""
        rows[f"K5 {pl} 9_10"] = bool(r and r.get("verdict") == "NO_R" and why.startswith("lasso_boxes")
                                     and own in why)
    r = load("cert_227_250.json")                              # K2: the true zero inside
    rows["K2 227_250"] = bool(r and r.get("K2", {}).get("behaves") is True and r.get("verdict") != "" )
    for nm in ("cert_9_10_even.json", "cert_3_10_even.json", "cert_9_10_s1flip.json", "cert_9_10_homplant.json",
               "cert_9_10_branchflip.json", "cert_9_10_epsbranch.json", "cert_9_10_epsbranch0.json",
               "cert_227_250.json"):
        r = load(nm)
        rows[f"no revert in {nm}"] = bool(r is not None and r.get("revert") is None)
    ok = all(rows.values())
    out = dict(controls=rows, all_refused_as_registered=ok, verdict="OK" if ok else "ALARM")
    json.dump(out, open(os.path.join(D, "controls_verdict.json"), "w"), indent=1)
    print(json.dumps(out, indent=1), flush=True)
    return 0 if ok else 3


def k6():
    out = {}
    for sp in ("9_10", "3_10"):
        c = load(f"cert_{sp}.json")
        fp = os.path.join(G, f"bound_{sp}.json")
        f = json.load(open(fp)) if os.path.exists(fp) else None
        if not (c and f and "norms" in c):
            out[sp] = "missing"
            continue
        fn, cn = f["norms"], c["norms"]
        pairs = dict(ell1_circle=("ell1_circle", "l1"), ell1hat_lasso=("ell1hat_lasso", "l1hat"), X=("X", "X"),
                     Y=("Y", "Y"), Xi=("Xi", "Xi"), Xihat=("Xihat", "Xihat"), S1=("S1", "S1"),
                     D_S1_D=("D_S1_D", "D_S1_D"), mu2=("mu2", "mu2"))
        inf = {k: dict(certified=cn[b], float=fn[a], ratio=cn[b] / fn[a], bounds_float=cn[b] >= fn[a] * (1 - 1e-9))
               for k, (a, b) in pairs.items()}
        tgt = 1 / 80 if sp == "9_10" else 1 / 320
        g = c["grid"][0]
        fr = [x for x in f["radii"] if abs(x["t"] - tgt) < 1e-12]
        # A3 item 10: the c2, c3 balls must contain the grade's 60-digit values (no tolerance); the nine constants above
        # are tightness checks against floats, with a 1e-9 relative tolerance
        from flint import arb
        gr = [json.loads(l) for l in open(os.path.join(G, "formula.jsonl")) if json.loads(l)["spin"] == sp.replace("_", "/")][-1]
        cont = {}
        for nm in ("c2", "c3"):
            parts = re.findall(r"\[[^\]]*\]", c[nm])
            cont[nm] = len(parts) == 2 and all(arb(pt).contains(arb(v)) for pt, v in zip(parts, gr[nm]))
        row_c = dict(c2_c3_contain_grade=cont, note="the nine constants are tightness checks, 1e-9 relative tolerance")
        row = dict(row_c, constants=inf, all_bound_float=all(v["bounds_float"] for v in inf.values()))
        if fr:
            fr = fr[0]
            row["at_target"] = dict(t=tgt, eps2=(g["eps2"], fr["eps2"]), eps3=(g["eps3"], fr["eps3"]),
                                    epshat2=(g["epshat2"], fr["epshat2"]), sigma=(g["sigma"], fr["sigma"]),
                                    sigma_A=(g["sigma_A"], fr["sigma_A"]), bound=(g["bound"], fr["bound"]),
                                    bound_inflation=g["bound"] / fr["bound"])
        if sp == "9_10":
            e3t3 = g["eps3"] / g["t"] ** 3
            row["A1_eps3_over_t3"] = dict(certified=e3t3, float=0.196, within_1_5x=e3t3 <= 1.5 * 0.196)
        out[sp] = row
    json.dump(out, open(os.path.join(D, "k6.json"), "w"), indent=1)
    print(json.dumps(out, indent=1), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(dict(controls=controls, k6=k6)[sys.argv[1]]())
