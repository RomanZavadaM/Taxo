# HANDOFF_CURRENT — Taxo

**09.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r7. Product published and exact-source verified; multilingual documentation is being synchronized; recovery #61 is IN PROGRESS.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r7`, exact immutable source/tag target `37746c603665ba10be3bd238f595f7d832c35753`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r7`; `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164, #290 and #556 remain OPEN and separate.

## 10.29-r7 — що зроблено
- Один вузький behavior-preserving крок Issue #290.
- `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` винесено з `main.py` до `src/taxo/ui_input_values.py`.
- Історичний доступ `main.<name>` збережено import/re-export.
- `main.py` зменшено з 15 004 до **14 968** рядків.
- UI, DB/schema, plan/fact, розрахунки/звіти, storage/backup, офіційні форми та дані користувача не змінювалися.

## Перевірка і публікація
- exact-source START #48406398384 — **1999/1999 PASS**.
- Windows #48406398378 — SUCCESS; Defender + post-scan integrity PASS.
- Windows 7 #48406398437 — SUCCESS; Defender + post-scan integrity PASS.
- macOS #48406400464 — Intel + Apple Silicon SUCCESS.
- Publisher #48409222176 / run #157 — **SUCCESS**.
- Publisher pinned exact source `37746c603665ba10be3bd238f595f7d832c35753`, created `v10.29-r7` as prerelease with exactly 8 assets and validated the tag target.
- Stable/Latest remains `v10.29-r1`; promotion was not performed.

## Recovery
- #54–#60 remain historical CLOSED / COMPLETE checkpoints.
- New separate recovery #61 for Current Test 10.29-r7 is **IN PROGRESS**.
- Public living documents are being synchronized in UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Drive checkpoint #61 and full 10/10 source-vs-Drive exact read-back are still required.
- Historical #60 must remain unchanged.

## Наступна дія
Complete multilingual docs → separate Drive checkpoint #61 → 10/10 exact read-back → private TAXO_PROFILE refresh → repeated 10/10 → public recovery CLOSED marker. Do not start the next product-code revision and do not promote r7 to Stable without explicit owner approval.