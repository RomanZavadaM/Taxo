# Taxo documentation — English

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47552575001 SUCCESS. r7 aligns the **Sections** menu with the personnel sidebar: ordinary navigation now has one canonical **Personnel** → Registry route; duplicate **Timesheet** and **Driver schedule** section entries are removed from that menu, while legacy/core/service routes and the underlying functions remain available through Personnel/compatibility routes. DB/schema, plan/fact, calculations, storage/backup, report content, filename helpers and official forms are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

This tree is the current English documentation for Taxo. The canonical business-data language is Ukrainian; localization changes display text only.

- r5 is an Issue #164 UX slice: choose format + one Save action for P-5, vehicle-document status and work reports; Control №340 wording is unified; report contents/calculations are unchanged.
- r4 is an architecture-only Issue #290 slice: duration-value helpers moved to `src/taxo/duration_values.py`; `main.py` 15,473 → 15,414; behavior and data contracts are unchanged.
- r3 is an architecture-only Issue #290 slice: route-schedule/time helpers moved to `src/taxo/route_schedule.py`; `main.py` 15,580 → 15,473; behavior, DB/schema and storage are unchanged.

## Current release state
- **Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest; promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r6, exact source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, 8 assets, prerelease=true; START 1924/1924 + platform/security PASS; publisher #47541771131 SUCCESS.
- r1 removes internal snapshot ID from the prepared-DOCX suggested filename and uses readable timestamp + edit revision.
- Issue #164 remains open for the broader UX/report-naming program; Issue #556 remains open for manual DPI/navigation acceptance.
- Previous Test: 10.28-r2.
## Guides
- [Quick start](guides/QUICK_START.md)
- [User manual](guides/USER_MANUAL.md)
- [Administration and backup](guides/ADMIN_GUIDE.md)
- [Personnel](guides/PERSONNEL_GUIDE.md)
- [Reports](guides/REPORTS_GUIDE.md)
- [Operations and maintenance](guides/OPERATIONS_STOIR_GUIDE.md)
- [Tachograph](guides/TACHOGRAPH_GUIDE.md)
- [Troubleshooting](guides/TROUBLESHOOTING.md)

## System
- [System overview](SYSTEM_OVERVIEW.md)
- [Data model and storage](DATA_MODEL_AND_STORAGE.md)
- [Document storage and AI classification](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Product status](PRODUCT_STATUS.md)
- [Legal and copyright](LEGAL_AND_COPYRIGHT.md)

Historical WORKLOG, release notes and audits remain in the canonical project history and are not rewritten retroactively.
