# Переклади README Taxo

Головний README і повна робоча документація Taxo ведуться українською.

Публічний короткий опис доступний:
- 🇺🇦 [Українською](../../README.md)
- 🇬🇧 [English](README.en.md)
- 🇩🇪 [Deutsch](README.de.md)
- 🇪🇸 [Español](README.es.md)
- 🇫🇷 [Français](README.fr.md)
- 🇰🇷 [한국어](README.ko.md)
- 🇯🇵 [日本語](README.ja.md)

## Актуальний стан

- **Stable/Latest:** [10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), exact product source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** окремої новішої тестової версії після переведення r1 у Stable немає; наступна вільна ревізія — 10.27-r2.
- **Перевірка:** START 1839/1839; exact-source Windows/Win7/macOS + Defender/integrity PASS.

Усі мовні README описують однаковий стан: r1 став Stable за рішенням власника 01.12.2026. Це architecture-only slice Issue #290 без зміни бізнес-поведінки; документні можливості r5–r9 лишаються чинними.

## Важливо про локалізацію

Ці файли — **переклади README/публічного опису**, а не мовні пакети інтерфейсу.

- UI застосунку Taxo зараз український.
- Runtime-перемикача мови UI/i18n-механізму немає.
- Windows installer має українську та англійську мови.

Фактичний стан продукту визначають український README, `PROJECT_STATE.md`, `HANDOFF_CURRENT.md` і live GitHub.
