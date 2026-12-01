# PROJECT_STATE — Taxo

**01.12.2026: Stable/Latest = 10.26-r4; Current Test = v10.27-r1, prerelease=true, 8 canonical assets, exact product target `2aed24532792c5c94a6a235ab69961891f1e30da`.**

## Stable / Latest
- `v10.26-r4`; exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- 8 assets; prerelease=false; GitHub Latest.
- Stable marker `10.26-r4`; no movement in r1.

## Current Test — 10.27-r1
- exact source/tag target `2aed24532792c5c94a6a235ab69961891f1e30da`;
- PR #761; trigger PR #762 → `76a201062279bdb482a89131d122304981fca2e7`;
- START #46646174114 — **1839/1839 PASS**;
- Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS;
- Defender/integrity PASS;
- publisher #46648148140 SUCCESS;
- prerelease=true; 8 assets; full marker `10.27-r1`.

## Architecture / Issue #290
Fresh inventory before r1: `main.py` 15 617; `personnel_v91.py` 3 817; `correspondence_ui.py` 2 415; `document_catalog_ui.py` 2 026; `tachograph.py` 1 581.

Completed:
- r10: odometer/mileage → `src/taxo/waybill_odometer.py`; main 15 738 → 15 617.
- r1: waybill date/time labels → `src/taxo/waybill_datetime.py`; main 15 617 → 15 597.

No big-bang rewrite, no business feature mixed in, compatibility re-export preserved, no schema/plan-fact/storage/user-data change. Regression no-growth budget: `15597`. Route schedule parser remains deferred until shared `time_to_minutes` dependency is resolved without duplication.

## Document/storage boundary
Issue #289 CLOSED. Existing source families, backup/restore and OCR/AI ANALYZE → PROPOSE → REVIEW → explicit APPLY boundaries are unchanged. Generated `Output` is not a source family merely because a file exists.

## Historical rollback invariants
- Taxo 10.3 / `v10.3` remains an immutable historical rollback checkpoint.
- Exact immutable source: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Historical release metadata is not rewritten by current Stable/Test changes.

## Recovery r1 — OPEN
Product and release are complete. Public docs → private profile → new Drive 10-document checkpoint/read-back → final closeout. No 10.27-r2 before CLOSED / COMPLETE.
