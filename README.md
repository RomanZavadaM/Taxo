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

### Current Test — 10.26-r5

**[Taxo 10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5)** опубліковано як Current Test/prerelease — перший крок Issue #289 «Єдине сховище документів».

- exact immutable product/tag target: `61cf2e6f7cbf28fe8673d02825f204b5d388586e`;
- release-trigger merge: `f98808499e7ffd7ff00477f19044ad3cedaecb3b`; publisher #46418443473 — SUCCESS;
- exact-main CI: START #46415744015 — SUCCESS; Windows #46415744040 — SUCCESS; Win7 #46415744087 — SUCCESS; macOS #46415744133 — SUCCESS; Defender/integrity PASS;
- prerelease=true; 8 canonical assets.

**Current Test:** [v10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5) — prerelease=true, 8 canonical assets, exact product target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`; publisher #46418443473 — SUCCESS. Тому всі посилання на завантаження нижче правильно ведуть на Stable 10.26-r4.

## Що додано у 10.26-r5

### Єдиний каталог документів без дублювання файлів

Загальний каталог «Документи» тепер read-only показує ще три наявні джерела:

- **Кореспонденція** — записи реєстру та контрольовані вкладення;
- **Документи працівників** — записи `employee_documents`;
- **Документи ТЗ** — записи `vehicle_documents`.

Правила r5:

- каталог **не копіює, не переносить, не перейменовує і не видаляє** вихідні файли;
- власником файла і метаданих лишається вихідний модуль;
- для працівників і ТЗ використовуються стабільні Taxo ID, а не збіг ПІБ/назв;
- однакові ПІБ, номери або дати не зливають різні записи;
- для контрольованих копій документів ТЗ перевіряються наявність, розмір і SHA256;
- вкладення кореспонденції відкриваються через штатну integrity-перевірку;
- «Мої папки» зберігають лише логічне членство документа, без другої копії bytes;
- backup/restore продовжує використовувати штатні доменні сховища;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне сортування файлів у r5 не виконуються.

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

## Test 10.26-r5

[Сторінка Test-релізу v10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5) — для перевірки нової єдиної read-only індексації документів. Для щоденної Stable/Latest роботи лишається r4.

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
