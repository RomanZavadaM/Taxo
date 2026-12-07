# Operations and STOIR guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** Stable/Latest is **v10.28-r3**. Current Test is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets; exact-source START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #47823128673 SUCCESS. r1 fixes the navigation regression introduced in 10.28-r6/r7: direct top-level **Timesheet**, **Schedules**, and **Reports** entries are restored. **Employees → Registry / Planning / Timesheet / Reports** remains as an additional route. Regression guards now require the primary entries to stay present. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for wider UX/manual acceptance.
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

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
