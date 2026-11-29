# Maintenance / контрольні матеріали Taxo

**Stable/Latest:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 canonical assets, prerelease=false, GitHub Latest. Promotion PR #706 / publisher #46307587812 — SUCCESS.

**Current Test:** [10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3), exact product source `9bc49065483b26a58064ce6f632bc82751018504`, 8 canonical assets, prerelease=true.

**Previous Stable / rollback:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

r7 не змінює бізнес-правила наказів. Вона додає наскрізний live-control «Учасники / ТЗ»: add/edit/remove синхронізують відкритий preview, DOCX/PDF звіряються з frozen participant snapshot, history та full backup/restore зберігають identity/role/note/snapshot/sequence.

Stable/Latest = 10.26-r2; Current Test = 10.26-r3. У r3 persisted ТЦК-закріплення мусить діяти на дату відомості, а export own/balance ТЗ без працівника блокується. Issue #710 OPEN до ручного приймання. У r2 чинне TCC-закріплення редагується кнопкою «Редагувати…» або подвійним кліком: строки/примітка змінюються без remove + re-add, робоча пара водій↔ТЗ лишається окремою. Issue #237 CLOSED / completed. Unified document storage ще не починається.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
