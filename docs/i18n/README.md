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

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, exact target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, 8 canonical assets.
- **Publish proof:** final exact-source Windows/Win7/macOS + Defender/integrity PASS; guarded publisher #46474095549 SUCCESS.

Усі мовні README описують однаковий стан: r7 додає тахографічні скани до read-only каталогу за stable `discs.id`, без переносу або дублювання bytes; exact source navigation не запускає автоматичне розпізнавання.

## Важливо про локалізацію

Ці файли — **переклади README/публічного опису**, а не мовні пакети інтерфейсу.

- UI застосунку Taxo зараз український.
- Runtime-перемикача мови UI/i18n-механізму немає.
- Windows installer має українську та англійську мови.

Фактичний стан продукту визначають український README, `PROJECT_STATE.md`, `HANDOFF_CURRENT.md` і live GitHub.
