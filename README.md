# Taxo / Driver Worktime

🇺🇦 [Українська](README.md) · 🇬🇧 [English](docs/i18n/README.en.md) · 🇩🇪 [Deutsch](docs/i18n/README.de.md) · 🇪🇸 [Español](docs/i18n/README.es.md) · 🇫🇷 [Français](docs/i18n/README.fr.md) · 🇰🇷 [한국어](docs/i18n/README.ko.md) · 🇯🇵 [日本語](docs/i18n/README.ja.md) · 🇨🇳 [简体中文](docs/i18n/README.zh-CN.md)

**Taxo — настільна система для роботи автотранспортного підприємства:** працівники й транспорт, графіки та робочий час, шляхові листи, накази, документи, кореспонденція, інструктажі, технічне обслуговування, звіти, ТЦК-відомість та резервування.

## Поточний стан

### Current Test — 10.29-r8

**[Taxo 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)** — поточний **Test prerelease**.

- exact immutable product source: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`;
- 8 canonical assets; `prerelease=true`, `draft=false`;
- exact-source START #48562874685 — **2007/2007 PASS**;
- Windows #48562874825 / Windows 7 #48562874697 / macOS #48562874746 — SUCCESS;
- Windows/Win7 Defender та post-scan integrity — PASS;
- publisher #48566023401 / run #158 — **SUCCESS**;
- `.release/full-current = 10.29-r8`; Stable/Latest залишається **v10.29-r1**.

### Previous Stable / rollback — 10.28-r3

**[Taxo 10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3)** — попередній Stable, затверджений 04.12.2026.

- exact immutable product source: `18a3109524e5ca935d05e89f65baf6f9171d1747`;
- 8 canonical assets;
- historical Stable promotion publisher #47406626938 — SUCCESS;
- використовується як rollback-контрольна точка після promotion 10.29-r1.

### Stable / Latest — 10.29-r1

**[Taxo 10.29-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r1)** — поточний **Stable / Latest** випуск.

- exact immutable product source: `f91b204013de3eed8ce475dd88cfb422e39dffdf`;
- 8 canonical assets; `prerelease=false`, GitHub Latest;
- exact-source START #47821912050 — **1949/1949 PASS**;
- Windows #47821911996 / Windows 7 #47821912169 / macOS #47821911955 — SUCCESS;
- Windows/Win7 Defender та post-scan integrity — PASS;
- publisher #47823128673 — SUCCESS;
- набір основного меню звірено зі Stable 10.28-r3: **Працівники / Табель обліку / Графіки / Транспорт / Експлуатація / СТОІР / Кореспонденція / Маршрути / Документи / Тахограф / Звіти / Налаштування** — втрат немає;
- Stable promotion publisher #47826029577 — **SUCCESS**; той самий tag/source/8 assets перевикористані без rebuild або tag move.
- Previous Stable / rollback — **v10.28-r3**.

r1 виправляє UI-регресію, внесену у 10.28-r6/r7: прямі верхньорівневі **«Табель обліку»**, **«Графіки»** та **«Звіти»** повернуті. Внутрішні **Працівники → Реєстр / Планування / Табель / Звіти** лишаються додатковим шляхом. Старі тести, які вимагали приховувати ці входи, розвернуто; новий regression guard вимагає їх наявності.

## Що змінилось у 10.29-r8

- **Розділення main.py:** `schedule_audit_day_status_text` винесено у `src/taxo/schedule_audit_values.py`.
- **Сумісність:** історичний `main.schedule_audit_day_status_text` збережено через import/re-export.
- **Розмір:** `main.py` 14 968 → **14 957** рядків.
- **Повна перевірка:** exact-source 2007/2007 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Публікація:** exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets, publisher #48566023401 / run #158 SUCCESS.
- **Межа:** інтерфейс, DB/schema, plan/fact, часові розрахунки й звіти, storage/backup, офіційні форми та дані користувача не змінені.

Issue #290 лишається OPEN для наступних малих кроків **після закриття recovery #62**.

## Що змінилось у 10.29-r7

- **Розділення main.py:** `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` винесено у `src/taxo/ui_input_values.py`.
- **Сумісність:** старі `main.<name>` виклики збережені через import/re-export.
- **Розмір:** `main.py` 15 004 → **14 968** рядків.
- **Повна перевірка:** 1999/1999 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** інтерфейс, DB/schema, plan/fact, розрахунки й звіти, storage/backup, офіційні форми та дані користувача не змінені.

Issue #290 лишається OPEN для наступних невеликих кроків після закриття recovery #61.

## Що змінилось у 10.29-r6

- **Розділення main.py:** `format_hours`, `_month_export_items`, `_default_export_day_type` винесено у `src/taxo/report_export_values.py`.
- **Сумісність:** старі виклики збережені.
- **Розмір:** `main.py` 15 018 → **15 004** рядків.
- **Повна перевірка:** 1990/1990 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** інтерфейс, база даних, план/факт, розрахунки й вміст звітів, storage/backup, офіційні форми та дані користувача не змінені.

Issue #290 лишається OPEN для наступних невеликих кроків.

## Що змінилось у 10.29-r5

- **Розділення `main.py`:** `parse_hours`, `duration_minutes`, `segment_duration`, `_interval_overlap_minutes` винесено у `src/taxo/clock_durations.py`.
- **Сумісність:** старі `main.<name>` виклики збережені через import/re-export.
- **Розмір:** `main.py` 15 041 → **15 018** рядків.
- **Повний gate:** 1983/1983 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** UI, DB/schema, plan/fact, розрахунки та вміст звітів, storage/backup, офіційні форми й користувацькі дані не змінені.

Issue #290 **лишається OPEN** для наступних малих extraction.

## Що змінилось у 10.29-r4

- **Розділення `main.py`:** `employee_employed_on` та `employee_name` винесено у `src/taxo/personnel_values.py`.
- **Сумісність:** старі `main.<name>` виклики збережені через import/re-export.
- **Розмір:** `main.py` 15 057 → **15 041** рядок.
- **Пакет:** START preflight перевіряє наявність нового модуля.
- **Повний gate:** 1975/1975 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** UI, DB/schema, plan/fact, правила включення працівника в історичний табель, звітні розрахунки, storage/backup, офіційні форми та користувацькі дані не змінені.
- **Надійність перевірки:** оновлення сигнатур Defender повторюється лише для відомих тимчасових мережевих/installer-помилок; malware scan залишається обов'язковим.

Issue #290 **лишається OPEN** для наступних малих extraction.

## Що змінилось у 10.29-r3

- **Розділення `main.py`:** `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4` винесено у `src/taxo/monthly_shift_values.py`.
- **Сумісність:** старі `main.<name>` виклики збережені через import/re-export.
- **Розмір:** `main.py` 15 120 → **15 057** рядків.
- **Пакет:** START preflight перевіряє наявність нового модуля.
- **Повний gate:** 1968/1968 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** UI, DB/schema, plan/fact, логіка розрахунку графіка, вміст PDF/XLSX, storage/backup, офіційні форми та користувацькі дані не змінені.

Issue #290 **лишається OPEN** для наступних малих extraction.

## Що змінилось у 10.29-r2

- **Розділення `main.py`:** `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` винесено у `src/taxo/calendar_values.py`.
- **Сумісність:** старі `main.<name>` виклики збережені через import/re-export; `MONTH_NAMES_UA` лишився `list`, `fmt_date(s=...)` зберіг стару keyword-сигнатуру.
- **Розмір:** `main.py` 15 141 → **15 120** рядків.
- **Пакет:** START preflight перевіряє наявність нового модуля.
- **Повний gate:** 1961/1961 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** UI, DB/schema, plan/fact, звітні правила, storage/backup, офіційні форми та користувацькі дані не змінені.

Issue #290 **лишається OPEN** для наступних малих extraction.

## Що змінилось у 10.29-r1

- **Основне меню відновлено:** «Табель обліку», «Графіки» та «Звіти» знову окремі прямі входи.
- **Меню «Розділи»:** прямі «Табель» і «Графік водіїв» збережені; «Працівники» веде до нового реєстру.
- **Внутрішня кадрова навігація не втрачена:** Реєстр / Планування / Табель / Звіти лишаються доступними.
- **Regression policy виправлена:** приховування цих основних входів тепер має давати FAIL, а не PASS.
- **Повний gate:** 1949/1949 PASS + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- **Межа:** DB/schema, plan/fact, розрахунки табеля, дані графіків, storage/backup та офіційні форми не змінені.

Issues #164/#556 **лишаються OPEN** для ширшого UX/manual acceptance.

## Що змінилось у 10.28-r10

- **Розділення main.py:** два pure datetime interval helpers винесено у `src/taxo/datetime_intervals.py`.
- **Сумісність:** історичні `main.<name>` callers збережені через import/re-export.
- **Розмір:** `main.py` 15 172 → **15 141** рядок.
- **Межа:** без зміни UI, DB/schema, plan/fact, attestation rules, storage/backup, official forms або user behavior.

Issue #290 **лишається OPEN**.

## Що змінилось у 10.28-r9

- **Розділення main.py:** 12 pure helpers частин зміни винесено у `src/taxo/worklog_segments.py`.
- **Сумісність:** старі `main.<name>` / `core.<name>` лишилися через import/re-export.
- **Розмір:** `main.py` 15 414 → **15 172** рядки.
- **Межа:** без зміни UI, DB/schema, plan/fact, storage/backup, official forms або user behavior.

Issue #290 **лишається OPEN**.

## Що змінилось у 10.28-r8

- **Звіт документів ТЗ:** дата/календар, два фільтри, підсумок і action-row тепер не конкурують за одну горизонтальну смугу.
- **Regression guard:** deterministic live-Tk stress viewport 900×540 з enlarged Tk metrics.
- **Без зміни даних:** правила строків документів, PDF/XLSX content, filename helper, DB/schema, plan/fact та storage/backup не змінені.
- **Межа #556:** physical/manual DPI 100/125/150%, 1024×768 / 1366×768, keyboard/focus та unsaved-change policy ще не закриті.

Issue #556 **лишається OPEN**.

## Що змінилось у 10.28-r7

> **Історичне рішення скасовано в 10.29-r1:** прибирання прямих «Табель / Графік водіїв» визнано регресією навігації; поточний стан описаний вище.

> **Stable assets:** опубліковані файли 10.29-r1 мають чисті назви без службового `candidate`; version/tag/product source не змінені, Windows/macOS/START пакети не перебудовувалися.

- **Меню «Розділи»:** один канонічний кадровий entry **«Працівники» → Реєстр**.
- **Без дублювання:** ordinary entries **«Табель»** і **«Графік водіїв»** прибрані з цього меню.
- **Функції не видалені:** табель, графік водіїв, legacy/core/service callbacks лишаються через Personnel та compatibility/service routes.
- **Sidebar r6 збережений:** **Працівники → Реєстр / Планування / Табель / Звіти**, графік водіїв через **Працівники → Планування**.
- **Межа кроку:** дані, DB/schema, plan/fact, розрахунки, storage/backup, report content, filenames та official output не змінені.

Issue #164 **лишається OPEN** для simple/advanced mode, подальшого legacy/service cleanup і фізичного manual UI-приймання.

## Що змінилось у 10.28-r6

> **Історичне рішення скасовано в 10.29-r1:** приховування верхньорівневих «Табель обліку / Графіки / Звіти» більше не є чинним UX-контрактом.

- **Один верхньорівневий кадровий вхід:** видимим entry лишається **«Працівники»**.
- **Внутрішня навігація:** **Реєстр / Планування / Табель / Звіти**.
- **Графік водіїв:** збережений як наявний спеціалізований екран і відкривається через **Працівники → Планування**.
- **Сумісність:** старі вкладки, функції та service routes не видалені.
- **Межа кроку:** дані, DB/schema, plan/fact, розрахунки, storage/backup, report content, filenames та official output не змінені.

Issue #164 **лишається OPEN**: окремо лишаються simple/advanced mode, legacy/service cleanup і фізичне ручне UI-приймання.

## Що змінилось у 10.28-r5

- **П-5:** формат `PDF — для друку` / `Excel — для редагування` → одна дія **«Зберегти…»**; одна дія **«Відкрити останній»** відкриває останній файл вибраного формату.
- **Стан документів транспортних засобів:** один selector формату + одна дія **«Зберегти…»**.
- **Робочий табель / звіт вибраного працівника:** той самий selector + одна дія **«Зберегти…»**.
- **Контроль №340:** діалог і user-facing назви більше не називають документ «аналізом №340».

Це UX-only slice #164. Дубльовані входи «Працівники / Табель / Графіки / Звіти» в r5 **не прибиралися** і лишаються окремим наступним UX-кроком.

## Що змінилось у 10.28-r4

Сім helper-функцій перетворення тривалості робочого часу винесено з `main.py` у чистий `src/taxo/duration_values.py`. Старі `main.<name>` лишилися доступними через import/re-export. START preflight перевіряє наявність нового модуля; regression фіксує старі формати `2:30`, `2.5`, `2,5`, legacy decimal і signed balance.

Це behavior-preserving Issue #290 slice без зміни UI, бізнес-правил, БД/schema, plan/fact, storage/backup, робочих даних чи офіційних вихідних форм.

## Що змінилось у 10.28-r3

Це вузький **architecture-only** крок Issue #290 без зміни поведінки користувача. З `main.py` у чистий модуль `src/taxo/route_schedule.py` перенесено:

- `time_to_minutes`;
- `parse_hhmm`;
- `ROUTE_POINT_TYPES`;
- `parse_route_schedule_text`;
- `route_schedule_to_text`.

Старі `main.<name>` лишаються доступні через import/re-export. `main.py` зменшився з **15 580** до **15 473** рядків. Новий модуль не залежить від Tk і не імпортує `main`. DB/schema, plan/fact, storage/backup, файли користувача, UI/business behavior та офіційні друковані форми не змінені.

## Що змінилось у 10.28-r2

Для PDF-копії контрольованої редакції **підготовленого документа** запропоноване ім’я файла більше не містить останні 8 символів внутрішнього document ID.

Новий формат:
- `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- якщо дата старого запису відсутня або некоректна — `<назва>_дата-невідома_редакція-N.pdf`.

Це filename-only UX slice Issue #164. PDF content, controlled revision, snapshot/provenance, catalog/store/index/registration, DB/schema, plan/fact та storage/backup не змінені.

## Що змінилось у 10.28-r1

При експорті **підготовленого DOCX** запропоноване ім’я файла більше не містить останні 8 символів внутрішнього `snapshot_id`.

Новий формат:
- `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- якщо старий snapshot має відсутню або некоректну дату — `<назва>_дата-невідома_редакція-N.docx`.

Обидва екрани експорту беруть `created_at` і `edit_revision` з перевіреного snapshot summary. Внутрішній snapshot ID/provenance у самому DOCX, snapshot/store/index/catalog/registration, DB/schema, plan/fact та вміст документа не змінені. Це filename-only UX slice Issue #164.

## Що змінилось у 10.27-r10

У **Документи → створити копію DOCX для редагування** Taxo більше не пропонує технічне англомовне `_edit` або fallback `Taxo_document_edit.docx`.

Нова запропонована назва:
- якщо відомий оригінальний файл: `<назва-оригіналу>_копія-для-редагування.docx`;
- якщо шлях джерела недоступний: `Підготовлений_документ_копія-для-редагування.docx`.

Це filename-only UX slice Issue #164. Сам DOCX, snapshot, каталог, storage/backup, DB/schema, plan/fact та офіційні українські форми не змінені. Логіка винесена у `src/taxo/document_copy_filename.py`; нової функціональної логіки у великому `main.py` немає.

## Що змінилось у 10.27-r9

У **Персонал → Простий графік роботи** для одного працівника без ПІБ запропоноване ім’я PDF/XLSX більше не використовує технічне `ID-...`: якщо є табельний номер — використовується `працівник-<табельний-номер>`, а якщо немає і ПІБ, і табельного номера — `працівник-<Taxo-ID>`.

Це filename-only UX slice Issue #164. Для працівника з ПІБ і для групових файлів чинні назви не змінені; дані графіка, PDF/XLSX-вміст, DB/schema, plan/fact, storage/backup та офіційні українські форми не змінені. Логіка лишається у `src/taxo/personnel_month_schedule_r8.py`; нової логіки у `main.py` немає.

## Що змінилось у 10.27-r8

У **Контроль №340 / баланс одного водія** запропоноване ім’я PDF тепер відповідає назві функції та єдиному UX-стандарту: `Контроль_340_YYYY-MM_<ПІБ>.pdf` замість `Аналіз_340_<ПІБ>_YYYY_MM.pdf`.

Це filename-only UX slice Issue #164: розрахунки №340, зміст PDF, вибір водія/місяця, DB/schema, plan/fact, storage/backup та офіційні українські форми не змінені. Логіка лишається у `src/taxo/work_analysis_ext.py`; нової логіки у `main.py` немає.

## Що змінилось у 10.27-r7

У звіті **«Стан документів транспортних засобів»** запропоноване ім’я PDF/XLSX тепер містить дату стану, коло ТЗ (`в-експлуатації` / `усі-авто`) і коло станів (`проблемні-та-попередження` / `усі-стани`). Чотири різні вибірки більше не пропонують однакове ім’я і не ризикують випадково перезаписати одна одну.

Це filename-only UX slice Issue #164: зміст звіту, фільтри, БД/schema, business rules, storage/backup і офіційні українські форми не змінені. Helper винесено в `src/taxo/vehicle_document_report_filename.py`, без нової логіки в `main.py`.

## Що змінилось у 10.27-r6

У **Експлуатація → Накази → Учасники / ТЗ** підказка вибору та identity у вікні редагування тепер переносять текст відповідно до фактичної ширини контейнера. Live Tk regression перевіряє picker 760×520 і edit-dialog 520×240 та видимість основних кнопок.

Це UI-only зміна: БД/schema, business logic, storage, add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore та офіційні українські форми не змінені. Issue #556 лишається відкритим для ширшого ручного DPI/навігаційного приймання.

## Що змінилось у 10.27-r5

У **Персонал → Звіти → Табель П-5** Taxo тепер пропонує різні імена файлів для двох різних вибірок:

- `Табель_П5_YYYY-MM_активні-працівники.pdf/.xlsx`;
- `Табель_П5_YYYY-MM_усі-працівники.pdf/.xlsx`.

Це лише UX-зміна імені вихідного файла. Зміст П-5, plan/fact, БД/schema/storage, backup/restore і логіка прапорця «Тільки активні працівники» не змінені. Helper винесено в `src/taxo/personnel_p5_filename.py`, без нарощування `main.py`.

## Що змінилось у 10.27-r4

r4 продовжує лінію **Накази → Учасники / ТЗ** без переписування вже готового механізму. Перед збереженням ролі або примітки Taxo тепер повторно перевіряє активний наказ. Якщо користувач відкрив редагування для одного наказу, а активний наказ у реєстрі змінився, старий діалог не записує зміни у попередній наказ: рядок лишається незмінним, діалог лишається відкритим і просить відкрити редагування повторно.

Fresh audit підтвердив, що вже наявні тести покривають додавання працівників/ТЗ, накопичення вибору під час пошуку, редагування ролі/примітки, видалення, повторне відкриття, preview, DOCX/PDF/JPG та backup→restore. Issue #553 закрито як completed після прямого приймання власником і promotion r4 у Stable. r4 не змінює БД/schema, plan/fact, frozen snapshot учасників, storage contract або офіційні українські вихідні форми.

## Що змінилось у 10.27-r3

r3 додає повну display-only локалізацію Taxo: runtime UI, перемикач мови, Windows/Windows 7 installer і поточну документацію для **uk/en/de/es/fr/ko/ja/zh-CN**. Вибрана мова зберігається й застосовується після перезапуску.

Канонічні бізнес-значення у SQLite/settings не перекладаються: Combobox показує локалізований текст, але повертає старе canonical value. ПІБ, назви ТЗ, назви документів та інші довільні дані користувача не проходять через фразовий переклад. Офіційні українські вихідні форми не перекладаються автоматично. Regression містить localization completeness та Unicode smoke для Korean/Japanese/Simplified Chinese на Windows, Win7 і macOS.

## Історичний Test 10.27-r2

r2 не змінював бізнес-правила. `parse_attestation_period` і `format_attestation_period` винесено з `main.py` у `src/taxo/attestation_period.py`. Старі `main.<function>` збережені через import/re-export. `main.py` зменшився **15 597 → 15 579** рядків.

## Що змінилось у 10.27-r1

r1 не додає нових кнопок, полів або правил обліку. `waybill_date_range_label` і `waybill_time_label` винесено в `src/taxo/waybill_datetime.py`. Старі `main.<function>` залишені через import/re-export. `main.py` зменшився **15 617 → 15 597** рядків. Новий модуль не імпортує Tk і не залежить від `main`; schema, plan/fact, storage та user data не змінювались.

## Що змінилось у 10.26-r10

### Перший крок розділення великого `main.py`

r10 не додає нових кнопок, полів або правил обліку. Блок одометра / пробігу шляхівки винесено в окремий `src/taxo/waybill_odometer.py`:

- перевірка необов'язкових показників одометра;
- плановий пробіг і прогноз кінцевого показника;
- відображення фактичного та планового пробігу;
- неблокувальні попередження про неузгоджені показники;
- збереження та читання показників шляхівки.

`main.py` зменшився з **15 738 до 15 617 рядків**. Старі `main.<function>` залишені доступними через import/re-export, тому чинні виклики не змінені. Новий модуль не імпортує Tk і не залежить від `main`; regression фіксує post-extraction no-growth budget.

Issue #289 «Єдиний каталог документів» після fresh post-r9 inventory закритий як completed: нового реального file-bearing домену не знайдено. Generated `Output` — шляхівки, бланки підтвердження діяльності, звіти, графіки та експорти — не оголошуються source family лише через існування файла.

## Що додано у 10.26-r9

### Фото та документи заявки на несправність / ремонт

r9 додає source-owned файли саме до `vehicle_repair_requests.id`: фото несправності/пошкодження, акт або дефектну відомість, діагностику/висновок, кошторис/рахунок та інший документ заявки.

- bytes: `Data/STOIRDocuments/request_<request_id>/...`;
- metadata: existing main DB / `vehicle_repair_request_documents`;
- stable ID: `vehicle_repair_request_documents.id`;
- exact owner: `vehicle_repair_requests.id + vehicle_id`;
- original user file is copied, not moved/deleted;
- size/SHA-256, content and managed-path integrity are checked;
- catalog source `stoir_request_document` is read-only;
- «Перейти до джерела» opens exact vehicle + exact request;
- «Мої папки» store only `stoir_request_document:<id>`;
- workspace backup/restore includes and verifies these files.

r9 також продовжує розділення коду по модулях: нове file storage живе у `stoir_request_documents.py`, document dialogs — у `stoir_documents_ui.py`, feature hookup — в окремому r9 layer. У монолітному `main.py` змінено лише номер версії; великий `vehicle_maintenance_ui.py` став коротшим після винесення файлових діалогів.

Generated `Output` — шляхові листи, бланки підтвердження діяльності, звіти, графіки та інші сформовані PDF/DOCX — **не стають catalog source лише через існування файла**.

OCR/AI лишається: **ANALYZE → PROPOSE → REVIEW → явний APPLY**. Автоматичного APPLY, злиття дублів або фізичного пересортування source-файлів немає.

## Що додано у 10.26-r8

### Реальні документи факту ТО/ремонту у СТОІР

r8 не індексує папку `Output` і не перетворює текстове поле «Документ / наряд» на фальшивий файловий реєстр. Натомість додано окремий source-owned механізм для **файлів, які користувач реально прикріплює до вже записаного факту ТО/ремонту**:

- акт ТО/ремонту;
- протокол / висновок;
- рахунок / накладна;
- фото робіт / стану;
- інший документ СТОІР.

Файл копіюється у кероване сховище `Data/STOIRDocuments`; початковий файл користувача не переноситься і не видаляється. Metadata зберігається у **наявній основній SQLite-базі** в `vehicle_maintenance_documents`; друга фізична база документів не створюється. Stable ID — `vehicle_maintenance_documents.id`, а власник бізнес-запису — exact `vehicle_maintenance_events.id` + ТЗ.

Для файла зберігаються size/SHA256, перевіряється тип вмісту, керована межа шляху і цілісність перед відкриттям. Єдиний каталог отримав **одне** нове read-only джерело `stoir_document`:

- «Відкрити вибране» відкриває вже збережений перевірений файл;
- «Перейти до джерела» відкриває СТОІР, потрібне ТЗ і exact факт ТО/ремонту;
- «Мої папки» зберігають лише logical key `stoir_document:<id>`;
- каталог не копіює, не переносить, не перейменовує і не видаляє source-файли;
- штатний full backup/restore включає STOIR documents разом з metadata і перевіряє їхню цілісність.

Fresh inventory перед r8 також підтвердив межі: протокол ОТК уже належить «Документам ТЗ»; повернуті/підписані скани вже належать DocumentVault; тахографічні скани додані в r7; заявки на несправність ще не мають attachment workflow; шляхові листи, бланки підтвердження діяльності, звіти, відомості, графіки та інші generated `Output` форми **не є окремим catalog source лише через наявність PDF/DOCX**.

OCR/AI лишається тільки за схемою **ANALYZE → PROPOSE → REVIEW → явний APPLY**. Автоматичного APPLY, автоматичного злиття дублів і фізичного пересортування source-файлів немає.

## Що додано у 10.26-r6

### Точний перехід з єдиного каталогу до джерела

r6 зберігає read-only модель r5 для **кореспонденції**, **документів працівників** і **документів ТЗ**, але робить каталог зрозумілішим у щоденній роботі:

- додано окрему дію **«Перейти до джерела»**;
- для кореспонденції відкривається конкретний лист за стабільним Taxo ID;
- для документа працівника відкривається конкретний запис реєстру, включно з архівним;
- для документа ТЗ відкривається картка потрібного ТЗ і виділяється конкретний документ;
- **«Відкрити вибране»** відкриває перевірений файл, а **«Перейти до джерела»** — вихідний запис;
- source-файли не копіюються, не переносяться, не перейменовуються і не видаляються через каталог;
- власником файла і метаданих лишається вихідний модуль;
- для працівників і ТЗ використовуються стабільні Taxo ID, а не збіг ПІБ/назв;
- контроль size/SHA256 для документів ТЗ та integrity вкладень кореспонденції збережено;
- «Мої папки» лишаються логічними зв'язками без дублювання bytes;
- backup/restore продовжує використовувати штатні доменні сховища;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне сортування файлів у r6 не виконуються.

## Що входить у Stable 10.26-r4

### ТЦК — водій / працівник ↔ транспорт
- один водій або працівник може бути явно закріплений за **кількома автобусами / ТЗ**;
- одне ТЗ може мати **0, 1 або кілька** ТЦК-працівників;
- несправний, резервний або неукомплектований автобус може лишатися **без закріпленого водія**;
- такий ТЗ не зникає з відомості; у PDF/XLSX поле працівника може бути порожнім;
- для ТЗ із працівником використовується явне збережене ТЦК-закріплення на дату відомості;
- робоча пара водій↔ТЗ не підміняється ТЦК-закріпленням автоматично.

### Основні модулі
- **Персонал:** картки працівників, ролі, документи, строки дії, графіки, табель і звіти.
- **Водії та робочий час:** план/факт, частини змін, контроль праці/відпочинку, 60-денний реєстр, бланки підтвердження діяльності.
- **Експлуатація:** маршрути, шляхові листи, явні пари водій–ТЗ, накази, учасники й транспорт.
- **Документи:** власні шаблони, підготовлені DOCX/PDF, контрольовані редакції, паперовий підпис, скани, фільтри, дерево та власні папки.
- **Кореспонденція:** вхідні/вихідні, нумерація, вкладення, стани, строки, справи/теми та ланцюжки.
- **Інструктажі й стажування:** типові програми, планування, працівники, prepared DOCX, подієві сесії та окремий факт проведення.
- **Транспорт і СТОІР:** картки ТЗ, пробіг, документи, керовані копії файлів, ТО/ремонти та контроль стану.
- **Тахограф:** аналогові тахокарти, перевірені інтервали, протоколи.
- **Резервування:** легкі backup-и та повне перенесення робочого сховища.

## Мови

- **Інтерфейс застосунку Stable 10.28-r3:** українська, English, Deutsch, Español, Français, 한국어, 日本語, 简体中文. Українська лишається канонічною мовою бізнес-значень; переклад є display-only.
- **Перемикач мови:** у меню застосунку; вибір зберігається у робочому сховищі й застосовується після перезапуску Taxo.
- **Windows / Windows 7 installer:** ті самі 8 мов.
- **Документація:** усі поточні користувацькі/адміністративні матеріали підтримуються всіма мовами проєкту.

Переклад інтерфейсу не змінює значення у SQLite, plan/fact, канонічні статуси або файли користувача. Офіційні українські вихідні форми не перекладаються автоматично.

## Попередній Test 10.26-r8

[Сторінка Test-релізу v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8) — для перевірки документів факту ТО/ремонту у СТОІР та їх появи в єдиному read-only каталозі. Для щоденної роботи використовуйте поточний Stable/Latest 10.29-r1.

## Завантаження Stable 10.29-r1

**Windows 10/11 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_Setup_Windows_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_Windows_x64_Portable.zip)

**Windows 7 SP1 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_Setup_Windows7_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_Windows7_x64_Portable.zip)

**macOS:** [Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_macOS_arm64_Portable.zip) · [Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_macOS_x86_64_Portable.zip)

**START / source:** [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/Taxo_v10_29_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r1/SHA256SUMS_v10_29_r1.txt)

## Дані й оновлення

Робочі SQLite-бази, скани, персональні документи та робочі архіви **не входять у release**. Taxo зберігає робочі дані в окремому workspace, тому оновлення програми не повинно вимагати повторного введення даних.

Перед оновленням або масовими змінами зробіть резервну копію. Для перенесення використовуйте штатну **«Повна копія / перенесення…»**.

## Документація

[Огляд системи](docs/SYSTEM_OVERVIEW.md) · [Стан продукту](docs/PRODUCT_STATUS.md) · [Збереження документів](docs/DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md) · [Інструкція користувача](docs/guides/USER_MANUAL.md) · [Короткий старт](docs/guides/QUICK_START.md) · [Адміністрування і backup](docs/guides/ADMIN_GUIDE.md) · [Персонал](docs/guides/PERSONNEL_GUIDE.md) · [Звіти](docs/guides/REPORTS_GUIDE.md) · [Тахограф](docs/guides/TACHOGRAPH_GUIDE.md) · [Типові проблеми](docs/guides/TROUBLESHOOTING.md) · [Експлуатація та СТОІР](docs/guides/OPERATIONS_STOIR_GUIDE.md) · [Історія випусків](docs/releases/RELEASE_INDEX.md)

Для відновлення розробки джерелом істини є [START_HERE.md](START_HERE.md), актуальні state/handoff-файли та live GitHub.

Taxo is **proprietary software**. Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE.md](LICENSE.md).

## Мови документації

Основна документація проєкту ведеться українською. Повні локалізовані дерева довідки:

- [English](docs/i18n/en/README.md)
- [Deutsch](docs/i18n/de/README.md)
- [Español](docs/i18n/es/README.md)
- [Français](docs/i18n/fr/README.md)
- [한국어](docs/i18n/ko/README.md)
- [日本語](docs/i18n/ja/README.md)
- [简体中文](docs/i18n/zh-CN/README.md)

Перемикання мови інтерфейсу не змінює канонічні бізнес-дані в базі та не перекладає офіційні українські вихідні форми.

