# HANDOFF_CURRENT — Taxo

**10.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r8. Product published and exact-source verified; multilingual documentation/recovery #62 are IN PROGRESS. Stable is unchanged.**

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

## Recovery #62 — IN PROGRESS
- Exactly 105 living docs are being synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Next: merge and validate docs-only PR, then create separate Drive checkpoint `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` with exactly 10 standard recovery documents.
- Required closeout: first source-vs-Drive **10/10 exact** → private TAXO_PROFILE refresh → repeated **10/10 exact** → public CLOSED marker → final same-folder mirror/read-back evidence.
- Historical recovery #61 remains unchanged.
- Do not start the next product-code revision and do not promote r8 to Stable before recovery #62 closes.

## Попередня контрольна точка
- 10.29-r7 recovery #61 is CLOSED / COMPLETE; Drive folder `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` remains immutable.

## Наступна дія
Complete r8 multilingual docs → validate → Drive checkpoint #62 → 10/10 exact read-backs → private profile refresh → public recovery close. No Stable promotion without explicit owner approval.
