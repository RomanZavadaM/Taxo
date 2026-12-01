# Документація Taxo

## Актуальний стан — 01.12.2026

- **Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), exact product source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.27-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r2), exact source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`, 8 assets, prerelease=true; START 1843/1843 + Windows/Win7/macOS + Defender/integrity PASS.
- **Exact-source r1 CI:** START #46646174114 — 1839/1839 PASS; Windows #46646174016 — SUCCESS; Win7 #46646173968 — SUCCESS; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** 10.26-r4.

r1 — architecture-only slice Issue #290: `waybill_date_range_label` і `waybill_time_label` винесено з `main.py` у `src/taxo/waybill_datetime.py`; `main.py` зменшився 15 617 → 15 597 рядків без зміни бізнес-поведінки. r10 odometer extraction лишається попереднім завершеним slice.

Канонічна мова бізнес-значень і первинної документації — **українська**. Лінія **10.27-r3** додає display-only інтерфейс і Windows/Windows 7 installer для **uk/en/de/es/fr/ko/ja/zh-CN**. Переклад не змінює persisted SQLite values, plan/fact або файли користувача. Актуальна користувацька й адміністративна документація підтримується всіма мовами проєкту; мовний індекс: [docs/i18n](i18n/README.md).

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
- [Release notes 10.27-r1](releases/RELEASE_NOTES_v10.27-r1.md)
- [Release notes 10.26-r10](releases/RELEASE_NOTES_v10.26-r10.md)
- [Release notes 10.26-r9](releases/RELEASE_NOTES_v10.26-r9.md)
- [Release notes 10.26-r8](releases/RELEASE_NOTES_v10.26-r8.md)
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
