# Taxo / Driver Worktime

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.
<!-- TAXO_RELEASE_STATE_END -->

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3), exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest; promotion #47406626938 succeeded.

**Current Test:** [Taxo v10.28-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r9), exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true; START 1938/1938, Windows/Windows 7/macOS Intel+ARM and Defender/integrity PASS; publisher #47690626094 SUCCESS. Stable/Latest remains v10.28-r3.

**Previous Stable / rollback:** v10.27-r4 remains immutable.

## What 10.28-r6 changes

10.28-r6 is a bounded Issue #164 UX step. The top-level personnel area now has one obvious visible entry, **Personnel**, with local **Registry / Planning / Timesheet / Reports** navigation inside it. The existing Driver schedule remains available through **Personnel → Planning**. Legacy/core/service routes are retained internally for compatibility. DB/schema, plan/fact, work-time calculations, storage/backup, report contents, filename helpers and official forms are unchanged. Issue #164 remains open for later simple/advanced-mode and manual UI acceptance work.

## What 10.28-r3 changes

10.28-r3 is a behavior-preserving Issue #290 architecture slice. `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` and `route_schedule_to_text` moved together from `main.py` to the pure `src/taxo/route_schedule.py` module, avoiding duplicate time logic. Historical `main.<name>` access remains through import/re-export. `main.py` shrank from 15,580 to 15,473 lines. UI/business behavior, DB/schema, plan/fact, storage/backup, user data and official Ukrainian output forms are unchanged.

## What 10.28-r2 changes

When exporting a prepared DOCX, the suggested filename no longer exposes the last 8 characters of the internal `snapshot_id`. New format: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`; legacy or invalid time uses `дата-невідома`. Both export screens use verified snapshot `created_at` and `edit_revision`. Snapshot/provenance, store/index/catalog, DB/schema and DOCX contents are unchanged.
## What r10 changes

In **Documents → create an editable DOCX copy**, Taxo no longer suggests the technical `_edit` or `Taxo_document_edit.docx`. Known source: `<original-name>_копія-для-редагування.docx`; fallback: `Підготовлений_документ_копія-для-редагування.docx`. DOCX content, snapshots, catalog/storage, DB/schema and plan/fact are unchanged.

## What r9 changes

In **Personnel → Simple work schedule**, a single employee with no name no longer gets the technical `ID-...` token in the suggested PDF/XLSX filename. If a personnel number exists, Taxo uses `працівник-<personnel-number>`; if both the name and personnel number are blank, it uses `працівник-<Taxo-ID>`. Named employees and multi-employee filename contracts are unchanged. Schedule data, PDF/XLSX contents, DB/schema, plan/fact, storage/backup and official Ukrainian output forms are unchanged.

## What r8 changes

In **Control №340 / one-driver balance**, the suggested PDF filename now matches the feature name and shared UX convention: `Контроль_340_YYYY-MM_<name>.pdf` instead of `Аналіз_340_<name>_YYYY_MM.pdf`. Calculations, PDF contents, driver/month selection, DB/schema, plan/fact, storage/backup and official Ukrainian output forms are unchanged. Issue #164 remains open for the broader UX/report-naming line.

## What r7 changes

In **Vehicle documents → Status report**, the suggested PDF/XLSX filename now includes the report date, vehicle scope (active/all) and status scope (issues/all). The four filter combinations therefore use distinct readable names and no longer risk overwriting each other. Report contents and filters, DB/schema, business rules, storage/backup and official Ukrainian output forms are unchanged. Issue #164 remains open for the broader UX/report-naming line.

## What r6 changes

In **Orders → Participants / Vehicles**, the selection hint and edit identity now wrap dynamically to the real container width. Live Tk regression verifies the picker at 760×520 and the edit dialog at 520×240, including that the primary action buttons remain reachable. This is UI-only: database/schema, business logic, storage and official Ukrainian output forms are unchanged. Issue #556 remains open for broader/manual DPI and navigation acceptance.

## What r5 changes

In **Personnel → Reports → P-5 timesheet**, filenames now distinguish the two employee scopes: `Табель_П5_YYYY-MM_активні-працівники.*` and `Табель_П5_YYYY-MM_усі-працівники.*`. Only the suggested output filename changes; P-5 content, plan/fact, database, storage and backup behavior do not change. Issue #164 remains open for the broader UX line.

## What r4 changes

r4 hardens **Orders → Participants / Vehicles**. Before saving a participant role or note, Taxo re-checks the active order. If the register selection changed while the edit dialog stayed open, the stale dialog refuses the write, preserves the original row and asks the user to reopen editing. Existing regression already covers add/search/edit/remove/reopen/preview/DOCX/PDF/JPG and backup→restore. Issue #553 is closed as completed after explicit owner acceptance and the Stable promotion.

## What r1 changes

r1 performs one behavior-preserving extraction: `waybill_date_range_label` and `waybill_time_label` moved from `main.py` to `src/taxo/waybill_datetime.py`. `main.py` was reduced from 15,617 to 15,597 lines. Existing `main.<function>` names remain available through import/re-export, so callers keep the same API.

There is no database-schema, plan/fact, storage or user-data change in r1. The previous r10 odometer/mileage extraction remains owned by `src/taxo/waybill_odometer.py`; the unified document catalog and source-owned document features remain unchanged.

## Language support

Taxo 10.28-r6 provides the application interface in **Ukrainian, English, German, Spanish, French, Korean, Japanese and Simplified Chinese**. The language selector is available from the application menu; the choice is saved and takes effect after restarting Taxo.

Ukrainian remains the canonical language of persisted business values. Localization is display-only: it does not rewrite SQLite values, plan/fact data or user files. The Windows and Windows 7 installers support the same eight languages. Current user and administrator documentation is maintained in all project languages.

## Downloads — Stable 10.28-r3

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/Taxo_v10_28_candidate_r3_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/SHA256SUMS_v10_28_r3.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

[English documentation](en/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
