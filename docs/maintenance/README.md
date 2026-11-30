# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), prerelease=true, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`, 8 assets; publisher #46443441180 SUCCESS.
- **r5 publish proof:** exact-main START #46415744015; Windows #46415744040; Win7 #46415744087; macOS #46415744133 — SUCCESS; Defender/integrity PASS; publisher #46418443473 — SUCCESS.

- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #289

r5 додає read-only індексацію кореспонденції, документів працівників і документів ТЗ до єдиного каталогу без переносу або дублювання source-файлів. «Мої папки» лишаються логічними; integrity контрольованих копій не послаблюється.

Stable r4 продовжує визначати прийняту ТЦК-модель many-to-many. r5 не змінює plan/fact, ТЦК-правила, робочий час або формули звітів.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
