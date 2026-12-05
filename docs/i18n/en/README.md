# Taxo documentation — English

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r5**, exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47532974349 SUCCESS. r5 unifies report UX: **choose format → one “Save…” action** for P-5, vehicle-document status and work-report bars; P-5 has one “Open last” action; Control №340 wording is aligned. Calculations, DB/schema, plan/fact, storage/backup, filename helpers and navigation routes are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

This tree is the current English documentation for Taxo. The canonical business-data language is Ukrainian; localization changes display text only.

- r5 is an Issue #164 UX slice: choose format + one Save action for P-5, vehicle-document status and work reports; Control №340 wording is unified; report contents/calculations are unchanged.
- r4 is an architecture-only Issue #290 slice: duration-value helpers moved to `src/taxo/duration_values.py`; `main.py` 15,473 → 15,414; behavior and data contracts are unchanged.
- r3 is an architecture-only Issue #290 slice: route-schedule/time helpers moved to `src/taxo/route_schedule.py`; `main.py` 15,580 → 15,473; behavior, DB/schema and storage are unchanged.

## Current release state
- **Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest; promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r5, exact source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets, prerelease=true; START 1918/1918 + platform/security PASS; publisher #47532974349 SUCCESS.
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
