# Taxo user manual

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — unified report saving

For P-5, **Vehicle document status**, and work-timesheet reports, first choose **PDF — for printing** or **Excel — for editing**, then use one **Save…** action. In P-5, **Open last** opens the latest file for the currently selected format. Control №340 save dialogs no longer call the document “analysis №340”. Report contents and calculations are unchanged.

This manual is for dispatchers, working-time staff, HR staff, vehicle/route staff and tachograph reviewers.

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

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
