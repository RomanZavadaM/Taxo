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


## Автоматичний аудит повноти UI

Після первинного центрального шару додано окремий AST-gate `tests/test_v10_27_r3_localization_surface.py`. Він проходить по `main.py`, `taxo_app.py` та всіх `src/taxo/*.py` і перевіряє лише display-boundary: widget `text=`, menu `label=`, заголовки вікон, message/file/simple dialogs та Treeview headings. Довільні business/data literals не вважаються UI автоматично.

Контрольна точка до масового доповнення каталогів: **1942 унікальні видимі UI-рядки / 12726 locale-string випадків** із залишком українського тексту. Після перших великих пакетів точний START-gate на `c13327f3a28936fdcbc022df866af0e40f1d512d` зменшив залишок до **1080 унікальних UI-рядків**. Після цієї точки каталоги додатково суттєво розширені; остаточний результат приймається лише за новим exact-head CI, а не арифметикою кількості рядків каталогу.

Для formatted/f-string текстів gate підставляє нейтральне `TAXO_DYNAMIC_123`. Тому не можна обійти перевірку штучним записом із `{...}`: потрібен реальний phrase-level переклад, який працює і з динамічними значеннями.

## Захист канонічних і користувацьких даних

- Combobox перекладає persisted choices тільки через exact display↔canonical mapping.
- `StringVar.get()` / `Combobox.get()` повертають канонічне українське business value.
- Довільні назви людей, ТЗ, документів та інші Combobox values не проходять phrase-translation.
- Шляхи та URL не перекладаються.
- Локалізаційний runtime не імпортує БД, XLSX/DOCX/PDF exporters і не має права змінювати workspace.
- П-5, шляхові листи, підтвердження діяльності та інші офіційні українські вихідні форми не перекладаються автоматично display-шаром.

## Unicode / CJK

Окремий Tk smoke створює widgets для `ko`, `ja`, `zh-CN`, перевіряє видимий переклад і UTF-8 round-trip. Цей regression запускається у спільному наборі тестів Windows, Windows 7 та macOS.
