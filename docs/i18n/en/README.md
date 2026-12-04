# Taxo documentation — English

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-04:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r4**, exact product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS. r4 is architecture-only: duration-value helpers moved to `src/taxo/duration_values.py`; user behavior, DB/schema, plan/fact, storage/backup, user data and official Ukrainian output forms are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

This tree is the current English documentation for Taxo. The canonical business-data language is Ukrainian; localization changes display text only.

- r4 is an architecture-only Issue #290 slice: duration-value helpers moved to `src/taxo/duration_values.py`; `main.py` 15,473 → 15,414; behavior and data contracts are unchanged.
- r3 is an architecture-only Issue #290 slice: route-schedule/time helpers moved to `src/taxo/route_schedule.py`; `main.py` 15,580 → 15,473; behavior, DB/schema and storage are unchanged.

## Current release state
- **Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest; promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r4, exact source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets, prerelease=true.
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
