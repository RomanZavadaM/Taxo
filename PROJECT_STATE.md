# PROJECT_STATE — Taxo

**Підтверджено 01.12.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r10, prerelease=true, 8 canonical assets, exact product target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.**

## Поточний Stable
- `v10.26-r4`
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false; GitHub Latest
- previous rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r10
- application/version identity: `10.26-r10`
- release: [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10)
- exact immutable product/tag target: `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- prerelease=true; 8 canonical assets
- product PR #756 merged as exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- guarded trigger PR #757 merged as `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 SUCCESS
- exact-source: START #46638430057 — 1835/1835 PASS; Windows #46638429997; Win7 #46638429939; macOS #46638429926 — SUCCESS; Defender/integrity PASS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r10`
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

## Architecture / modularity — r10
- Issue #290 is the active architecture line.
- `main.py`: 15 738 → 15 617 lines.
- new owner: `src/taxo/waybill_odometer.py`.
- extracted: optional odometer parsing, planned route distance, odometer forecast/display, mileage display, consistency warnings, save/read of waybill readings.
- old `main.<function>` names remain available by import/re-export.
- new module has no Tk dependency and no import of `main`.
- r10 regression locks the post-extraction `main.py` no-growth budget.
- no business behavior, schema, plan/fact or user-data change.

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
- r10 changes no storage contract.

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
- older release/tag rollback anchors remain immutable.

## Localization
- Taxo UI: Ukrainian;
- runtime UI language switch: absent;
- Windows installer: UA/EN;
- public README: UA/EN/DE/ES/FR/KO/JA.

## Recovery r10 — CLOSED / COMPLETE
- Public docs/recovery PR #758: `0a3c2d1d7371b0e38a36257f2ca34ce54c94fed6`.
- Private profile/history anchor: `ee18b00f7912a665763b02b55dd6f3ef644998e5`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r10_TEST` / `1KUB1DSjLaEl2c-69XPXl8HyUNuoKVz3B`.
- Exactly 10 recovery documents; repeated full 10/10 read-back PASS after stale copies were corrected.
- Stable/Latest remains r4; Current Test remains r10; product source/tag is immutable.
- No 10.27-r1 product work has started.

## Next
Next code revision is **10.27-r1**. Start in a fresh chat after START_HERE/HANDOFF/private-profile/live-GitHub reconciliation; continue Issue #290 with a fresh architecture inventory and one small behavior-preserving extraction.
