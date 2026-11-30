# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, exact target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, 8 assets; publisher #46474095549 SUCCESS.
- **r7 final proof:** START #46471877930; Windows #46471878052; Win7 #46471878583; macOS #46471878116 — SUCCESS; Defender/integrity PASS; publisher #46474095549 — SUCCESS.

- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #289

r7 продовжує Issue #289: read-only каталог додатково індексує тахографічні скани за stable `discs.id`, не переносить bytes з `Data/TachographScans` і має exact source navigation без запуску auto-recognition. r5/r6 джерела correspondence / employee / vehicle лишаються без змін.

Stable r4 продовжує визначати прийняту ТЦК-модель many-to-many. r7 не змінює plan/fact, ТЦК-правила, робочий час або формули звітів.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
