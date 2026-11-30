# Документація Taxo

## Актуальний стан — 30.11.2026

- **Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, exact immutable product target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, 8 canonical assets; publisher #46474095549 — SUCCESS.
- **Final exact-source r7 CI:** START #46471877930, Windows #46471878052, Win7 #46471878583, macOS #46471878116 — SUCCESS; Defender/integrity PASS.
- **Stable / Latest:** r4 не змінювався; r7 лишається Test/prerelease.

r7 продовжує Issue #289: до єдиного read-only каталогу додано тахографічні скани за stable `discs.id` без переносу або дублювання source-файлів; «Перейти до джерела» фокусує exact тахокарту без запуску автоматичного розпізнавання.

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
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
