# Дані, зберігання та резервування — Taxo 10.x

**Актуальний стан 01.12.2026:** Stable/Latest — **10.26-r4**, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 assets, prerelease=false, GitHub Latest. **Current Test:** [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, 8 canonical assets, exact product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`; exact-source START #46638430057 — 1835/1835 PASS; Windows #46638429997, Win7 #46638429939, macOS #46638429926 — SUCCESS; Defender/integrity PASS; publisher #46639423269 — SUCCESS. **Stable/Latest лишається 10.26-r4.**

## Current Test 10.26-r10: storage contract unchanged

r10 — architecture-only крок: одометр/пробіг шляхівки винесено з `main.py` у `src/taxo/waybill_odometer.py`. Схема БД, каталоги workspace, backup/restore, ownership документів і правила цілісності **не змінюються**. Issue #289 завершений після fresh inventory; source families r5–r9 лишаються чинними.

## Previous Test 10.26-r9: документи exact заявки СТОІР

- real request files: `Data/STOIRDocuments/request_<request_id>/...`;
- metadata owner: existing main DB / `vehicle_repair_request_documents`;
- stable file identity: `vehicle_repair_request_documents.id`; business owner: exact `vehicle_repair_requests.id + vehicle_id`;
- supported first slice: defect/damage photo, defect act/list, diagnostic/conclusion, estimate/invoice, other request document;
- original selected file is copied into managed workspace and is not moved/deleted;
- content, managed-path, size and SHA-256 integrity are validated;
- catalog key `stoir_request_document:<id>` is logical/read-only; catalog does not create another byte copy;
- workspace backup/restore includes and validates request documents;
- generated `Output` remains output, not a document source merely because files exist.

r9 also keeps new code modular: request persistence and STOIR file dialogs live outside monolithic `main.py`.

## Current Test 10.26-r8: STOІР як реальний file-bearing domain

- реальні файли факту ТО/ремонту зберігаються у `Data/STOIRDocuments/event_<event_id>/...`;
- metadata owner — **наявна основна БД** `Data/driver_worktime.sqlite3`, таблиця `vehicle_maintenance_documents`; другої БД документів не створено;
- stable file identity — `vehicle_maintenance_documents.id`; business owner — exact `vehicle_maintenance_events.id` + `vehicle_id`;
- Taxo копіює вибраний користувачем файл у кероване workspace-сховище, але не переносить і не видаляє оригінал;
- size/SHA-256, тип вмісту та managed-path boundary перевіряються; пошкоджений/підмінений файл не маскується;
- `stoir_document:<id>` — логічний ключ каталогу/«Моїх папок»; каталог не створює другої фізичної копії;
- full workspace backup/restore включає STOIR files разом із metadata та перевіряє їх до/після копіювання;
- `Output` не є document domain: generated шляхові листи, бланки підтвердження діяльності, звіти, відомості й графіки не індексуються лише за filename/date.

## Current Test 10.26-r7: тахографічні скани як джерело каталогу

- `tachograph_scan` індексує існуючі тахографічні скани read-only за stable `discs.id`;
- bytes не переносяться з `Data/TachographScans` і не дублюються в PaperDocuments/DocumentVault;
- metadata лишається у тахографічній БД;
- каталог обчислює поточні size/SHA256 для перевірки, але не записує їх назад у source;
- exact source navigation фокусує `discs.id` і навмисно не запускає auto-recognition;
- тахографічна БД входить у штатний backup; scan bytes — у повну копію за `include_tacho_scans`;
- restore повертає workspace-relative source path, після чого каталог повторно індексує джерело.

## Принцип

Програма та робочі дані фізично розділені. Оновлення Taxo не повинно вимагати перенесення або повторного введення робочої інформації.

## Що входить до робочих даних

- основна база даних SQLite;
- окрема тахографічна база;
- скани тахокарт;
- сформовані PDF/DOCX/JPG/Excel;
- шляхові листи;
- архіви замінених і вилучених документів;
- резервні копії;
- журнали помилок;
- службові файли робочого сховища.

## Основні логічні сутності

У системі ведуться дані про підприємство, працівників, водіїв, транспортні засоби, маршрути, графіки, робочі дні та частини зміни, бланки підтвердження діяльності, шляхові листи, пробіг, тахокарти, інтервали діяльності, протоколи контролю та історію змін документів.

## Єдиний каталог документів — 10.26-r5

Загальний каталог є **індексом/представленням**, а не новим фізичним сховищем. У r5 він додатково читає:
- кореспонденцію та її керовані вкладення;
- `employee_documents` і файли з `Data/EmployeeDocuments`;
- `vehicle_documents` і керовані копії з `Data/VehicleDocuments`;
- починаючи з r8 — `stoir_document` і керовані копії з `Data/STOIRDocuments`.

Каталог не переносить і не дублює source-файли. Логічні ключі `correspondence:<id>`, `employee_document:<id>`, `vehicle_document:<id>`, `tachograph_scan:<id>`, `stoir_document:<id>`, `stoir_request_document:<id>` використовуються для «Моїх папок». Backup/restore продовжує відновлювати доменні дані та файли їхніми штатними механізмами; після відновлення каталог повторно індексує ті самі джерела.

### 10.26-r6 — навігація до джерела без зміни ownership

r6 не додає нових bytes і не створює центральну фізичну копію. Для трьох source types з r5 каталог зберігає stable Taxo identifiers, достатні для точного переходу назад:

- `correspondence` → `correspondence_id`;
- `employee_document` → `employee_document.id`;
- `vehicle_document` → `vehicle_id + vehicle_document.id`.

UI має окрему дію **«Перейти до джерела»**. Вона не відкриває «схожий» запис за назвою/номером/датою, а передає stable ID вихідному домену. Для archived employee/vehicle records source-вікно може тимчасово показати архівні рядки, щоб знайти саме потрібний запис.

Цей navigation layer не змінює backup/restore: усі дані та файли й надалі резервуються штатними доменними механізмами. Каталог лише відновлює індекс і переходи після restore.

## Історія та простежуваність

Документи, для яких передбачене редагування/вилучення, не повинні втрачати історію непомітно. Для бланків підтвердження використовуються ревізії, архів попередніх файлів та аудит дій. Шляхові листи й інші вихідні документи зберігаються у структурі робочого сховища.

## Термін збереження

Проєктна вимога для основних даних водіїв і робочого часу — не менше 48 місяців. Для 60-денного реєстру використовується рухоме вікно 60 календарних днів, але це не означає автоматичне видалення старіших первинних даних.

## Шляхи до файлів

Файлові посилання зберігаються так, щоб робоче сховище можна було перенести між комп’ютерами з різними локальними шляхами. Тому переносити сховище потрібно цілісно, а не окремими підпапками.

## Резервування

Резервною копією вважається узгоджена копія даних, яку можна реально відновити. Синхронізація хмарної папки не замінює резервування, оскільки помилкове видалення або пошкодження може також синхронізуватися.

Рекомендовано мати щонайменше дві незалежні копії: штатні резервні копії Taxo і періодичну копію всього робочого сховища на інший носій/ресурс.

## Персональні дані

Робочі бази, скани та документи з персональними даними не входять до GitHub-репозиторію та не повинні прикріплюватися до відкритих issues. Релізні пакети перевіряються на відсутність SQLite-баз користувача.


## Сховище документів (актуально для Stable 10.26-r4; базова реалізація успадкована з 10.23-r1/10.24-r3)

Готові контрольовані редакції, скани, історія заміни/прибирання, позначка паперового підпису та логічні папки зберігаються у робочому сховищі; повне резервування і відновлення зберігає їхні зв'язки. Логічна папка не створює фізичної копії документа. Не відновлюйте поверх неперевіреного робочого сховища.


## Кореспонденція — фактичні стани у Test 10.24-r4

Реєстр кореспонденції зберігається окремо від готових документів і вкладень. У r4 формат реєстру розширено append-only історією переходів стану.

- `registration_date` означає дату реєстрації запису в Taxo, а не факт отримання/відправлення.
- `received_date` для вхідного листа є фактом лише після явної дії «Отримано…» або якщо користувач свідомо вказав цю фактичну дату при реєстрації.
- `sent_date` для вихідного листа є фактом лише після явної дії «Надіслано…» або якщо користувач свідомо вказав цю фактичну дату при реєстрації.
- Наявність attachment, готового документа чи `document_ref` не створює sent/received.
- Стан змінюється тільки через дозволений forward-only transition; кожна зміна додає історичну подію `from_status / to_status / action_date / changed_at`.
- `due_date` не змінює стан автоматично. Ознака overdue обчислюється під час читання для відкритого запису.
- Пошкоджений або нелогічний state-history chain читається fail-closed.
- Повний backup/restore має зберігати records, numbering sequence і state history як єдину узгоджену систему.

Ці правила є важливими для майбутнього AI-імпорту: ШІ може **запропонувати** дату або стан для REVIEW, але не має права перетворювати припущення на фактичне «отримано/надіслано» без підтвердження користувача.

## Справи/ланцюжки кореспонденції — Test 10.24-r5

Справи є **логічним представленням**, а не новим сховищем документів.

- case-store: `Data/CorrespondenceCases/cases.json`; він навмисно відокремлений від strict registry `Data/Correspondence`;
- `case_id` має stable формат `cc-...`;
- справа зберігає `title`, `notes`, `correspondence_ids[]`, `archived`, `created_at`, `updated_at`;
- `correspondence_ids[]` — лише посилання на вже зареєстровані записи; document bytes, scans, attachments і `document_ref` у case-store не копіюються;
- один correspondence record у r5 може належати максимум одній справі;
- membership не змінює registration number, direction, sent/received, business status, due date або attachment history;
- архівована справа read-only до explicit restore;
- `response_to_ids` і `related_ids` утворюють graph **кандидатів** ланцюжка, але самі по собі не змінюють membership;
- «Додати пов'язані» виконує membership change лише після явного підтвердження користувача;
- full backup/restore має зберігати registry, attachments, state history і `CorrespondenceCases` як узгоджений набір.

Для майбутнього AI-import/classification це означає: ШІ може запропонувати **можливу** справу або групування для REVIEW, але не має права автоматично створювати case membership за схожістю теми, іменами, attachment, sender/recipient чи response chain. Так само case membership не є доказом sent/received або виконання.

## AI-ready класифікація існуючого архіву

Нормативні правила масового імпорту, збереження оригіналів, SHA256-дублікатів, окремих видів дат, логічних папок, AI confidence/review, імпортних batch і відкату описані в [«Збереження, класифікація та AI-сортування документів Taxo»](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md).

Ключовий принцип: фізичне розташування файла не є єдиною класифікацією. Taxo має зберігати стабільну ідентичність документа та метадані, а «За видами / За датами / Мої папки» будувати як представлення. Це дозволяє безпечно аналізувати та перебудовувати стару базу документів за допомогою ШІ без масового дублювання або втрати оригіналів.
