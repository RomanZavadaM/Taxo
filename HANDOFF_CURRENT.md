# HANDOFF_CURRENT — Taxo

**08.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r4. Product release published and verified; multilingual docs/recovery close are the active closeout.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r4`, exact immutable source/tag target `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r4`.
- `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164/#290/#556 remain OPEN.

## 10.29-r4 — що зроблено
- Issue #290 bounded architecture-only slice.
- `employee_employed_on` and `employee_name` moved from `main.py` to `src/taxo/personnel_values.py`.
- Historical `main.<name>` access preserved by import/re-export.
- `main.py` 15 057 → **15 041** lines.
- START package preflight requires `src\taxo\personnel_values.py`.
- No UI/navigation, DB/schema, plan/fact, historical-timesheet rules, report calculations/content, storage/backup, official forms or user-data behavior changed.
- Defender signature update now retries only known transient installer/network failures; malware scan and integrity remain mandatory.

## Перевірка і публікація
- Exact-source START #48099377307 — **1975/1975 PASS**.
- Windows #48099377321 — SUCCESS; Defender/integrity PASS.
- Windows 7 #48099377308 — SUCCESS; Python 3.8 + Defender/integrity PASS.
- macOS #48099377400 — Intel + ARM SUCCESS.
- Publisher #48102386525 / run #154 — **SUCCESS**.
- Release read-back: `v10.29-r4`, prerelease=true, exactly 8 assets, tag target exactly `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`.
- Stable/Latest read-back remains `v10.29-r1`.

## Recovery history
- #54 Stable 10.29-r1 — CLOSED / COMPLETE.
- #55 Stable 10.29-r1 asset-name maintenance — CLOSED / COMPLETE.
- #56 Current Test 10.29-r2 — CLOSED / COMPLETE.
- #57 Current Test 10.29-r3 — **CLOSED / COMPLETE**.
- Drive folder: `57_CURRENT_DOCS_2026-12-08_10.29-r3_TEST` / `1XsfA7arlkST_ZWkE_faiVdt0KZ6dKRKl`.
- Exactly 10 standard recovery documents.
- First full read-back: **10/10 exact PASS**.
- After private TAXO_PROFILE refresh, repeated full read-back: **10/10 exact PASS**.
- Repeated counts: TAXO_PROFILE **353/353**, HANDOFF **31/31**, PROJECT_STATE **430/430**, WORKLOG **2486/2486**, CHECKPOINT **31/31**, RELEASE_INDEX **122/122**, PRODUCT_STATUS **284/284**, START_HERE **89/89**, README **260/260**, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION **274/274**.
- Historical checkpoints are immutable and are not reused.

## Наступна одна дія
Complete **10.29-r4 TEST multilingual documentation + new separate recovery checkpoint #58**, exact read-back and private Taxo profile/history refresh. Do not promote r4 to Stable without explicit owner decision and do not start the next product revision before this closeout.
