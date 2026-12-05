# Taxo system overview

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47552575001 SUCCESS. r7 aligns the **Sections** menu with the personnel sidebar: ordinary navigation now has one canonical **Personnel** → Registry route; duplicate **Timesheet** and **Driver schedule** section entries are removed from that menu, while legacy/core/service routes and the underlying functions remain available through Personnel/compatibility routes. DB/schema, plan/fact, calculations, storage/backup, report content, filename helpers and official forms are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — unified report saving

For P-5, **Vehicle document status**, and work-timesheet reports, first choose **PDF — for printing** or **Excel — for editing**, then use one **Save…** action. In P-5, **Open last** opens the latest file for the currently selected format. Control №340 save dialogs no longer call the document “analysis №340”. Report contents and calculations are unchanged.

Taxo is a desktop information system for a transport company. It combines personnel, vehicles, schedules, working time, waybills, orders, correspondence, briefings, document storage, maintenance, tachograph records, reports and backup in one workspace.

## Main modules
1. **Personnel** — employee cards, roles with date ranges, employee documents, validity control, schedules, timesheets and reports.
2. **Drivers and working time** — plan/fact, split shifts, driving/work/rest control, 60-day activity register and activity-attestation forms.
3. **Vehicles** — vehicle cards, odometer data, documents, managed copies, local document-validity control and TCC reporting assignments.
4. **Operations** — routes, waybills, explicit driver–vehicle pairs, orders, participants and vehicles.
5. **Documents** — company templates, prepared DOCX/PDF, revisions, paper-signature marker, optional scans, logical folders and a unified read-only catalog of source-owned files.
6. **Correspondence** — incoming/outgoing registers, numbering, attachments, sent/received facts, deadlines, cases and related chains.
7. **Briefings and internships** — standard programs, planning, employee lists, prepared documents and separate completion evidence.
8. **Maintenance (STOIR)** — maintenance/repair facts, requests, odometer links and managed event/request files.
9. **Tachograph** — analogue chart scans, recognised candidates, manual verification and reports.
10. **Backup** — lightweight backup and full workspace migration/restore.

## Storage model
Application binaries and working data are separate. The selected workspace owns SQLite databases, managed document copies, scans, output, backups, archives and logs. Installing or updating Taxo must not require re-entering working data.

## Localization
10.27-r3 adds a display-only localization boundary for uk/en/de/es/fr/ko/ja/zh-CN. Ukrainian remains canonical for persisted business values. Official Ukrainian output forms are not silently translated.

## Safety boundary
Taxo assists with records and document preparation; automated suggestions and recognition require human verification. Registry data, local operational data and stored file copies have separate ownership and must not be silently merged.

## Stable 10.28-r3 architecture boundary
Route-schedule/time helpers now belong to `src/taxo/route_schedule.py`; historical `main.<name>` access remains through import/re-export. Prepared DOCX/PDF suggested filenames from r1/r2 are readable and no longer expose internal IDs. DB/schema, plan/fact, workspace/storage, user data and official Ukrainian output forms are unchanged.


## Historical Test 10.28-r4 architecture boundary
Duration-value conversion helpers now belong to `src/taxo/duration_values.py`; historical `main.<name>` access remains via import/re-export. `main.py` is 15,414 lines. UI/business behavior and data/storage contracts are unchanged.
