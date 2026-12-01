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
