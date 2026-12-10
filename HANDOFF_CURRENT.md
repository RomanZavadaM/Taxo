# HANDOFF_CURRENT — Taxo

**10.12.2026 — Stable/Latest = v10.29-r8. Previous Stable / rollback = v10.29-r1. Новішого Current Test немає. Stable promotion завершений; документація Stable та recovery #63 — IN PROGRESS.**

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

## Stable recovery #63 — IN PROGRESS
- Exactly 105 living docs are being synchronized to Stable/Latest r8 across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- After docs merge: create separate Drive checkpoint `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` with exactly 10 standard recovery documents.
- Required closeout: first 10/10 exact → private TAXO_PROFILE refresh → repeated 10/10 → public CLOSED marker → final same-folder 10/10.
- Historical #62 remains unchanged.

## Наступна дія
Finish Stable docs/recovery #63. Do not start the next product revision before this recovery closes.
