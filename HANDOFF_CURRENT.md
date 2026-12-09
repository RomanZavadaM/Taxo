# HANDOFF_CURRENT — Taxo

**09.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r7. Product, multilingual documentation and recovery #61 are CLOSED / COMPLETE. Stable is unchanged.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r7`, exact immutable source/tag target `37746c603665ba10be3bd238f595f7d832c35753`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r7`; `.release/stable-current = 10.29-r1`.
- Issues #164, #290 and #556 remain OPEN and separate.

## 10.29-r7 — що зроблено
- `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` винесено з `main.py` до `src/taxo/ui_input_values.py`; історичний доступ `main.<name>` збережено.
- `main.py` 15 004 → **14 968** рядків.
- UI, DB/schema, plan/fact, розрахунки/звіти, storage/backup, офіційні форми та дані користувача не змінювалися.
- START **1999/1999 PASS**; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Publisher #48409222176 / run #157 SUCCESS; `v10.29-r7` має рівно 8 assets і exact target `37746c603665ba10be3bd238f595f7d832c35753`.

## Recovery #61 — CLOSED / COMPLETE
- Public multilingual docs PR #929 merged as `ca1e3f4dcdebb703f656fbddd2a39c29d180a3bf`; exactly 105 living docs synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs validation #48411311640 SUCCESS.
- Separate Drive checkpoint #61: `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` / `10vfWp9ftvuuT4L8_PJIF9mqFbuWHLbsg`; historical #60 unchanged.
- Folder contains exactly 10 standard recovery documents.
- First source-vs-Drive read-back passed **10/10 exact**.
- TAXO_PROFILE was refreshed in the same #61; repeated full read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 532/532; HANDOFF 30/30; PROJECT_STATE 519/519; WORKLOG 2567/2567; CHECKPOINT 19/19; RELEASE_INDEX 126/126; PRODUCT_STATUS 318/318; START_HERE 89/89; README 288/288; storage/AI 274/274.
- This marker closes recovery #61. Post-marker refresh/final read-back in the same folder is evidence only and does not reopen recovery.

## Наступна дія
Finish the post-marker Drive mirror and final 10/10 evidence. Only after that, reconcile live GitHub again and select one next bounded task; do not promote r7 to Stable without explicit owner approval.