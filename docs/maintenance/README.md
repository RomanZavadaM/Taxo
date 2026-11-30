# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, exact target `a4e135f5a620b131d981649090dd31f7da731103`, 8 assets; publisher #46495365505 SUCCESS.
- **r8 final proof:** START #46493101879 — 1823/1823; Windows #46493100956; Win7 #46493100866; macOS #46493101025 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Inventory r8](INVENTORY_DOCUMENT_SOURCES_v10.26-r8.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #289

r8 продовжує Issue #289: СТОІР отримав реальні source-owned documents для записаного факту ТО/ремонту, а каталог — один read-only source `stoir_document` зі stable ID та exact source navigation. Generated `Output` не індексується як новий файловий домен; r5/r6/r7 source families лишаються без дублювання.

Stable r4 продовжує визначати прийняту ТЦК-модель many-to-many. r7 не змінює plan/fact, ТЦК-правила, робочий час або формули звітів.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
