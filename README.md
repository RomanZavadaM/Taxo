# Taxo / Driver Worktime

🇺🇦 [Українська](README.md) · 🇬🇧 [English](docs/i18n/README.en.md) · 🇩🇪 [Deutsch](docs/i18n/README.de.md) · 🇪🇸 [Español](docs/i18n/README.es.md) · 🇫🇷 [Français](docs/i18n/README.fr.md) · 🇰🇷 [한국어](docs/i18n/README.ko.md) · 🇯🇵 [日本語](docs/i18n/README.ja.md)

**Taxo — настільна система для роботи автотранспортного підприємства:** працівники й транспорт, графіки та робочий час, шляхові листи, накази, документи, технічне обслуговування, звіти, ТЦК-відомість та резервування.

## Stable / Latest

**[Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)** — Stable/Latest від 30.11.2026.

- exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`;
- 8 canonical assets;
- `prerelease=false`, GitHub Latest;
- START — **1795/1795 PASS**;
- Windows, Windows 7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender та post-scan integrity — PASS.

**Новішого Current Test зараз немає.** Попередній Stable / rollback: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## Що входить у 10.26-r4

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

## Завантаження

**Windows 10/11 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows_x64_Portable.zip)

**Windows 7 SP1 x64:** [інсталятор](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Setup_Windows7_x64.exe) · [portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_Windows7_x64_Portable.zip)

**macOS:** [Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_arm64_Portable.zip) · [Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_macOS_x86_64_Portable.zip)

**START / source:** [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt)

## Дані й оновлення

Робочі SQLite-бази, скани, персональні документи та робочі архіви **не входять у release**. Taxo зберігає робочі дані в окремому workspace, тому оновлення програми не повинно вимагати повторного введення даних.

Перед оновленням або масовими змінами зробіть резервну копію. Для перенесення використовуйте штатну **«Повна копія / перенесення…»**.

## Документація

[Огляд системи](docs/SYSTEM_OVERVIEW.md) · [Інструкція користувача](docs/guides/USER_MANUAL.md) · [Короткий старт](docs/guides/QUICK_START.md) · [Адміністрування і backup](docs/guides/ADMIN_GUIDE.md) · [Персонал](docs/guides/PERSONNEL_GUIDE.md) · [Звіти](docs/guides/REPORTS_GUIDE.md) · [Тахограф](docs/guides/TACHOGRAPH_GUIDE.md) · [Типові проблеми](docs/guides/TROUBLESHOOTING.md) · [Експлуатація та СТОІР](docs/guides/OPERATIONS_STOIR_GUIDE.md) · [Історія випусків](docs/releases/RELEASE_INDEX.md)

Для відновлення розробки джерелом істини є [START_HERE.md](START_HERE.md), актуальні state/handoff-файли та live GitHub.

Taxo is **proprietary software**. Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE.md](LICENSE.md).
