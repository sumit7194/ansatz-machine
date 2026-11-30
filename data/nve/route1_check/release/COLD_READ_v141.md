# v1.4.1 candidate: independent cold read (2026-12-01)

**Who and how.** A fresh agent (Claude, Anthropic), with no prior context and read-only access, was given only the
file paths and the registered bar, not the author's conclusions. It was asked to re-derive the claims from the raw
verdict lines, the M1 JSON and JSONL files, the cover files, the manifest and Addendum B2-7, and to report every
discrepancy. Its findings are summarised below. The reader was not a human expert.

## Findings
1. **Full bar for F1, F2, F3: CONFIRMED.** Every criterion was read from each segment's own log:
   - cover 25 of 25 with `cover rc 0`; the DONE line is each file's last line;
   - the dry refinement control fired; `OUTCOME: CERTIFIED` with `verdict rc 0`;
   - M2F/M2T0/M2T1 rc 3, M4 rc 1, ELL rc 3;
   - gate B 20/20, 22/22, 18/18.
   Each new-M1 JSON has `"verdict": "PASS"`, 25 cells, and empty `disjoint`/`not_contained`/`rule_broken` lists. Every
   per-cell JSONL row is contained, overlapping and `rule_ok`, at nt 140 with no plant. The old M1 also passes.
2. **Joins: CONFIRMED** in exact Fraction arithmetic, from each log's own verdict line:
   - F3 = [171/40, 3743/875], F2 = [3743/875, 7493/1750], F1 = [7493/1750, 14993/3500];
   - 14993/3500 = 30/7 − 1/500;
   - spin 3/5 on every verdict line.
3. **Registration table and manifest: CONFIRMED.** k_c ± half equals the log intervals exactly; the log headers, the
   gate lines and the cover JSONs agree.
4. **Coverage audit: CONFIRMED.** F1–F3 count, U28 does not, and no "GAP" appears. The reader also parsed every
   counting row itself and found the chain unbroken from 4 to 30/7 − 7.45e−12, with the sliver joined.
5. **Other:**
   - The only Traceback in each log is M4's planted one (an `AssertionError: node precision…`).
   - ALARM lines appear only in planted-control sections, never in the real verdict.
   - The self-tests are ok, and the planted-zero control is refused as it must be.
   - The log copies are byte-identical to the Air's, and their sha256 match the recorded manifests.

**One discrepancy, in prose only.** Addendum B2-7 said U28's k-box radius was "17/16 of its half-width". The data and
the table use 17/8 × half, and 17/16 × half would not even reach past 30/7. **Fixed:** Erratum B2-7-a in the
registration (the original sentence is kept), and the release notes are corrected. No number, run or result was
affected.

**Overall (the reader's verdict):** all five claims hold when re-derived from the raw files.
