# Taxo documentation — English

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.

> **Stable assets:** published 10.29-r1 files use clean names without the internal `candidate` marker; version/tag/product source are unchanged and the packages were not rebuilt.
<!-- TAXO_RELEASE_STATE_END -->

This tree is the current English documentation for Taxo. The canonical business-data language is Ukrainian; localization changes display text only.

- r5 is an Issue #164 UX slice: choose format + one Save action for P-5, vehicle-document status and work reports; Control №340 wording is unified; report contents/calculations are unchanged.
- r4 is an architecture-only Issue #290 slice: duration-value helpers moved to `src/taxo/duration_values.py`; `main.py` 15,473 → 15,414; behavior and data contracts are unchanged.
- r3 is an architecture-only Issue #290 slice: route-schedule/time helpers moved to `src/taxo/route_schedule.py`; `main.py` 15,580 → 15,473; behavior, DB/schema and storage are unchanged.

## Current release state
- **Stable / Latest:** **10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 unchanged assets, prerelease=false, GitHub Latest; Stable promotion #47826029577 SUCCESS.
- **Previous Stable / rollback:** 10.28-r3.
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
