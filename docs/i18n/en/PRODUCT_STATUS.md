# Taxo product status

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r4, exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 canonical assets, prerelease=true; publisher #47074674630 succeeded. Issue #553 r4 guard is integrated; manual owner acceptance is still required.

## 10.27-r4 order participant guard
- before saving a role/note, Taxo re-checks the active order;
- a stale edit dialog cannot write to the previous order after the register selection changes;
- existing add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore coverage remains;
- no DB/schema, plan/fact, storage or frozen participant snapshot change;
- Stable remains 10.27-r1.

## Current functional state
Taxo includes personnel and driver records, working-time planning and fact, routes and waybills, orders, correspondence, briefings/internships, vehicle records and document control, STOIR, analogue tachograph work, reports, document storage and workspace backup/restore.

The unified document catalog presents existing source-owned files without creating a second physical document database. OCR/AI follows ANALYZE → PROPOSE → REVIEW → explicit APPLY; no automatic APPLY, duplicate merging or physical resorting is enabled.

TCC vehicle assignments are many-to-many: one employee may be assigned to several vehicles; a vehicle may have zero, one or several TCC employees. Operational driver↔vehicle assignment remains separate.

## 10.27-r3 localization candidate
- runtime UI: uk/en/de/es/fr/ko/ja/zh-CN;
- persistent language selector, applied after restart;
- display↔canonical mapping for persisted choices;
- Windows and Windows 7 installer in the same eight languages;
- current user/admin/system documentation in all project languages;
- Stable marker remains 10.27-r1 until explicit owner approval.

After r4 recovery is fully closed, development may continue with the next bounded functional slice; Issue #290 remains the architectural constraint against moving new code back into main.py.
