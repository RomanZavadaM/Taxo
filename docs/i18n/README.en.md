# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), 8 canonical assets, exact product source `2aed24532792c5c94a6a235ab69961891f1e30da`, prerelease=false, GitHub Latest. Exact-source START passed 1839/1839; Windows, Windows 7 and macOS Intel/ARM passed, including Windows/Win7 Defender and integrity gates.

**Current Test:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), 8 canonical assets, exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, prerelease=true, draft=false. START 1876/1876, Windows, Windows 7, macOS Intel/ARM and Windows/Win7 Defender/integrity passed; publisher #47074674630 succeeded. Stable/Latest remains v10.27-r1.

**Stable / Latest is now v10.27-r1.** Previous Stable v10.26-r4 remains an immutable rollback checkpoint.

## What r4 changes

r4 hardens **Orders → Participants / Vehicles**. Before saving a participant role or note, Taxo re-checks the active order. If the register selection changed while the edit dialog stayed open, the stale dialog refuses the write, preserves the original row and asks the user to reopen editing. Existing regression already covers add/search/edit/remove/reopen/preview/DOCX/PDF/JPG and backup→restore. Issue #553 remains open until manual owner acceptance.

## What r1 changes

r1 performs one behavior-preserving extraction: `waybill_date_range_label` and `waybill_time_label` moved from `main.py` to `src/taxo/waybill_datetime.py`. `main.py` was reduced from 15,617 to 15,597 lines. Existing `main.<function>` names remain available through import/re-export, so callers keep the same API.

There is no database-schema, plan/fact, storage or user-data change in r1. The previous r10 odometer/mileage extraction remains owned by `src/taxo/waybill_odometer.py`; the unified document catalog and source-owned document features remain unchanged.

## Language support

Taxo 10.27-r4 provides the application interface in **Ukrainian, English, German, Spanish, French, Korean, Japanese and Simplified Chinese**. The language selector is available from the application menu; the choice is saved and takes effect after restarting Taxo.

Ukrainian remains the canonical language of persisted business values. Localization is display-only: it does not rewrite SQLite values, plan/fact data or user files. The Windows and Windows 7 installers support the same eight languages. Current user and administrator documentation is maintained in all project languages.

## Downloads — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

[English documentation](en/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
