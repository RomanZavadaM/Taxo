# Taxo user manual

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-10:** **Stable/Latest = v10.29-r8**, exact immutable source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 clean Stable assets, prerelease=false, GitHub Latest. **Previous Stable / rollback = v10.29-r1**. There is no newer Current Test at this time. Stable promotion publisher #48631111429 / run #159 SUCCESS; the tag and product source were not moved and the product was not rebuilt. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. r8 is a behavior-preserving Issue #290 step; UI, DB/schema, plan/fact, calculations/reports, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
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

## Stable 10.29-r8 — update

- Stable/Latest is **v10.29-r8**, exact product source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- The GitHub Stable asset filenames use the clean `Taxo_v10_29_r8_...` format, but the published **portable ZIPs** still create a top-level folder containing `candidate_r8` after extraction. This is a known 10.29-r8 packaging issue found by the final release-readiness audit; `Taxo.exe` / `Taxo.app` still report version 10.29-r8.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r8 requires no data migration.
