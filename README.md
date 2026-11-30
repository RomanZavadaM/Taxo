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

### Current Test — 10.26-r7

**[Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7)** опубліковано як Current Test/prerelease — третій логічний етап Issue #289 «Єдиний каталог документів».

- exact immutable product/tag target: `b411ba4e982a97fa2892e8b9dfcef7785959cb05`;
- release-trigger merge: `a09916b021db42463a7ed03382cbf2db299533ef`; publisher #46474095549 — SUCCESS;
- final exact-source CI: START #46471877930 — SUCCESS; Windows #46471878052 — SUCCESS; Win7 #46471878583 — SUCCESS; macOS #46471878116 — SUCCESS; Defender/integrity PASS;
- prerelease=true; 8 canonical assets.

Усі посилання на встановлення нижче навмисно ведуть на **Stable 10.26-r4**; Current Test r7 призначений для перевірки єдиного каталогу документів, тахографічних сканів і точного переходу до їхнього вихідного запису.

## Що додано у 10.26-r7

### Тахографічні скани у єдиному каталозі

r7 додає **сьоме джерело каталогу — тахографічні скани** без створення другої фізичної бази документів:

- bytes лишаються у `Data/TachographScans`, metadata — у тахографічній БД; stable ID — `discs.id`;
- каталог читає джерело read-only, перевіряє межу керованого каталогу та показує поточні size/SHA256 без запису назад;
- **«Відкрити вибране»** відкриває наявний скан;
- **«Перейти до джерела»** відкриває вкладку «Тахограф» і фокусує exact `discs.id`;
- перехід з каталогу не запускає автоматичне розпізнавання і не змінює intervals/status;
- логічні «Мої папки» використовують ключ `tachograph_scan:<id>` без дублювання bytes;
- тахографічна БД резервується штатно; самі скани входять у повну копію за штатної опції `include_tacho_scans`, а restore зберігає workspace-relative шлях;
- інструктажі/інструкції та prepared outputs не дублюються, бо вже проходять через PaperDocuments/DocumentVault; СТОІР не має власного file tree; шляхівки відкладені до окремого доказу exact file↔row ownership.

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

## Test 10.26-r6

[Сторінка Test-релізу v10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6) — для перевірки єдиного read-only каталогу та точного переходу до вихідних записів. Для щоденної Stable/Latest роботи лишається r4.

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
