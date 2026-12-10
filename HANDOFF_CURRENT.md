# HANDOFF_CURRENT — Taxo

**10.12.2026 — Stable/Latest = v10.29-r8. Previous Stable / rollback = v10.29-r1. Новішого Current Test немає. Stable promotion, документація та recovery #63 — CLOSED / COMPLETE.**

## Що фактично є
- Stable/Latest: `v10.29-r8`, exact immutable product source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, exactly 8 clean Stable assets, prerelease=false, GitHub Latest.
- Previous Stable / rollback: `v10.29-r1`.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r8`.
- Current Test: новішої за Stable r8 тестової ревізії немає.
- Stable promotion PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`; publisher #48631111429 / run #159 SUCCESS.
- Tag/source не пересувались; продукт не перебудовувався. 7 package assets зберегли ID/SHA-256; checksum manifest перевиданий лише через clean Stable filenames.
- Exact-source product proof: START 2007/2007 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Issues #164, #290 and #556 remain OPEN and separate.

## 10.29-r8 — що входить у Stable
- `schedule_audit_day_status_text` винесено з `main.py` до `src/taxo/schedule_audit_values.py`; історичний доступ збережено.
- `main.py` 14 968 → **14 957** рядків.
- UI, DB/schema, plan/fact, часові розрахунки/звіти, storage/backup, офіційні форми та дані користувача не змінені.
- Test recovery #62 — CLOSED / COMPLETE; Drive #62 final 10/10 exact PASS.

## Stable recovery #63 — CLOSED / COMPLETE
- Public Stable docs PR #938 merged as `a460214baf4b4ce16a3275f40f8a62fa09d2f5cb`; exactly 105 living Markdown files synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs validation #48633007773 SUCCESS.
- Stable description PR #939 merged as `89e371b89d972cbfe9a61d34da1669724d177bb6`; publisher #48637732330 / run #160 SUCCESS.
- Drive checkpoint #63: `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` / `1n-bXQLsord8s4dSuKDmwb9HLCCdOaKWM`; historical #62 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First and repeated source-vs-Drive read-backs passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 615/615, HANDOFF 23/23, PROJECT_STATE 551/551, WORKLOG 2604/2604, CHECKPOINT 22/22, RELEASE_INDEX 127/127, PRODUCT_STATUS 326/326, START_HERE 89/89, README 288/288, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes Stable recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #63 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r8; Previous Stable / rollback remains v10.29-r1; there is no newer Current Test.

## Наступна дія
Stable recovery #63 is closed. Refresh the five post-marker recovery documents in the same Drive #63 and perform the final 10/10 evidence read-back. After that, reconcile live GitHub before choosing the next bounded product task.
