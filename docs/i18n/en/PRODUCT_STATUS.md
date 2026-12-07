# Taxo product status

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.

> **Stable assets:** after release maintenance, published 10.29-r1 files use clean names without `candidate`; version/tag/exact product source are unchanged, the 7 ZIP/EXE assets were not rebuilt and kept their IDs/SHA-256, while the checksum manifest was refreshed for the new filenames.
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — worklog-segment architecture extraction
- 12 pure normalization/integrity helpers moved from `main.py` to `src/taxo/worklog_segments.py`.
- Old `main.<name>` / `core.<name>` access is preserved through import/re-export.
- `main.py`: 15,414 → 15,172 lines.
- No UI, DB/schema, plan/fact, storage/backup, user-data or official-form change.
- Issue #290 remains OPEN.

## 10.28-r5 — report UX and terminology
- P-5: one format selector + one **Save…** + one **Open last**.
- Vehicle-document status: one format selector + one **Save…**.
- Selected-person and legacy work report bars: one format selector + one **Save…**.
- Control №340 save wording is aligned.
- Report contents/calculations, DB/schema, plan/fact, storage/backup, filename helpers and navigation routes are unchanged.
- Stable/Latest remains v10.28-r3; r5 is the Current Test prerelease.

**Stable / Latest:** **10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 unchanged assets, prerelease=false, GitHub Latest; Stable promotion #47826029577 SUCCESS. **Previous Stable / rollback:** 10.28-r3.

## 10.28-r4 — duration-value architecture
- Seven duration conversion helpers moved from `main.py` to `src/taxo/duration_values.py`.
- Historical `main.<name>` access is preserved by import/re-export.
- `main.py`: 15,473 → **15,414** lines; no-growth guard 15,414.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Stable/Latest remains v10.28-r3; r4 is the previous Test and r5 is the Current Test prerelease.

## 10.28-r3 — route-schedule architecture
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` and `route_schedule_to_text` moved together to `src/taxo/route_schedule.py`;
- historical `main.<name>` access is preserved by import/re-export;
- `main.py`: 15,580 → 15,473 lines; no-growth guard 15,473;
- the new module has no Tk dependency and does not import `main`;
- UI/business behavior, DB/schema, plan/fact, storage/backup, user data and official Ukrainian output forms are unchanged;
- Issue #290 remains open for the wider modularity program.

## 10.28-r2 prepared PDF filename
- no internal document ID suffix in the suggested filename;
- format: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- invalid/legacy timestamp: `дата-невідома`;
- PDF content, controlled revision, provenance, catalog/store/index, DB/schema and plan/fact are unchanged;
- Issue #164 remains open for the wider filename UX line.

## 10.28-r2 — prepared DOCX filename
- internal `snapshot_id` is no longer exposed in the suggested filename;
- format: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- legacy/invalid time uses `дата-невідома`;
- export screens use verified `created_at + edit_revision`;
- snapshot/provenance, store/index/catalog, DB/schema and DOCX content are unchanged;
- Issue #164 remains open.
## 10.27-r10 — editable DOCX copy filename
- removes user-facing `_edit` and `Taxo_document_edit.docx`;
- known source: `<stem>_копія-для-редагування.docx`;
- fallback: `Підготовлений_документ_копія-для-редагування.docx`;
- DOCX content, snapshot, catalog/storage, DB/schema and plan/fact are unchanged;
- Issue #164 remains open.

## 10.27-r9 simple monthly schedule filename fallback
- a single employee with no name no longer gets technical `ID-...` in the suggested PDF/XLSX filename;
- with a personnel number: `працівник-<personnel-number>`;
- without both name and personnel number: `працівник-<Taxo-ID>`;
- named and multi-employee filename contracts, schedule data, PDF/XLSX contents, DB/schema, plan/fact and storage/backup are unchanged;
- Issue #164 remains open for the wider UX/report-naming line.

## 10.27-r8 Control №340 filename scope
- suggested PDF filename is `Контроль_340_YYYY-MM_<name>.pdf`;
- previous `Аналіз_340_<name>_YYYY_MM.pdf` naming is no longer suggested;
- calculations, PDF contents, driver/month selection, DB/schema, plan/fact, storage/backup remain unchanged;
- Issue #164 remains open for the wider UX/report-naming line.

## 10.27-r7 vehicle-document report filename scope
- filename includes report date, vehicle scope and status scope;
- all four active/all × issues/all filter combinations have distinct readable PDF/XLSX names;
- report contents/filters, DB/schema/business/storage/backup remain unchanged;
- Issue #164 remains open for the wider UX/report-naming line.

## 10.27-r6 narrow-window participant UI
- selection hint and edit identity wrap to the actual container width;
- live Tk regression covers picker 760×520 and edit dialog 520×240;
- primary action buttons remain mapped and inside the dialog bounds;
- DB/schema/business/storage and official Ukrainian output forms are unchanged;
- Issue #556 remains open for the wider manual DPI/navigation acceptance.

## 10.27-r5 P-5 filename scope
- active-only: `Табель_П5_YYYY-MM_активні-працівники.*`;
- all employees: `Табель_П5_YYYY-MM_усі-працівники.*`;
- only the suggested output filename changes; P-5 contents, plan/fact, DB/storage/backup stay unchanged;
- Issue #164 remains open for the wider UX program.

## 10.27-r4 order participant guard
- before saving a role/note, Taxo re-checks the active order;
- a stale edit dialog cannot write to the previous order after the register selection changes;
- existing add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore coverage remains;
- no DB/schema, plan/fact, storage or frozen participant snapshot change;
- Issue #553 is closed as completed after explicit owner acceptance.

## Current functional state
Taxo includes personnel and driver records, working-time planning and fact, routes and waybills, orders, correspondence, briefings/internships, vehicle records and document control, STOIR, analogue tachograph work, reports, document storage and workspace backup/restore.

The unified document catalog presents existing source-owned files without creating a second physical document database. OCR/AI follows ANALYZE → PROPOSE → REVIEW → explicit APPLY; no automatic APPLY, duplicate merging or physical resorting is enabled.

TCC vehicle assignments are many-to-many: one employee may be assigned to several vehicles; a vehicle may have zero, one or several TCC employees. Operational driver↔vehicle assignment remains separate.

## Localization
Runtime UI and Windows/Windows 7 installers support uk/en/de/es/fr/ko/ja/zh-CN. Localization is display-only: persisted canonical business values, arbitrary user/entity data and official Ukrainian output forms are not silently rewritten or translated.
