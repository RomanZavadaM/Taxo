# Operations and STOIR guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Operations
The Operations workspace covers routes, driver–vehicle pairs, waybills, orders and related prepared documents.

Orders may include multiple employees/vehicles and explicit pairs. Participants can be edited after creation; the printed/signed paper process remains authoritative where required. Prepared DOCX/PDF/JPG and revisions are stored through the document workflow.

## Waybills
Waybills are output documents created from schedule/route data. They support date navigation/calendar, multi-day routes, planned and actual odometer values, driver/vehicle assignment and document warnings. They are not imported source documents.

## STOIR
Maintenance records store event type, date, odometer and other operational details. Repair requests are separate records and can be followed through to closure.

Real files attached to a maintenance event or repair request are copied into managed `Data/STOIRDocuments` storage. Stable metadata links each file to the exact vehicle and event/request. The catalog can open the file or navigate back to that exact source.

## Integrity and backup
Original user files are not moved/deleted when a managed copy is created. Managed files are checked using size/hash and workspace-bound path rules. Full backup/restore includes these files and their metadata.

Generated invoices/reports that merely appear in Output do not become a STOIR source document unless explicitly attached through the owning workflow.

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
