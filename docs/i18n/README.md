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
- **Current Test:** [10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, 8 canonical assets.
- **Publish proof:** START 1835/1835; exact-source Windows/Win7/macOS + Defender/integrity PASS; guarded publisher #46639423269 SUCCESS.

Усі мовні README описують однаковий стан: r10 — architecture-only slice Issue #290, що виносить одометр/пробіг шляхівки з `main.py` у `waybill_odometer.py` без зміни поведінки. Документні можливості r5–r9 лишаються чинними; Issue #289 завершений після fresh inventory; generated/export `Output` не є catalog source лише через факт створення файла.

## Важливо про локалізацію

Ці файли — **переклади README/публічного опису**, а не мовні пакети інтерфейсу.

- UI застосунку Taxo зараз український.
- Runtime-перемикача мови UI/i18n-механізму немає.
- Windows installer має українську та англійську мови.

Фактичний стан продукту визначають український README, `PROJECT_STATE.md`, `HANDOFF_CURRENT.md` і live GitHub.
