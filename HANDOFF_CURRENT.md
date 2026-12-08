# HANDOFF_CURRENT — Taxo

**08.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r5. Product, multilingual documentation and recovery #59 are CLOSED / COMPLETE.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r5`, exact immutable source/tag target `f56c4dce5976874676e739f78ab06ea792509819`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r5`.
- `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164/#290/#556 remain OPEN.

## 10.29-r5 — що зроблено
- Issue #290 bounded architecture-only slice.
- `parse_hours`, `duration_minutes`, `segment_duration`, `_interval_overlap_minutes` moved from `main.py` to `src/taxo/clock_durations.py`.
- Historical `main.<name>` access preserved by import/re-export.
- `main.py` 15 041 → **15 018** lines.
- No UI/navigation, DB/schema, plan/fact, report calculation/content, storage/backup, official forms or user-data behavior changed.

## Перевірка і публікація
- Exact-source START #48148907593 — **1983/1983 PASS**.
- Windows #48148907747 — SUCCESS; Defender/integrity PASS.
- Windows 7 #48148907497 — SUCCESS; Python 3.8 + Defender/integrity PASS.
- macOS #48148907534 — Intel + ARM SUCCESS.
- Publisher #48155254833 / run #155 — **SUCCESS**.
- Release read-back: `v10.29-r5`, prerelease=true, exactly 8 assets, tag target exactly `f56c4dce5976874676e739f78ab06ea792509819`.
- Stable/Latest read-back remains `v10.29-r1`.
- One publisher-preflight macOS Intel runner stalled; a comment-only retry cancelled it and the fresh run passed. Product source was unchanged.

## Recovery history
- #54 Stable 10.29-r1 — CLOSED / COMPLETE.
- #55 Stable 10.29-r1 asset-name maintenance — CLOSED / COMPLETE.
- #56 Current Test 10.29-r2 — CLOSED / COMPLETE.
- #57 Current Test 10.29-r3 — CLOSED / COMPLETE.
- #58 Current Test 10.29-r4 — CLOSED / COMPLETE.
- #59 Current Test 10.29-r5 — **CLOSED / COMPLETE**.
- Drive folder: `59_CURRENT_DOCS_2026-12-08_10.29-r5_TEST` / `1SKM3J1YHE8CVxBc2_xfJR3tPXjW0uHLP`.
- Exactly 10 standard recovery documents.
- First full read-back: **10/10 exact PASS**.
- After private TAXO_PROFILE refresh, repeated full read-back: **10/10 exact PASS**.
- Repeated counts: TAXO_PROFILE **440/440**, HANDOFF **34/34**, PROJECT_STATE **474/474**, WORKLOG **2523/2523**, CHECKPOINT **32/32**, RELEASE_INDEX **124/124**, PRODUCT_STATUS **302/302**, START_HERE **89/89**, README **276/276**, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION **274/274**.
- Historical checkpoints are immutable and are not reused.

## Наступна одна дія
Fresh-reconcile from `START_HERE.md` before the next bounded product slice. Do not promote r5 to Stable without explicit owner approval.
