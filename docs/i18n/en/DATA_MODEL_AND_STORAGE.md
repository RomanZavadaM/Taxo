# Data model and storage

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

The last report path is available while its window remains open. Reopening does not add a catalog entry. Save the file in a folder included in your backups. Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

## Principles
Taxo keeps application code separate from user working data. Business records are stored in the workspace databases; managed file copies are stored in workspace subdirectories and referenced by stable Taxo IDs.

## Core data areas
- company settings and application settings;
- employees, roles, documents, schedules, absences and timesheet facts;
- drivers, routes, waybills and odometer readings;
- vehicles, vehicle documents and TCC assignments;
- operations orders, participants, attachments and prepared documents;
- correspondence records, attachments, cases and relations;
- briefing/internship programs, sessions and prepared evidence;
- maintenance events, repair requests and their documents;
- tachograph metadata and scan files.

## Files
Employee documents, vehicle documents, PaperDocuments/DocumentVault content, correspondence attachments, tachograph scans and STOIR documents have source-owned storage. The unified catalog references them; it does not duplicate bytes.

Generated Output files such as reports, waybills and generated forms do not automatically become a source family merely because a PDF/DOCX exists.

## Backup and restore
A full workspace copy must include databases and managed file families and verify stored bytes/integrity on restore. Lightweight backups may make large families optional according to the existing backup UI, but employee documents and required database files remain protected by their domain rules.

## Localization
Locale selection is a setting. Canonical business values remain Ukrainian. A translated Combobox display value is mapped back to its canonical stored value before persistence.
