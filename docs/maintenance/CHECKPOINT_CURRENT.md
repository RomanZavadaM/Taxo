# CHECKPOINT_CURRENT — Taxo

**01.12.2026 — Stable/Latest 10.26-r4; Current Test v10.27-r1, prerelease=true, 8 assets, exact target `2aed24532792c5c94a6a235ab69961891f1e30da`; publisher #46648148140 SUCCESS.**

## Exact anchors
- Stable: `v10.26-r4` / `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Current Test: `v10.27-r1` / `2aed24532792c5c94a6a235ab69961891f1e30da`.
- START #46646174114 — 1839/1839 PASS.
- Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- trigger merge `76a201062279bdb482a89131d122304981fca2e7`; publisher #46648148140 SUCCESS.
- markers: stable `10.26-r4`; full `10.27-r1`.

## Architecture r1
- Issue #290 OPEN.
- `waybill_date_range_label` + `waybill_time_label` → `src/taxo/waybill_datetime.py`.
- compatibility re-export preserved.
- `main.py` 15 617 → **15 597**.
- no business/schema/plan-fact/storage/user-data change.
- route schedule parser deferred due shared `time_to_minutes`.

## Recovery r1 — OPEN
Next: merge public docs → update private `profile/taxo` → create a new Drive folder with exactly 10 standard recovery docs → full read-back → final public/private CLOSED / COMPLETE. Do not start 10.27-r2 before closeout.
