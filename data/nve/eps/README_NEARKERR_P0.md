# Near-Kerr phase 0 records: UNCONTROLLED DIAGNOSIS, NOT CERTIFICATES

The files in this directory whose names contain `_nk_` are near-Kerr phase 0 records:
- registration: `data/nve/route1_check/NEARKERR_P0_REGISTRATION.md`;
- results: `data/nve/route1_check/nk/NEARKERR_P0_RESULTS.md`.

They include these four verdict files:
- `route1_seg_verdict_nk_3_10_kc3o1280h1o1280_Fk2_NT70_NW190_*.json`
- `route1_seg_verdict_nk_3_10_kc3o1280h1o1280_Fk2_NT140_NW190_*.json`
- `route1_seg_verdict_nk_9_10_kc3o320h1o320_Fk2_NT70_NW190_*.json`
- `route1_seg_verdict_nk_9_10_kc3o320h1o320_Fk2_NT140_NW190_*.json`

**Read them as uncontrolled diagnosis records, whatever their `outcome` field or their log's "OUTCOME" line says.**
The two order-140 files say "certified", but they are not certificates:
- they ran without the full controls;
- they ran without the verify batteries at order 140;
- the 3/10 segment's two-implementation engine gate missed (GATE-CAPPED).

They change no published coverage.

## Phase 1 (`NEARKERR_P1_REGISTRATION.md`)
Phase 1 writes its records under the prefix `nkp1_` (stamp from `scripts/nk_v6p1.py`), its gate records as
`nk_gate_*.jsonl`, and its lane state and log as `nk_p1_*`.
- **The phase 1 outcome of a segment is the one in `data/nve/route1_check/nk/nk_p1_<spin>_<lane>_outcome.json`, and
  only that.**
- It says CERTIFIED only if all of these held: the verdict, the two-setting engine gate at every node, the full
  controls, the byte-identical rerun, the batteries B1–B8 for that code, and the order-70 nesting where it applies.
- Otherwise it says UNCONTROLLED, with the missing items named.
- A verdict file's own `outcome` field is not the phase 1 outcome.
