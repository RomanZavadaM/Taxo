# PROJECT_STATE — Taxo

**Підтверджено 01.12.2026: Stable/Latest = 10.26-r4; Current Test = v10.27-r1, prerelease=true, 8 canonical assets, exact product target `2aed24532792c5c94a6a235ab69961891f1e30da`.**

## Поточний Stable
- `v10.26-r4`
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false; GitHub Latest
- previous rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`
- Stable не рухався в r1 і не рухається без прямої команди власника.

## Current Test — 10.27-r1
- application/version identity: `10.27-r1`
- release: [v10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)
- exact immutable product/tag target: `2aed24532792c5c94a6a235ab69961891f1e30da`
- prerelease=true; 8 canonical assets
- product PR #761 merged as exact source `2aed24532792c5c94a6a235ab69961891f1e30da`
- guarded trigger PR #762 merged as `76a201062279bdb482a89131d122304981fca2e7`; publisher #46648148140 SUCCESS
- exact-source: START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.27-r1`
- Issue #289 CLOSED / completed; Issue #290 OPEN

## Unified document catalog — current source families
- `paper`
- `vault`
- `order`
- `correspondence`
- `employee_document`
- `vehicle_document`
- `tachograph_scan`
- `stoir_document`
- `stoir_request_document`

r6 exact navigation remains for correspondence/employee/vehicle documents. r7 tachograph scans remain exact by `discs.id`. r8 completed STOIR event files and r9 exact repair-request documents remain unchanged. Fresh post-r9 inventory found no additional honest file-bearing source; #289 is completed.

## Architecture / modularity — Issue #290
- Issue #290 is the active architecture line.
- r10: `main.py` 15 738 → 15 617; owner `src/taxo/waybill_odometer.py`.
- r1: `main.py` 15 617 → 15 597; owner `src/taxo/waybill_datetime.py`.
- r1 extracted only `waybill_date_range_label` and `waybill_time_label`.
- old `main.<function>` names remain available by import/re-export.
- new r1 module has no Tk dependency and no import of `main`.
- regression locks the post-r1 `main.py` no-growth budget at 15 597 lines.
- no business behavior, schema, plan/fact, storage or user-data change.
- `parse_route_schedule_text` + `route_schedule_to_text` remain a possible later slice, intentionally deferred because the parser depends on shared `time_to_minutes`; do not duplicate that logic.

## Inventory boundaries
- generated `Output` is not a catalog source by itself;
- OTK belongs to vehicle documents;
- returned/signed paper scans belong to DocumentVault;
- no filename/date guessing is used to manufacture ownership;
- no second document database.

## Backup / restore
- existing main + tacho DB mechanisms remain;
- STOIR event/request docs and other managed workspace files retain normal backup/restore behavior;
- TachographScans remain under their existing explicit large-tree option;
- r1 changes no storage contract.

## AI / OCR boundary
- ANALYZE/INVENTORY read-only;
- PROPOSE remains a proposal;
- REVIEW mandatory;
- APPLY only after explicit confirmation;
- no automatic APPLY, duplicate merge or physical source-file resort.

## Historical anchors
- Taxo 10.3 / `v10.3` — immutable rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Stable r4 exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`.
- r8 exact source `a4e135f5a620b131d981649090dd31f7da731103`.
- r9 exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`.
- r10 exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- r1 exact source `2aed24532792c5c94a6a235ab69961891f1e30da`.
- older release/tag rollback anchors remain immutable.

## Localization
- Taxo UI: Ukrainian;
- runtime UI language switch: absent;
- Windows installer: UA/EN;
- public README: UA/EN/DE/ES/FR/KO/JA.

## Previous recovery — r10 CLOSED / COMPLETE
- Public final main after r10 recovery: `1ebeac8472fb21fad6676a66a31f86ae1599f351`.
- Private profile/history anchor: `ee18b00f7912a665763b02b55dd6f3ef644998e5`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r10_TEST` / `1KUB1DSjLaEl2c-69XPXl8HyUNuoKVz3B`.
- Exactly 10 recovery documents; repeated full 10/10 read-back PASS.

## Recovery r1 — OPEN
- Product/release checkpoint is complete and immutable.
- Public multilingual documentation is being synchronized in PR #763.
- After public docs merge: update private `profile/taxo`; create a new Drive checkpoint with exactly 10 standard recovery documents; perform full 10/10 read-back; then final public/private status-marker closeout.
- Do not start 10.27-r2 before recovery r1 is CLOSED / COMPLETE.

## Next
Finish r1 recovery only. After CLOSED / COMPLETE, next free code revision is **10.27-r2** and must start with fresh live reconciliation and a new small Issue #290 extraction.
