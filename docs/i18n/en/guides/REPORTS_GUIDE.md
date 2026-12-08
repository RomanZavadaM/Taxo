# Reports and printing

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
