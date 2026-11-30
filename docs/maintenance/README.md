# Maintenance / контрольні матеріали Taxo

**Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest. Promotion PR #722 / publisher #46393378846 — SUCCESS.

**Current Test:** новішого Test після Stable 10.26-r4 немає.

**Previous Stable / rollback:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Захист функцій](FUNCTION_PRESERVATION_FULL_COVERAGE_2026-11-19.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

r7 не змінює бізнес-правила наказів. Вона додає наскрізний live-control «Учасники / ТЗ»: add/edit/remove синхронізують відкритий preview, DOCX/PDF звіряються з frozen participant snapshot, history та full backup/restore зберігають identity/role/note/snapshot/sequence.

Stable/Latest = 10.26-r4; новішого Current Test немає. r4 закриває гнучке ТЦК-закріплення: один працівник на кілька ТЗ; ТЗ може мати 0/1/кілька працівників; ТЗ без працівника лишається у відомості.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY і physical attachment purge лишаються окремими рішеннями. Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
