# CHECKPOINT_CURRENT — Taxo

**09.12.2026 — Current Test 10.29-r7 published / exact-source GREEN; recovery #61 IN PROGRESS.**

## Release state
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`; 8 clean Stable assets; unchanged.
- Current Test: `v10.29-r7`, exact source/tag target `37746c603665ba10be3bd238f595f7d832c35753`; exactly 8 assets; prerelease=true.
- `.release/full-current = 10.29-r7`; `.release/stable-current = 10.29-r1`.

## r7 evidence
- START #48406398384 — **1999/1999 PASS**.
- Windows #48406398378 — SUCCESS; Defender + integrity PASS.
- Windows 7 #48406398437 — SUCCESS; Defender + integrity PASS.
- macOS #48406400464 — Intel + ARM SUCCESS.
- Publisher #48409222176 / run #157 — SUCCESS.
- `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` → `src/taxo/ui_input_values.py`; `main.py` 15 004 → 14 968; behavior unchanged.

## Recovery #61
- Multilingual living docs: synchronization across UA/EN/DE/ES/FR/KO/JA/zh-CN is being completed in this docs-only change.
- Next: create separate `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` Drive folder with exactly 10 standard recovery documents.
- Then full source-vs-Drive 10/10 exact read-back, TAXO_PROFILE refresh, repeated 10/10, public CLOSED marker and final post-marker mirror.
- Historical #60 remains immutable.
- No next product-code revision and no Stable promotion before recovery #61 closes.