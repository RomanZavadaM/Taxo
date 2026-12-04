# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.28-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r2), exact source `22b0a5c01f2945b8ce6716474295a01472d2b25a`, 8 assets, prerelease=true, publisher #47385836304 attempt 2 SUCCESS.
- **r4 exact proof:** START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Defender/integrity PASS.
- **Promotion:** PR #784 → `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 SUCCESS; 8 asset IDs/SHA-256 unchanged.
- **Previous Stable / rollback:** [10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 виніс одометр/пробіг шляхівки з `main.py` у `waybill_odometer.py`. r1 виніс форматування дати/часу шляхівки в `waybill_datetime.py`. `main.py` зменшився 15 738 → 15 617 → **15 597** рядків. Новий regression фіксує ownership/re-export і no-growth budget `15597`.

Issue #289 завершений. Source-owned документні домени r5–r9 і generated `Output` boundaries не змінені. r4 переведено у Stable за прямою командою власника 03.12.2026; r1 збережено як rollback. Issue #553 закрито як completed після owner acceptance.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.

## Docs-only CI policy

Після maintenance #251 звичайні зміни `README/HANDOFF/STATE/WORKLOG/docs/**`, включно з release notes та release index, не запускають повне пакування START, Windows 7 або macOS. Обов'язковий Windows PR check лишається і для docs-only виконує lightweight перевірку документації. Зміни product code, tests, build/release/security inputs або самих workflow лишаються full-CI sensitive.

