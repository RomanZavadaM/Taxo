# Maintenance / контрольні матеріали Taxo

**Stable/Latest:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 canonical assets, prerelease=false, GitHub Latest. Promotion PR #701 / publisher #46299110501 — SUCCESS.

**Current Test:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets, prerelease=true; in-place edit of TCC assignment validity dates/note.

**Previous Stable / rollback:** [10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

r7 не змінює бізнес-правила наказів. Вона додає наскрізний live-control «Учасники / ТЗ»: add/edit/remove синхронізують відкритий preview, DOCX/PDF звіряються з frozen participant snapshot, history та full backup/restore зберігають identity/role/note/snapshot/sequence.

Stable/Latest = 10.26-r1; Current Test = 10.26-r2. У r2 чинне TCC-закріплення редагується кнопкою «Редагувати…» або подвійним кліком: строки/примітка змінюються без remove + re-add, робоча пара водій↔ТЗ лишається окремою. Issue #237 OPEN до ручного owner acceptance. Unified document storage ще не починається.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
