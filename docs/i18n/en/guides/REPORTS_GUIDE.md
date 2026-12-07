# Reports and printing

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test v10.28-r9 — vehicle-document report on small viewports

In **Vehicle document status**, the date, two filters, summary and actions now use separate rows, so the confirmed controls remain reachable in the deterministic Tk 900×540 stress viewport. This does not change report data, document-expiry rules, PDF/XLSX content, filename helper or storage; #556 remains open for physical DPI and broader manual UI acceptance.


## 10.28-r5 — unified report saving

For P-5, **Vehicle document status**, and work-timesheet reports, first choose **PDF — for printing** or **Excel — for editing**, then use one **Save…** action. In P-5, **Open last** opens the latest file for the currently selected format. Control №340 save dialogs no longer call the document “analysis №340”. Report contents and calculations are unchanged.

Taxo produces PDF and/or Excel for timesheets, schedules, personnel, driver work/rest control, the 60-day activity register, waybills, activity-attestation forms, vehicle-document status and other operational records.

## Rules
- Reports use stored/confirmed data; missing facts are not silently invented.
- PDF is the print-oriented format; Excel is intended for controlled editing/analysis where offered.
- Preview the report before official use.
- Paper signature status and a stored scan are separate facts.
- Generated Output does not automatically become a source-owned document in the unified catalog.

## Personnel schedules
Choose the employees explicitly before producing employee-facing schedule PDF/Excel. Internal staffing warnings for other roles must not leak into that personal output.

## Vehicle document report
The report is date-sensitive and can use historical document revisions. Local document control is independent of state-registry reconciliation.

## Printing
Taxo can internally view supported PDF/image files. DOCX opens through the installed external application when appropriate. If a generated file is missing, regenerate it from the owning record rather than creating an unrelated copy.

## Vehicle document report filenames — 10.27-r7
The suggested PDF/XLSX filename now includes the report date, vehicle scope (`in-operation` or `all-vehicles`) and status scope (`issues-and-warnings` or `all-statuses`). The report contents and filters are unchanged; the filename only prevents different filter combinations from colliding under the same suggested name.

## Control №340 PDF filename — 10.27-r8
For **Control №340 / one-driver balance**, the suggested PDF filename is now `Контроль_340_YYYY-MM_<name>.pdf` instead of `Аналіз_340_<name>_YYYY_MM.pdf`. Calculations, PDF contents and report data are unchanged; this only aligns the suggested filename with the visible function name and the current output-naming convention.


## Simple monthly schedule filename fallback — 10.27-r9
For one employee with a blank name, Taxo no longer suggests technical `ID-...` in the PDF/XLSX filename. It uses `працівник-<personnel-number>` when a personnel number exists, otherwise `працівник-<Taxo-ID>`. Named employees and multi-employee filenames are unchanged; schedule data and document contents do not change.

## Editable prepared-DOCX copy filename — 10.27-r10
Taxo suggests `<original-name>_копія-для-редагування.docx`; if the source path is unavailable, `Підготовлений_документ_копія-для-редагування.docx`. The document, snapshot, registration, catalog and storage are unchanged.

## Prepared DOCX filename — 10.28-r1
The suggested DOCX filename is now `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` and no longer exposes the internal snapshot ID. Legacy/invalid time uses `дата-невідома`. Snapshot, provenance, registration, storage and DOCX contents are unchanged.

## Route-schedule architecture — 10.28-r3
10.28-r3 does not change report contents or printing rules. Route-point parsing/serialization and the shared time helpers were moved together from `main.py` to `src/taxo/route_schedule.py`, without duplicating `time_to_minutes`. The historical `main.<name>` API remains available. Waybill route values, midnight rollover, DB/schema, plan/fact, storage and official Ukrainian forms are unchanged.

## Prepared PDF filename — 10.28-r2
For a controlled prepared-document PDF copy, Taxo suggests `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`; unreadable legacy timestamps use `дата-невідома`. The internal document ID is no longer shown. PDF contents and provenance are unchanged.

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
