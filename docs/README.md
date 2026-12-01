# Документація Taxo

## Актуальний стан — 01.12.2026

- **Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, exact immutable product target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, 8 canonical assets; publisher #46639423269 — SUCCESS.
- **Final exact-source r10 CI:** START #46637419029 — 1835/1835 PASS; Windows #46637419044 — SUCCESS; Win7 #46637418941 — SUCCESS; macOS #46637418969 — SUCCESS; Defender/integrity PASS.
- **Stable / Latest:** r4 не змінювався; r10 лишається Test/prerelease.

r10 — перший behavior-preserving architecture slice Issue #290: `main.py` зменшено 15 738 → 15 617 рядків, а одометр/пробіг шляхівки винесено в `waybill_odometer.py` без зміни schema, plan/fact або зовнішнього API. Issue #289 закритий completed після fresh inventory; generated/export `Output` не стає джерелом каталогу лише через факт створення файла.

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
- [Release notes 10.26-r10](releases/RELEASE_NOTES_v10.26-r10.md)
- [Release notes 10.26-r9](releases/RELEASE_NOTES_v10.26-r9.md)
- [Release notes 10.26-r8](releases/RELEASE_NOTES_v10.26-r8.md)
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
