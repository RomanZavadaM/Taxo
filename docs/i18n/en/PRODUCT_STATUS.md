# Taxo product status

**Stable / Latest:** 10.27-r4, exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged canonical assets, prerelease=false, GitHub Latest. START 1876/1876, Windows/Win7/macOS and Defender/integrity passed; promotion publisher #47096686322 succeeded. **Current Test:** no newer separate prerelease. Previous Stable / rollback: v10.27-r1.

## 10.27-r4 order participant guard
- before saving a role/note, Taxo re-checks the active order;
- a stale edit dialog cannot write to the previous order after the register selection changes;
- existing add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore coverage remains;
- no DB/schema, plan/fact, storage or frozen participant snapshot change;
- Issue #553 is closed as completed after explicit owner acceptance.

## Current functional state
Taxo includes personnel and driver records, working-time planning and fact, routes and waybills, orders, correspondence, briefings/internships, vehicle records and document control, STOIR, analogue tachograph work, reports, document storage and workspace backup/restore.

The unified document catalog presents existing source-owned files without creating a second physical document database. OCR/AI follows ANALYZE → PROPOSE → REVIEW → explicit APPLY; no automatic APPLY, duplicate merging or physical resorting is enabled.

TCC vehicle assignments are many-to-many: one employee may be assigned to several vehicles; a vehicle may have zero, one or several TCC employees. Operational driver↔vehicle assignment remains separate.

## Localization
Runtime UI and Windows/Windows 7 installers support uk/en/de/es/fr/ko/ja/zh-CN. Localization is display-only: persisted canonical business values, arbitrary user/entity data and official Ukrainian output forms are not silently rewritten or translated.
