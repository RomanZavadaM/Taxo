# Taxo product status

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r3, exact product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, 8 canonical assets, prerelease=true; publisher #46969384618 succeeded. Issue #769 product scope is integrated; recovery closeout is in progress.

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

After r3 is fully released and recovered, development may return to small behavior-preserving architecture slices under Issue #290.
