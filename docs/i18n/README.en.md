# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, 8 canonical assets, exact immutable product/tag target `a4e135f5a620b131d981649090dd31f7da731103`. Exact-source START passed 1823/1823; Windows, Windows 7 and macOS Intel/ARM passed, including Windows/Win7 Defender and integrity gates; publisher #46495365505 succeeded.

**Stable / Latest remains v10.26-r4.** Use r8 to test real STOIR maintenance/repair-event documents in the unified document catalog; Stable download links below intentionally remain on r4.

## What r8 adds

r8 adds a real source-owned file domain for documents that a user attaches to an already recorded STOIR maintenance/repair event: act, protocol/conclusion, invoice/delivery note, work/condition photo, or another STOIR document. Bytes are copied into managed `Data/STOIRDocuments`; metadata and the stable document ID live in the existing main database table `vehicle_maintenance_documents`. The original selected file is not moved or deleted.

The unified catalog adds one read-only source, `stoir_document`. “Open selected” opens the integrity-checked stored file, while **“Go to source”** opens STOIR at the exact vehicle and maintenance-event record. “My folders” stores only `stoir_document:<id>`. Full workspace backup/restore includes these files and validates size/SHA-256.

Generated/export files in `Output` (waybills, activity-attestation forms, reports, schedules and similar PDF/DOCX output) are not catalog sources merely because Taxo generated them. OTK protocols remain vehicle documents; returned paper scans remain DocumentVault data; repair-request attachments are outside this r8 slice.

OCR/AI remains ANALYZE → PROPOSE → REVIEW before explicit APPLY. No automatic APPLY, duplicate merging, or physical source-file reorganization is enabled.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
