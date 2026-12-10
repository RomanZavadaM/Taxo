# Operations and STOIR guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-10:** **Stable/Latest = v10.29-r8**, exact immutable source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 clean Stable assets, prerelease=false, GitHub Latest. **Previous Stable / rollback = v10.29-r1**. There is no newer Current Test at this time. Stable promotion publisher #48631111429 / run #159 SUCCESS; the tag and product source were not moved and the product was not rebuilt. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. r8 is a behavior-preserving Issue #290 step; UI, DB/schema, plan/fact, calculations/reports, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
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

## Stable 10.29-r8 — update

- Stable/Latest is **v10.29-r8**, exact product source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- The GitHub Stable asset filenames use the clean `Taxo_v10_29_r8_...` format, but the published **portable ZIPs** still create a top-level folder containing `candidate_r8` after extraction. This is a known 10.29-r8 packaging issue found by the final release-readiness audit; `Taxo.exe` / `Taxo.app` still report version 10.29-r8.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r8 requires no data migration.
