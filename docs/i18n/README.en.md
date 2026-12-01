# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, 8 canonical assets, exact immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`. Exact-source START passed 1835/1835; Windows, Windows 7 and macOS Intel/ARM passed, including Windows/Win7 Defender and integrity gates; publisher #46639423269 succeeded.

**Stable / Latest remains v10.26-r4.** r10 is the first behavior-preserving architecture slice under Issue #290; Stable download links below intentionally remain on r4.

## What r10 adds

r10 does not add new business behavior. It moves the waybill odometer/mileage block out of monolithic `main.py` into `src/taxo/waybill_odometer.py`.

- `main.py`: 15,738 → 15,617 lines;
- the module owns odometer/route-distance parsing, forecast/display, consistency warnings and save/read of waybill odometer readings;
- existing `main.<function>` names remain available through compatibility imports;
- the new module has no Tk or `main` dependency;
- a regression guard locks ownership and a post-extraction no-growth budget;
- schema, plan/fact, user files, backups and Stable are unchanged.

Issue #289 is closed as completed after a fresh post-r9 inventory. Generated/export files in `Output` are still not catalog sources merely because Taxo generated them. OCR/AI remains ANALYZE → PROPOSE → REVIEW before explicit APPLY.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
