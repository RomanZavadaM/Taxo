# PROJECT_STATE — Taxo

**Підтверджено 01.12.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r9, prerelease=true, 8 canonical assets, exact product target `c2e3b26c0c7a172ce697886930f8a5135eebe722`.**

## Поточний Stable
- `v10.26-r4`
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false; GitHub Latest
- previous rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r9
- application/version identity: `10.26-r9`
- release: [v10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9)
- exact immutable product/tag target: `c2e3b26c0c7a172ce697886930f8a5135eebe722`
- prerelease=true; 8 canonical assets
- product PR #752 merged as exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`
- guarded trigger PR #753 merged as `90c62e29f1adbe30a6d9ebcab0c07c66110e2c5c`; publisher #46610755341 SUCCESS
- exact-source: START #46608734785 — 1831/1831 PASS; Windows #46608734640; Win7 #46608734649; macOS #46608734653 — SUCCESS; Defender/integrity PASS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r9`
- Issue #289 OPEN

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

r6 exact navigation remains for correspondence/employee/vehicle documents. r7 tachograph scans remain exact by `discs.id`. r8 completed STOIR event files remain owned by `vehicle_maintenance_events.id`.

### r9 source — repair-request documents
- bytes: `Data/STOIRDocuments/request_<request_id>/...`
- metadata: existing main DB / `vehicle_repair_request_documents`
- stable document ID: `vehicle_repair_request_documents.id`
- source owner: exact `vehicle_repair_requests.id + vehicle_id`
- kinds: defect act/list, defect/damage photo, diagnostic/conclusion, estimate/invoice, other request document
- original selected file is copied; not moved/deleted
- content/path/size/SHA-256 integrity enforced
- catalog source `stoir_request_document` is read-only
- exact source navigation: vehicle + repair request
- logical folder key: `stoir_request_document:<id>`
- workspace backup/restore includes and validates request documents

## Architecture / modularity
- no r9 business logic was added to `main.py`; only version identity changed
- request document persistence is isolated in `stoir_request_documents.py`
- STOIR file dialogs are isolated in `stoir_documents_ui.py`
- feature hookup is isolated in `v1026_r9_stoir_request_documents.py`
- `vehicle_maintenance_ui.py` was reduced by moving the r8 file-dialog implementation out
- UI surface gate allows only the exact declared module move and still fails on any other lost action

## Inventory boundaries
- generated `Output` is not a catalog source by itself;
- OTK already belongs to vehicle documents;
- returned/signed paper scans belong to DocumentVault;
- no filename/date guessing is used to manufacture ownership;
- no second document database.

## Backup / restore
- existing main + tacho DB mechanisms remain;
- STOIR event and request documents are in normal workspace backup with integrity validation;
- TachographScans remain under their existing explicit large-tree option;
- catalog introduces no source-file relocation.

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
- older release/tag rollback anchors remain immutable.

## Localization
- Taxo UI: Ukrainian;
- runtime UI language switch: absent;
- Windows installer: UA/EN;
- public README: UA/EN/DE/ES/FR/KO/JA.

## Recovery r9 — CLOSED / COMPLETE
- Public multilingual docs/recovery PR #754 merged as `3994cd67ee0873795f2a09b3f126fde0c66517dd`.
- Private `profile/taxo` recovery anchor: `1a7fadf2dd9f1122df63a9f13f50d45573b12d36`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r9_TEST` / `1rwnov_ZiQ0j-1eE-EHmHMZKgKdAVC4Ej`.
- Drive count: exactly 10 standard recovery documents; first full 10/10 read-back PASS.
- Version-bearing recovery copies confirm r9 exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`, publisher #46610755341 and Stable r4; START_HERE remains version-neutral.
- GitHub remains canonical; Drive is documentation/recovery backup only.
- No r10 product work has been started.

## Next
Finish r9 recovery closeout, then start the next product slice only after a new live reconciliation/inventory.
