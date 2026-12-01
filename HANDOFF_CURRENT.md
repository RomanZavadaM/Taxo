# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = 10.26-r4; Current Test = v10.27-r1 (prerelease=true, 8 canonical assets, exact target `2aed24532792c5c94a6a235ab69961891f1e30da`).**

## Підтверджена база
- Stable/Latest: `v10.26-r4`, exact source `956f7804a34218f7264561a3c1e07a7965965cf0`; Stable не рухався.
- Current Test: `v10.27-r1`, exact immutable product source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 assets.
- PR #761 — product; PR #762 — guarded trigger; publisher #46648148140 SUCCESS.
- Exact-source: START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.27-r1`.
- Issue #289 CLOSED; Issue #290 OPEN.

## 10.27-r1
- `waybill_date_range_label` + `waybill_time_label` → `src/taxo/waybill_datetime.py`.
- Compatibility `main.<function>` збережена через import/re-export.
- `main.py`: **15 617 → 15 597**.
- no Tk/`main` dependency; regression locks ownership і no-growth `15597`.
- no new business logic; no schema/plan-fact/storage/user-data change.
- route schedule parser deferred because of shared `time_to_minutes` dependency.

## Recovery r1 — OPEN
Public docs synchronization is this closeout stage. Next: private `profile/taxo` → new Drive checkpoint with exactly 10 standard recovery documents → 10/10 read-back → final public/private closeout. Do not start 10.27-r2 before CLOSED / COMPLETE.
