# Документація Taxo

## Актуальний стан — 30.11.2026

- **Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current main:** Taxo **10.26-r5**, інтеграційний commit `61cf2e6f7cbf28fe8673d02825f204b5d388586e`.
- **Перевірений r5 product candidate:** `6b35349c4593e648d6ae089c8aacbb0468b701fb` — START **1801/1801 PASS**, Windows/Win7/macOS SUCCESS, Defender/integrity PASS.
- **Опублікований Current Test:** окремого `v10.26-r5` prerelease ще немає; завантажуваним перевіреним випуском лишається Stable r4.

r5 починає Issue #289: єдиний read-only каталог додатково індексує кореспонденцію, документи працівників і документи ТЗ без переносу або дублювання source-файлів.

Головна мова застосунку й повної документації — **українська**. Публічний короткий README додатково перекладений [англійською, німецькою, іспанською, французькою, корейською та японською](i18n/README.md). Ці переклади не означають локалізований UI: інтерфейс Taxo зараз український; Windows installer підтримує українську та English.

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
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
