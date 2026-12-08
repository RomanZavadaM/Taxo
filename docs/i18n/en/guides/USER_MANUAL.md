# Taxo user manual

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->


## Navigation
The main shell provides Personnel, Timekeeping, Schedules, Vehicles, Routes, Documents, Tachograph, Reports and Settings. Operations-related tools also expose orders, correspondence, briefings, internships and STOIR.

## Personnel
Create each employee once. Use roles with effective dates for Driver, Doctor, Mechanic, Dispatcher and other functions. Employee documents can be mandatory and/or validity-controlled independently. Selected local files are copied into managed workspace storage.

State/import data from supported official XLSX sources is previewed before applying. Empty registry fields do not erase local values. Creating/updating an employee from registry data requires explicit review.

## Scheduling and working time
Plan and fact are different. Simple monthly scheduling, detailed shifts, work regimes and absences prepare plan data; confirmed facts must not be silently overwritten. Driver route schedules remain separate from general personnel planning.

The timesheet supports daily/split work, work and driving time, copy/paste, monthly balance, P-5 and one-driver work/rest control.

## Vehicles
Vehicle cards hold registration/garage data, ownership/use form, odometer history and vehicle documents. Taxo can keep several active documents of a type; archiving is explicit. Managed copies live in the workspace and backup/restore preserves them.

TCC employee↔vehicle assignment is separate from operational driver↔vehicle assignment and supports 0/1/many employees per vehicle and one employee on several vehicles.

## Operations and waybills
Routes contain exact time scenarios and planned driving/work data. Waybills are produced from plan data and can include multi-day trips, odometer readings and document warnings. Paper remains primary where the company process defines it.

Orders support explicit employees, vehicles and pairs, editable participants, preview and DOCX/PDF/JPG preparation.

## Documents and correspondence
The document catalog combines source-owned records without duplicating bytes. Use **Open selected** for the file and **Go to source** for its owning record. Paper signature and scan are separate facts.

Correspondence keeps incoming/outgoing records, attachments, actual sent/received facts, status history, deadlines, cases/topics and related chains. Registration alone does not mean that a letter was sent or received.

## Briefings and internships
Programs can be planned and turned into prepared DOCX sets. Creating/printing a document does not mark a briefing as completed. Completion/evidence is recorded separately.

## STOIR and tachograph
STOIR records maintenance/repair facts and repair requests; real event/request documents can be attached to managed storage. Tachograph scans are reviewed; automatic recognition is only a candidate until confirmed.

## Backup
Use regular backups and a full workspace migration copy before moving to another computer. Restore into a test/new location first when validating a backup.

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
