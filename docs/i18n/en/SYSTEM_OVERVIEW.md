# Taxo system overview

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Historical Current Test v10.28-r9 — vehicle-document report on small viewports

In **Vehicle document status**, the date, two filters, summary and actions now use separate rows, so the confirmed controls remain reachable in the deterministic Tk 900×540 stress viewport. This does not change report data, document-expiry rules, PDF/XLSX content, filename helper or storage; #556 remains open for physical DPI and broader manual UI acceptance.


## Historical Current Test 10.28-r6 — unified report saving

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
