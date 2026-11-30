# PROJECT_STATE — Taxo

**Підтверджено 30.11.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r7, prerelease=true, 8 canonical assets, exact product target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`.**

## Поточний Stable
- **v10.26-r4**
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false
- GitHub Latest
- previous Stable/rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r7
- application/version identity: `10.26-r7`
- release: [v10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7)
- exact immutable product/tag target: `b411ba4e982a97fa2892e8b9dfcef7785959cb05`
- prerelease=true; 8 canonical assets
- guarded trigger PR #741 merge `a09916b021db42463a7ed03382cbf2db299533ef`; publisher #46474095549 SUCCESS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r7`
- Issue #289 OPEN

## Unified document catalog

### Sources retained from r5/r6
- `paper`
- `vault`
- `order`
- `correspondence`
- `employee_document`
- `vehicle_document`

r6 exact source navigation remains: correspondence → exact `correspondence_id`; employee document → exact document ID including archive; vehicle document → exact `vehicle_id + document_id`.

### r7 source
- `tachograph_scan` → exact `discs.id`
- source bytes: `Data/TachographScans`
- metadata owner: `Data/tachograph_test.sqlite3` / `discs`
- no second copy in PaperDocuments/DocumentVault
- source path must resolve inside managed TachographScans tree
- current size/SHA256 is computed read-only
- open-file and source-navigation remain separate actions
- exact source focus does not run legacy recognition or mutate intervals/status
- logical folder key: `tachograph_scan:<id>`

### Inventory boundaries
- briefings/instructions/internship/prepared template outputs already flow through PaperDocuments/DocumentVault — do not duplicate;
- STOIR has no separate managed file tree;
- tachograph control protocols are DB history, not standalone files;
- waybill output files require a separate exact persistent file↔row ownership proof before catalog indexing.

## Backup / restore
- main + tacho SQLite databases use existing SQLite backup;
- TachographScans remains an explicit large-tree option in full backup;
- r7 regression proves exact `discs.id` + scan survives backup/restore when scans are included;
- catalog does not introduce parallel backup logic.

## AI / OCR boundary
- INVENTORY/ANALYZE may be read-only;
- PROPOSE must remain a proposal;
- REVIEW is mandatory before explicit APPLY;
- no automatic APPLY, duplicate merge or physical file resort.

## Доказ r7
Product candidate `14a649d33f36f736707943447be67901d33a4672`: START #46465249536, Windows #46465249745, Win7 #46465249592, macOS #46465249965 — SUCCESS; Defender/integrity PASS.

Product PR #739 merged as `4d7a40c84df103162c4a02bc4fc19c4188dd9fa0`; exact-main matrix #46466571813/#46466571943/#46466571912/#46466571806 — SUCCESS.

Final immutable release source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`:
- START #46471877930 — SUCCESS;
- Windows #46471878052 — SUCCESS;
- Win7 #46471878583 — SUCCESS;
- macOS #46471878116 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46474095549 — SUCCESS;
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
- older rollback tags are immutable.

## Recovery r7
- Public docs/recovery PR #742 merged as `6bdc2a1d4154a4980deea9b9f39f988af4aeabf1`.
- Corrected #742 head `d664be3718c7d11c148fef1c702523c597fb0007`: START #46476287398, Windows #46476287247, Win7 #46476287287, macOS #46476287297 — SUCCESS.
- Regression preserved the immutable Taxo 10.3 / `v10.3` rollback anchor instead of weakening the historical test.
- Private `profile/taxo` synchronized through `4ae2fcf43f529442374867fc16ce271772313764`.
- Drive checkpoint `30_CURRENT_DOCS_2026-11-30_10.26-r7_TEST`, folder `1UL3WtNzRX087bAxGQ5TBz3v_O6E4HF25`, contains exactly 10 recovery docs.
- Full read-back of all 10 succeeded; r7 exact source/publisher and Stable r4 are confirmed in all version-bearing recovery copies.
- GitHub remains canonical; Drive is docs/recovery backup only.
- **r7 recovery closeout = COMPLETE.**

## Next
Start the next product slice in a new chat only after fresh live reconciliation and a new inventory of remaining file/document-bearing domains. Verify the next free revision after r7 before creating it. Stable/Latest r4 must not change without explicit owner instruction.
