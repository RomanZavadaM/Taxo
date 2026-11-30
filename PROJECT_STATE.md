# PROJECT_STATE — Taxo

**Підтверджено 30.11.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r8, prerelease=true, 8 canonical assets, exact product target `a4e135f5a620b131d981649090dd31f7da731103`.**

## Поточний Stable
- **v10.26-r4**
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false
- GitHub Latest
- previous Stable/rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r8
- application/version identity: `10.26-r8`
- release: [v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8)
- exact immutable product/tag target: `a4e135f5a620b131d981649090dd31f7da731103`
- prerelease=true; 8 canonical assets
- product PR #748 merged as `a4e135f5a620b131d981649090dd31f7da731103`
- guarded trigger PR #749 merged as `2d4014b699c16da8505736f9292b079cfb35d955`; publisher #46495365505 SUCCESS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r8`
- Issue #289 OPEN

## Unified document catalog

### Sources
- `paper`
- `vault`
- `order`
- `correspondence`
- `employee_document`
- `vehicle_document`
- `tachograph_scan`
- `stoir_document`

r6 exact navigation remains for correspondence/employee/vehicle documents. r7 tachograph scans remain bound to exact `discs.id` without auto-recognition side effects.

### r8 source — STOIR documents
- bytes: `Data/STOIRDocuments/event_<event_id>/...`
- metadata: existing main DB / `vehicle_maintenance_documents`
- stable document ID: `vehicle_maintenance_documents.id`
- source owner: exact `vehicle_maintenance_events.id` + `vehicle_id`
- supported first-slice kinds: act, protocol/conclusion, invoice/delivery note, repair/work photo, other STOIR document
- user source is copied into managed workspace storage; original is not moved/deleted
- size/SHA-256 + content/path integrity enforced
- catalog read-only source: `stoir_document`
- exact source navigation: vehicle + maintenance event
- logical folder key: `stoir_document:<id>`
- full workspace backup/restore includes and validates STOIR files

### Inventory boundaries
- repair-request attachments are not implemented in r8;
- OTK protocols already belong to vehicle documents;
- returned/signed paper scans already belong to DocumentVault;
- generated `Output` is not a catalog source by itself;
- no filename/date guessing to manufacture persistent ownership.

## Backup / restore
- existing main + tacho DB mechanisms remain;
- STOIR documents are part of normal workspace backup with integrity validation;
- TachographScans remain under their existing explicit large-tree option;
- catalog introduces no parallel backup database or source-file relocation.

## AI / OCR boundary
- ANALYZE/INVENTORY may be read-only;
- PROPOSE remains a proposal;
- REVIEW is mandatory;
- APPLY only after explicit confirmation;
- no automatic APPLY, duplicate merge or physical source-file resort.

## Доказ r8
Candidate exact head `e5e74d27140676b0bde78f01372a29e0559709c9`: START #46492039819 — 1823/1823 PASS; Windows #46492039697, Win7 #46492039838, macOS #46492039851 — SUCCESS; Defender/integrity PASS.

Final immutable release source `a4e135f5a620b131d981649090dd31f7da731103`:
- START #46493101879 — 1823/1823 PASS;
- Windows #46493100956 — SUCCESS;
- Win7 #46493100866 — SUCCESS;
- macOS Intel/ARM #46493101025 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46495365505 — SUCCESS;
- tag target exact; 8 canonical assets; prerelease=true.

## Прийнята ТЦК-модель — Stable r4
- employee↔vehicle для ТЦК — many-to-many;
- один працівник може бути на кількох ТЗ;
- ТЗ може мати 0/1/кілька ТЦК-працівників;
- ТЗ без працівника лишається у відомості та експортується;
- operational driver↔vehicle не підставляється автоматично.

## Локалізація
- UI Taxo: українська;
- runtime UI language switch: відсутній;
- installer: UA/EN;
- public README: UA/EN/DE/ES/FR/KO/JA.

## Historical anchors
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Stable r4 exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- r6 exact release source `f1ff1428b350f4b6d6879f94c94cfe1375531f63` and Drive checkpoint 29 remain historical evidence.
- r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05` and Drive checkpoint `1UL3WtNzRX087bAxGQ5TBz3v_O6E4HF25` remain historical evidence.
- older rollback tags are immutable.

## Recovery r8 — CLOSED / COMPLETE
- Public multilingual docs/recovery PR #750 merged as `98b30343bde92a8fc282b2c4bcc44a2c3b60ca3d`.
- Private `profile/taxo` final recovery anchor: `5b6e2a9f995f25476a3cb4ea0f254c56e74868ee`.
- Drive checkpoint: `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST` / `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1`.
- Drive contains exactly 10 standard recovery documents; full read-back of all 10 succeeded.
- Version-bearing recovery copies confirm r8 exact source `a4e135f5a620b131d981649090dd31f7da731103`, publisher #46495365505 and Stable r4; START_HERE remains version-neutral.
- GitHub remains canonical; Drive is documentation/recovery backup only.
- Recovery stop-rule is satisfied; no r9 work was started.

## Next
Start a new chat with live reconciliation. Continue Issue #289 only after a fresh inventory of real file-bearing domains. Do not treat generated Output as a source by itself, and do not change Stable r4 without explicit owner instruction.
