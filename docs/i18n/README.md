# Переклади README Taxo

Головний і нормативний опис продукту — [український README](../../README.md).

- **Stable / Latest:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), 8 файлів, exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.
- **Current Test:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 файлів, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=true.
- **Попередня Stable / rollback:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

10.26-r4 коригує модель ТЦК: один працівник може бути закріплений за кількома ТЗ; одне ТЗ може мати 0/1/кілька працівників; ТЗ без працівника лишається у відомості й не блокує PDF/XLSX; Issue #710 OPEN до ручного приймання.

10.26-r4 виправляє модель ТЦК на many-to-many: один працівник може бути на кількох ТЗ; ТЗ може мати 0/1/кілька працівників; own/balance ТЗ без працівника лишається у відомості та PDF/XLSX з порожнім полем. Issue #710 OPEN до ручного приймання.

10.26-r2 зберігає окреме TCC employee↔vehicle закріплення і додає пряме «Редагувати…»/подвійний клік для строків та примітки без remove + re-add; робочий водій лишається окремим. Issue #237 закрито як completed.

Переклади: 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Український README має пріоритет, якщо переклад і поточний стан GitHub суперечать один одному.
