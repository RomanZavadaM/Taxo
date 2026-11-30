# Taxo / Driver Worktime

🇺🇦 [Українська](README.md) · 🇬🇧 [English](docs/i18n/README.en.md) · 🇩🇪 [Deutsch](docs/i18n/README.de.md) · 🇪🇸 [Español](docs/i18n/README.es.md) · 🇫🇷 [Français](docs/i18n/README.fr.md) · 🇰🇷 [한국어](docs/i18n/README.ko.md) · 🇯🇵 [日本語](docs/i18n/README.ja.md)

**Taxo — настільна система для роботи автотранспортного підприємства:** працівники й транспорт, графіки та робочий час, шляхові листи, накази, документи, технічне обслуговування, звіти й резервування.

## Поточний випуск

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).**  
8 canonical assets, exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, `prerelease=false`, GitHub Latest.

**Current Test: [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).** 8 canonical assets, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, `prerelease=true`. Stable/Latest лишається 10.26-r2. Previous Test: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).

### Що перевіряти у Current Test 10.26-r4

- Один водій / працівник може бути явно закріплений за **кількома автобусами / ТЗ**, у тому числі на той самий період.
- Одне ТЗ може мати **0, 1 або кілька** ТЦК-працівників.
- Власний / балансовий автобус **без водія** лишається у відомості; це допустимо, зокрема для несправного, резервного або неукомплектованого ТЗ.
- PDF/XLSX формуються і для ТЗ без водія; поле працівника лишається порожнім.
- Відсутність працівника не є validation error і не блокує експорт.
- Робоча пара водій↔ТЗ не підміняє ТЦК-закріплення автоматично.
- Issue #710 лишається відкритим до ручного приймання власником.

### Що додано у 10.26-r2

- У картці вибраного ТЗ доступні **«Працівники для ТЦК…»** — окреме явне закріплення працівника за автомобілем для відомості ТЦК.
- Чинне ТЦК-закріплення можна відкрити через **«Редагувати…»** або подвійний клік.
- Без видалення й повторного додавання змінюються **строк чинності** та **примітка**; примітка видима у таблиці.
- Перевірка не дозволяє перекривні строки для того самого працівника й ТЗ.
- Робоча пара **водій↔ТЗ** залишається окремою: Taxo не підміняє її ТЦК-закріпленням і навпаки.
- Видалення прямо пояснює, що прибирається лише ТЦК-закріплення для вибраного ТЗ.

Перевірка Stable: START **1780/1780 PASS**; Windows, Windows 7, macOS Intel/ARM — SUCCESS; Windows/Win7 Defender та post-scan integrity — PASS.

## Можливості

- **Працівники та документи.** Картки персоналу й водіїв, ролі, документи, строки дії та локальні вкладення.
- **Графіки та робочий час.** Планування змін і маршрутів, табель, план/факт, поділені зміни та місячні підсумки.
- **Контроль водія.** Робота, керування, перерви й відпочинок, звіти та 60-денний реєстр діяльності.
- **Транспорт і СТОІР.** Картки ТЗ, пробіг, документи, технічне обслуговування, ремонти та контроль готовності.
- **Експлуатація.** Шляхові листи, накази, явні пари водій–ТЗ, учасники наказів, DOCX/PDF/JPG, перегляд і друк.
- **Документи.** Власні шаблони, контрольовані Word-редакції, PDF/друк, сховище готових документів, скани паперових оригіналів, паперовий підпис, фільтри та власні папки.
- **Кореспонденція.** Вхідні/вихідні журнали, нумерація, вкладення, фактичні стани й строки, справи/теми та ланцюжки листування.
- **Інструктажі й стажування.** Програми, планування, відомості підписів, листи стажування та підготовлені документи.
- **Тахограф, звіти й резервування.** Аналогові тахокарти, PDF/Excel-звіти та резервні копії робочого сховища.

## Завантаження

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)**

- **Windows 10/11 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_Setup_Windows_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_Windows_x64_Portable.zip)
- **Windows 7 SP1 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_Setup_Windows7_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_Windows7_x64_Portable.zip)
- **macOS:** [Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_macOS_arm64_Portable.zip) · [Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_macOS_x86_64_Portable.zip)
- **START / контрольні суми:** [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt)

### Current Test 10.26-r4

- [Повний Test release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)
- **Windows 10/11 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows_x64_Portable.zip)
- **Windows 7 SP1 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows7_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows7_x64_Portable.zip)
- **macOS:** [Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_arm64_Portable.zip) · [Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_x86_64_Portable.zip)
- **START / контрольні суми:** [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt)

## Дані та резервування

Робочі бази й документи зберігайте в окремій папці робочого сховища та робіть резервну копію перед оновленням. Файли, які Taxo бере під власне зберігання, мають контрольовану копію у workspace; повний backup призначений для відновлення даних разом із такими файлами. Паперовий підпис, скан і криптографічний підпис — різні стани й не повинні підміняти один одного.

## Документація

[Огляд системи](docs/SYSTEM_OVERVIEW.md) · [Посібник користувача](docs/guides/USER_MANUAL.md) · [Короткий старт](docs/guides/QUICK_START.md) · [Експлуатація та СТОІР](docs/guides/OPERATIONS_STOIR_GUIDE.md) · [Історія випусків](docs/releases/RELEASE_INDEX.md)

Для продовження розробки джерелом істини є [START_HERE.md](START_HERE.md), фактичний GitHub і поточні handoff/state-файли. Видані теги не пересуваються і номери ревізій не використовуються повторно; Stable змінюється лише прямим рішенням власника.

Taxo is **proprietary software**. Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE.md](LICENSE.md).
