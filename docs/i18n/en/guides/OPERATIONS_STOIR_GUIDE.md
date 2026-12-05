# Operations and STOIR guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r5**, exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47532974349 SUCCESS. r5 unifies report UX: **choose format → one “Save…” action** for P-5, vehicle-document status and work-report bars; P-5 has one “Open last” action; Control №340 wording is aligned. Calculations, DB/schema, plan/fact, storage/backup, filename helpers and navigation routes are unchanged.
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
