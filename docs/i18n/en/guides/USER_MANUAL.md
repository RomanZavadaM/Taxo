# Taxo user manual

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

In the vehicle document report, choose PDF or Excel and save. Open latest reopens the last file successfully saved in this window. Switching formats or cancelling a save leaves that file available.

Scroll through the order preview. Document creation, printing and closing remain accessible. Editing is available only for orders that allow changes.

When you change a route, maintenance or repair form, or a tachograph interval, closing or cancelling asks for confirmation. Choose No to keep editing or Yes to discard changes.

Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.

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
