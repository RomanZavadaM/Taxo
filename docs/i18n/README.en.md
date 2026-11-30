# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, maintenance, reports and backups.

## Current release

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8 canonical assets, exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test: [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).** 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=true. r4 restores flexible many-to-many TCC assignment: one employee may cover several vehicles, while an own/balance vehicle may have zero workers and still remains in the statement/PDF/XLSX with blank worker fields. Missing worker is not an export error. Issue #710 remains open for manual acceptance. Previous Test / rollback: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).

10.26-r2 keeps the TCC employee↔vehicle assignment separate from the operational driver assignment and adds direct **Edit…** / double-click editing of validity dates and the relation note without remove + re-add. The note is visible in the table and overlapping periods remain blocked.

## Downloads

Stable: [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## Data and documentation

Keep databases and documents in a separate working folder and back it up before updating. [User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md).

Development starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
