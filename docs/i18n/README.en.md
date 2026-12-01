# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo is a desktop system for transport companies: staff and vehicles, schedules and work time, waybills, orders, documents, correspondence, maintenance, reports, TCC transport statements and backups.

## Current status

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), prerelease=true, 8 canonical assets, exact immutable product/tag target `c2e3b26c0c7a172ce697886930f8a5135eebe722`. Exact-source START passed 1831/1831; Windows, Windows 7 and macOS Intel/ARM passed, including Windows/Win7 Defender and integrity gates; publisher #46610755341 succeeded.

**Stable / Latest remains v10.26-r4.** Use r9 to test real photos/documents attached to exact STOIR repair/defect requests; Stable download links below intentionally remain on r4.

## What r9 adds

r9 adds a real source-owned file domain for exact repair requests: defect/damage photos, defect acts/lists, diagnostic conclusions, estimates/invoices and other request documents. Bytes live under `Data/STOIRDocuments/request_<request_id>`; metadata and stable IDs live in the existing main database table `vehicle_repair_request_documents`. Originals are copied, not moved or deleted.

The unified catalog adds read-only source `stoir_request_document`. “Open selected” opens the verified existing file; **“Go to source”** opens the exact vehicle and repair request. “My folders” stores only `stoir_request_document:<id>`. Workspace backup/restore includes and validates these files.

r9 also continues modularization: new storage is in `stoir_request_documents.py`, STOIR document dialogs are in `stoir_documents_ui.py`, and feature hookup is separate. `main.py` changed only the version; the large maintenance UI became smaller.

Generated/export files in `Output` are still not catalog sources merely because Taxo generated them. OCR/AI remains ANALYZE → PROPOSE → REVIEW before explicit APPLY.

## Language status

The **Taxo application UI is currently Ukrainian**. There is no runtime UI language switch/i18n mechanism. The Windows installer supports Ukrainian and English. This page is an English documentation/README translation, not an English application UI.

## Downloads — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Full release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Data and documentation

Keep databases and documents in a separate workspace and back it up before updating. User databases, scans and personal documents are not included in the release.

[User guide (Ukrainian)](../guides/USER_MANUAL.md) · [Quick Start (Ukrainian)](../guides/QUICK_START.md) · [Release history](../releases/RELEASE_INDEX.md)

Development/recovery starts with [START_HERE.md](../../START_HERE.md). The Ukrainian README and live GitHub state are authoritative.

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
