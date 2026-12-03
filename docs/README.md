# Документація Taxo

## Актуальний стан — 03.12.2026

- **Stable / Latest:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** окремої новішої тестової версії немає; наступна вільна кодова ревізія — 10.27-r5.
- **Exact-source r4 CI:** START #47072541871 — 1876/1876 PASS; Windows #47072541751 — SUCCESS; Win7 #47072542166 — SUCCESS; macOS #47072541783 — SUCCESS; Defender/integrity PASS.
- **Promotion:** PR #784 → `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 SUCCESS; existing 8 asset IDs/SHA-256 unchanged.
- **Previous Stable / rollback:** 10.27-r1.

r4 завершує прийнятий власником slice **Накази → Учасники / ТЗ**: stale edit dialog більше не може записати роль/примітку в попередній наказ після зміни active order. Issue #553 закрито як completed.

Канонічна мова бізнес-значень і первинної документації — **українська**. Stable 10.27-r4 має display-only runtime UI та Windows/Windows 7 installer для **uk/en/de/es/fr/ko/ja/zh-CN**. Переклад не змінює persisted SQLite values, plan/fact, довільні дані користувача або офіційні українські вихідні форми. Актуальна користувацька й адміністративна документація підтримується всіма мовами проєкту; мовний індекс: [docs/i18n](i18n/README.md).

## Користувацькі довідки
- [Короткий старт](guides/QUICK_START.md)
- [Повна інструкція користувача](guides/USER_MANUAL.md)
- [Адміністрування, workspace і backup](guides/ADMIN_GUIDE.md)
- [Персонал](guides/PERSONNEL_GUIDE.md)
- [Звіти й друк](guides/REPORTS_GUIDE.md)
- [Експлуатація та СТОІР](guides/OPERATIONS_STOIR_GUIDE.md)
- [Тахограф](guides/TACHOGRAPH_GUIDE.md)
- [Типові проблеми](guides/TROUBLESHOOTING.md)

## Система і дані
- [Огляд системи](SYSTEM_OVERVIEW.md)
- [Модель даних і зберігання](DATA_MODEL_AND_STORAGE.md)
- [Збереження документів та AI-класифікація](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Стан продукту](PRODUCT_STATUS.md)

## Розробка / recovery
- [START_HERE](../START_HERE.md)
- [HANDOFF_CURRENT](../HANDOFF_CURRENT.md)
- [PROJECT_STATE](../PROJECT_STATE.md)
- [Release index](releases/RELEASE_INDEX.md)
- [Release notes 10.27-r4 — Stable](releases/RELEASE_NOTES_v10.27-r4.md)
- [Release notes 10.27-r3](releases/RELEASE_NOTES_v10.27-r3.md)
- [Release notes 10.27-r2](releases/RELEASE_NOTES_v10.27-r2.md)
- [Release notes 10.27-r1](releases/RELEASE_NOTES_v10.27-r1.md)
- [Release notes 10.26-r10](releases/RELEASE_NOTES_v10.26-r10.md)
- [Release notes 10.26-r9](releases/RELEASE_NOTES_v10.26-r9.md)
- [Release notes 10.26-r8](releases/RELEASE_NOTES_v10.26-r8.md)
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
