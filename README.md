# Taxo / Driver Worktime

🇺🇦 [Українська](README.md) · 🇬🇧 [English](docs/i18n/README.en.md) · 🇩🇪 [Deutsch](docs/i18n/README.de.md) · 🇪🇸 [Español](docs/i18n/README.es.md) · 🇫🇷 [Français](docs/i18n/README.fr.md) · 🇰🇷 [한국어](docs/i18n/README.ko.md) · 🇯🇵 [日本語](docs/i18n/README.ja.md)

**Taxo — настільна система для роботи автотранспортного підприємства:** працівники й транспорт, графіки та робочий час, шляхові листи, накази, документи, кореспонденція, інструктажі, технічне обслуговування, звіти, ТЦК-відомість та резервування.

## Поточний стан

### Stable / Latest — 10.26-r4

**[Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)** — актуальний опублікований Stable/Latest від 30.11.2026.

- exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`;
- 8 canonical assets;
- `prerelease=false`, GitHub Latest;
- START — **1795/1795 PASS**;
- Windows, Windows 7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender та post-scan integrity — PASS.

### Current Test — 10.26-r10

**[Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10)** опубліковано як Current Test/prerelease — перший behavior-preserving architecture slice Issue #290.

- exact immutable product/tag target: `8fd14f9a1fea053176e7d71422e79eb95cea7b90`;
- release-trigger merge: `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 — SUCCESS;
- final exact-source CI: START #46637419029 — **1835/1835 PASS**; Windows #46637419044 — SUCCESS; Win7 #46637418941 — SUCCESS; macOS Intel/ARM #46637418969 — SUCCESS; Defender/integrity PASS;
- prerelease=true; 8 canonical assets.

Усі посилання на встановлення нижче навмисно ведуть на **Stable 10.26-r4**. Current Test r10 призначений для перевірки першого структурного винесення коду без зміни бізнес-поведінки.

## Що додано у 10.26-r10

### Перший контрольований крок розділення `main.py`

r10 не додає нової бізнес-функції. Він переносить один зв'язний блок одометра/пробігу шляхівки з монолітного `main.py` у окремий `src/taxo/waybill_odometer.py`.

- `main.py`: **15 738 → 15 617** рядків;
- окремий модуль відповідає за парсинг показників одометра, плановий пробіг, прогноз/відображення, consistency warnings та save/read показників шляхівки;
- старі `main.<function>` залишені як сумісні import/re-export точки;
- новий модуль не імпортує Tk і не залежить від `main`;
- regression guard фіксує ownership і post-extraction no-growth budget для `main.py`;
- schema, plan/fact, файли користувача, резервування й Stable не змінювались.

Issue #289 «Єдиний каталог документів» після fresh post-r9 inventory закритий як completed. Generated `Output` — шляхові листи, бланки підтвердження діяльності, звіти, графіки та інші сформовані PDF/DOCX — як і раніше **не стають catalog source лише через існування файла**.

OCR/AI лишається: **ANALYZE → PROPOSE → REVIEW → явний APPLY**. Автоматичного APPLY, злиття дублів або фізичного пересортування source-файлів немає.

## Що додано у 10.26-r8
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

- **Інтерфейс застосунку:** український.
- **Windows installer:** українська та English.
- **README / публічний короткий опис:** українська, English, Deutsch, Español, Français, 한국어, 日本語.

Прапори й перекладені README означають переклад документації. **Перемикача мови інтерфейсу в Taxo зараз немає.**

## Current Test 10.26-r8

[Сторінка Test-релізу v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8) — для перевірки документів факту ТО/ремонту у СТОІР та їх появи в єдиному read-only каталозі. Для щоденної Stable/Latest роботи лишається r4.

## Завантаження Stable 10.26-r4

**Windows 10/11 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows_x64_Portable.zip)

**Windows 7 SP1 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows7_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows7_x64_Portable.zip)

**macOS:** [Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_arm64_Portable.zip) · [Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_x86_64_Portable.zip)

**START / source:** [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt)

## Дані й оновлення

Робочі SQLite-бази, скани, персональні документи та робочі архіви **не входять у release**. Taxo зберігає робочі дані в окремому workspace, тому оновлення програми не повинно вимагати повторного введення даних.

Перед оновленням або масовими змінами зробіть резервну копію. Для перенесення використовуйте штатну **«Повна копія / перенесення…»**.

## Документація

[Огляд системи](docs/SYSTEM_OVERVIEW.md) · [Стан продукту](docs/PRODUCT_STATUS.md) · [Збереження документів](docs/DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md) · [Інструкція користувача](docs/guides/USER_MANUAL.md) · [Короткий старт](docs/guides/QUICK_START.md) · [Адміністрування і backup](docs/guides/ADMIN_GUIDE.md) · [Персонал](docs/guides/PERSONNEL_GUIDE.md) · [Звіти](docs/guides/REPORTS_GUIDE.md) · [Тахограф](docs/guides/TACHOGRAPH_GUIDE.md) · [Типові проблеми](docs/guides/TROUBLESHOOTING.md) · [Експлуатація та СТОІР](docs/guides/OPERATIONS_STOIR_GUIDE.md) · [Історія випусків](docs/releases/RELEASE_INDEX.md)

Для відновлення розробки джерелом істини є [START_HERE.md](START_HERE.md), актуальні state/handoff-файли та live GitHub.

Taxo is **proprietary software**. Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE.md](LICENSE.md).
