# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, maintenance, reports and backups.

## Current release

**Stable / Latest: [Taxo 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10).** 8 assets, exact product source `020d507ba40f565eb2e225d8dcb538188a3909a0`, prerelease=false, GitHub Latest. Previous stable / rollback checkpoint: [10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).

10.25-r10 includes the completed Instructions/briefing workflow, an explicit TCC-statement employee↔vehicle assignment independent from the operational driver, and atomic government XLSX/Diia application with read-back before commit and full rollback on failure.

**Known UX limitation:** TCC employee assignment is currently managed from the TCC statement window. The next product revision, **10.26-r1**, will expose “TCC employees…” directly for the selected vehicle while keeping it separate from the operational driver assignment.

## Downloads

Windows 10/11 x64 · Windows 7 SP1 x64 · macOS Intel / Apple Silicon · [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.25-r10/Taxo_v10_25_candidate_r10_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.25-r10/SHA256SUMS_v10_25_r10.txt)

There is no newer Test release yet. The next allowed product revision is 10.26-r1.

## Data and documentation

Keep databases and documents in a separate working folder and back it up before updating. [User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start](../guides/QUICK_START.md)

Development starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
