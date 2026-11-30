# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, 8 canonical assets, exact immutable product/tag target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. Final exact-source START, Windows, Windows 7 and macOS Intel/ARM checks passed, including Windows/Win7 Defender and integrity gates; publisher #46474095549 succeeded.

**Stable / Latest remains v10.26-r4.** Use r7 when testing the unified document catalog and tachograph-scan source; the Stable download links below intentionally remain on r4.

## What r7 adds

r7 adds **tachograph scans** as a read-only source in the unified Documents catalog. Scan bytes remain in `Data/TachographScans`, metadata remains owned by the tachograph database, and the stable identity is `discs.id`. “Open selected” opens the existing scan, while **“Go to source”** opens the Tachograph tab and focuses the exact record without triggering automatic recognition or changing intervals/status. “My folders” stores only the logical key `tachograph_scan:<id>`.

The normal backup model is unchanged: the tachograph database is backed up as before, and scan bytes are included when the full-backup tachograph-scan option is enabled. Briefings/instructions and prepared template outputs are not duplicated because they already flow through PaperDocuments/DocumentVault; STOIR has no separate managed file tree; waybill files are deferred until exact persistent file-to-row ownership is proven.

OCR/AI remains ANALYZE → PROPOSE → REVIEW before explicit APPLY. r7 does not enable automatic APPLY, duplicate merging, or physical file reorganization.

Stable r4 also retains the flexible TCC model: one person may be assigned to several vehicles; one vehicle may have 0, 1 or several TCC people; a vehicle with no assigned person remains in the statement and exports with a blank person field. Operational driver assignments are not silently substituted.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
