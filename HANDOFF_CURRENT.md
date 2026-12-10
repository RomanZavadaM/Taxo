# HANDOFF_CURRENT — Taxo

**10.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r8. Product, multilingual documentation and recovery #62 are CLOSED / COMPLETE. Stable is unchanged.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r8`, exact immutable source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r1`.
- Issues #164, #290 and #556 remain OPEN and separate.

## 10.29-r8 — що зроблено
- `schedule_audit_day_status_text` винесено з `main.py` до `src/taxo/schedule_audit_values.py`; історичний доступ `main.schedule_audit_day_status_text` збережено.
- `main.py` 14 968 → **14 957** рядків.
- UI, DB/schema, plan/fact, часові розрахунки/звіти, storage/backup, офіційні форми та дані користувача не змінювалися.
- Exact-source START **2007/2007 PASS**; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Publisher #48566023401 / run #158 SUCCESS; `v10.29-r8` має рівно 8 assets і exact target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`.

## Recovery #62 — CLOSED / COMPLETE
- Public multilingual docs PR #935 merged as `b5e9d36815ce3448a0d2ef194c9b6a8e5e6a2701`; exactly 105 living Markdown files synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs validation #48601145252 SUCCESS.
- Drive checkpoint #62: `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` / `1fgwniOwr8AgFfc9FZ8SSwR32clGWN95g`; historical #61 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence and refreshed in #62.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 573/573, HANDOFF 23/23, PROJECT_STATE 541/541, WORKLOG 2587/2587, CHECKPOINT 18/18, RELEASE_INDEX 127/127, PRODUCT_STATUS 326/326, START_HERE 89/89, README 296/296, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #62 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r8; no Stable promotion is authorized.

## Попередня контрольна точка
- 10.29-r7 recovery #61 is CLOSED / COMPLETE; Drive folder `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` remains immutable.

## Наступна дія
Recovery #62 is closed. Refresh the five post-marker recovery documents in the same Drive #62 and perform the final 10/10 evidence read-back. After that, reconcile live GitHub again before choosing the next bounded product task. Do not promote r8 to Stable without explicit owner approval.
