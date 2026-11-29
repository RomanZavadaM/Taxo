# Maintenance / контрольні матеріали Taxo

**Stable/Latest:** [10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 canonical assets, prerelease=false, GitHub Latest. Promotion PR #694 / publisher #46289575653 — SUCCESS.

**Current Test:** [10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets, prerelease=true.

**Previous Stable:** [10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

r7 не змінює бізнес-правила наказів. Вона додає наскрізний live-control «Учасники / ТЗ»: add/edit/remove синхронізують відкритий preview, DOCX/PDF звіряються з frozen participant snapshot, history та full backup/restore зберігають identity/role/note/snapshot/sequence.

Stable/Latest = 10.25-r10. Лінія включає окреме TCC-закріплення та атомарне застосування державних XLSX/Дії. Після ручного приймання 29.11 Issue #237 лишається OPEN через UX: TCC-працівника треба редагувати безпосередньо в контексті вибраного авто; це 10.26-r1. Unified document storage ще не починається.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
