# Аудит локалізації Taxo 10.27-r3

**Дата:** 01.12.2026  
**Issue:** #769  
**Stable/Latest під час розробки:** 10.27-r1  
**Current Test до r3:** 10.27-r2

## Мета
Відновити локалізацію як системну функцію Taxo, а не як набір перекладених README. Підтримувані локалі: **uk/en/de/es/fr/ko/ja/zh-CN**.

## Runtime
- центральний `src/taxo/localization.py`;
- built-in catalog `localization_catalogs.py`;
- перемикач мови в меню через `localization_feature.py`;
- мова зберігається в settings і застосовується після restart;
- перекладаються Tk/ttk labels/buttons/menu/notebook/tree headings/window titles/messagebox/filedialog/simpledialog;
- переклад є **display-only**.

## Захист даних
Українські business values лишаються канонічними. Для Combobox з persisted choices використовується display↔canonical mapping: користувач бачить переклад, але `.get()` / `StringVar.get()` повертають канонічне значення перед записом. Schema, plan/fact, user files та official Ukrainian output forms не мігруються.

## Installer
Windows і Windows 7 Inno Setup мають 8 мов:
- Ukrainian;
- English;
- German;
- Spanish;
- French;
- Korean;
- Japanese;
- Simplified Chinese.

Custom captions для ярлика/запуску переведені на стандартні language-aware Inno messages.

## Документація
Окрім коротких README, створено повні current-doc trees для 7 не-UA мов. Кожне дерево містить 14 файлів:
- README;
- SYSTEM_OVERVIEW;
- PRODUCT_STATUS;
- DATA_MODEL_AND_STORAGE;
- DOCUMENT_STORAGE_AND_AI_CLASSIFICATION;
- LEGAL_AND_COPYRIGHT;
- QUICK_START;
- USER_MANUAL;
- ADMIN_GUIDE;
- PERSONNEL_GUIDE;
- REPORTS_GUIDE;
- OPERATIONS_STOIR_GUIDE;
- TACHOGRAPH_GUIDE;
- TROUBLESHOOTING.

Разом regression вимагає **98 локалізованих current-doc files**. Історичні WORKLOG/release notes/audits не переписуються заднім числом.

## Regression gates
- exact 8-locale registry;
- core navigation translation for every non-UA locale;
- immutable Stable marker 10.27-r1;
- canonical business values remain Ukrainian;
- Combobox display↔canonical guard;
- START package contains localization modules;
- installer declares all 8 languages;
- 98 localized docs exist and decode as UTF-8;
- CJK markers are present;
- isolated runtime Tk smoke checks Chinese button text and canonical Combobox return value.

## Ручний gate перед прийманням
На Windows перевірити:
1. кожну з 8 мов у головному shell;
2. Personnel / Vehicles / Worktime / Schedules / Documents / Tachograph / Reports;
3. кілька deep dialogs: STOIR, TCC, templates, document catalog;
4. зміну мови → restart;
5. після роботи іншою мовою повторно відкрити записи українською і переконатися, що persisted values не перекладені;
6. installer language selection, особливо ko/ja/zh-CN.

Stable не рухати без прямого рішення власника.
