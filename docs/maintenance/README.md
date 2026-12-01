# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, 8 canonical assets; publisher #46639423269 SUCCESS.
- **r10 exact proof:** START #46638430057 — 1835/1835 PASS; Windows #46638429997; Win7 #46638429939; macOS #46638429926 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Inventory r9](INVENTORY_DOCUMENT_SOURCES_v10.26-r9.md)
- [Inventory r8](INVENTORY_DOCUMENT_SOURCES_v10.26-r8.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 починає поступове розділення великих Python-файлів без зміни поведінки. Перший slice виніс одометр/пробіг шляхівки з `main.py` у `waybill_odometer.py`; `main.py` зменшився 15 738 → 15 617 рядків, а regression забороняє непомітне повернення цього блоку або зростання понад post-extraction budget.

Issue #289 завершений після fresh inventory: нових реальних file-bearing source domains не знайдено. r9 `stoir_request_document`, r8 `stoir_document`, r7 `tachograph_scan` та r5/r6 джерела лишаються без змін. Generated `Output` не індексується як synthetic source family.

Stable r4 продовжує визначати прийняту ТЦК-модель many-to-many. Automatic OCR/AI APPLY, external integrations і physical source-file resort лишаються окремими рішеннями.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
