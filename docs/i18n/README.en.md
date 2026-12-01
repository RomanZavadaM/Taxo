# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), prerelease=true, 8 canonical assets, exact immutable product/tag target `2aed24532792c5c94a6a235ab69961891f1e30da`. Exact-source START passed 1839/1839; Windows, Windows 7 and macOS Intel/ARM passed, including Windows/Win7 Defender and integrity gates; publisher #46648148140 succeeded.

**Stable / Latest remains v10.26-r4.** r1 is the second architecture-only Test slice in Issue #290. The Stable download links below intentionally remain on r4.

## What r1 changes

r1 performs one behavior-preserving extraction: `waybill_date_range_label` and `waybill_time_label` moved from `main.py` to `src/taxo/waybill_datetime.py`. `main.py` was reduced from 15,617 to 15,597 lines. Existing `main.<function>` names remain available through import/re-export, so callers keep the same API.

There is no database-schema, plan/fact, storage or user-data change in r1. The previous r10 odometer/mileage extraction remains owned by `src/taxo/waybill_odometer.py`; the unified document catalog and source-owned document features remain unchanged.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
