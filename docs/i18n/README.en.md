# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5), prerelease=true, 8 canonical assets, exact immutable product/tag target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`. Exact-main Windows, Windows 7 and macOS Intel/ARM checks passed, including Windows/Win7 Defender and integrity gates; publisher #46418443473 succeeded.

**Stable / Latest remains v10.26-r4.** Use r5 when testing the new unified document catalog; the Stable download links below intentionally remain on r4.

## What r5 adds

The unified Documents catalog now read-only indexes three existing domain sources without moving or duplicating files:

- correspondence records and verified managed attachments;
- employee documents from `employee_documents`;
- vehicle documents from `vehicle_documents`.

Source modules remain the owners of files and metadata. Stable Taxo IDs are used instead of guessing by names. Vehicle managed copies are checked against stored size/SHA256, correspondence attachments use their existing integrity checks, and “My folders” store logical membership only. r5 does not enable OCR/AI APPLY, automatic duplicate merging, or physical file reorganization.

Stable r4 also includes the flexible TCC model: one person may be assigned to several vehicles; one vehicle may have 0, 1 or several TCC people; a vehicle with no assigned person remains in the statement and exports with a blank person field. Operational driver assignments are not silently substituted.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
