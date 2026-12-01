# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), prerelease=true, exact target `c2e3b26c0c7a172ce697886930f8a5135eebe722`, 8 canonical assets; publisher #46610755341 SUCCESS.
- **r9 exact proof:** START #46608734785 — 1831/1831 PASS; Windows #46608734640; Win7 #46608734649; macOS #46608734653 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Inventory r9](INVENTORY_DOCUMENT_SOURCES_v10.26-r9.md)
- [Inventory r8](INVENTORY_DOCUMENT_SOURCES_v10.26-r8.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #289

r9 додає реальні source-owned файли exact заявки на несправність/ремонт і read-only source `stoir_request_document` з exact source navigation. r8 `stoir_document`, r7 `tachograph_scan` та r5/r6 domain sources збережені.

Generated `Output` не індексується як новий файловий домен. Новий r9-код рознесено по тематичних модулях; `main.py` отримав лише номер версії.

Stable r4 продовжує визначати прийняту ТЦК-модель many-to-many. Automatic OCR/AI APPLY, external integrations і physical source-file resort лишаються окремими рішеннями.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
