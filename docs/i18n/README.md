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
- 🇨🇳 [简体中文](README.zh-CN.md)

## Актуальний стан

- **Stable/Latest:** [10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3), exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=true, publisher #47402635644 SUCCESS.
- **Перевірка r4:** START 1876/1876; exact-source Windows/Win7/macOS + Defender/integrity PASS; promotion publisher #47096686322 SUCCESS.
- **Previous Stable / rollback:** 10.27-r1.

Усі мовні README описують однаковий стан: Stable r4 лишається Latest; Current Test 10.28-r3 — architecture-only Issue #290: route schedule/time helpers перенесено в `src/taxo/route_schedule.py`, `main.py` 15 580 → 15 473, без зміни UI/business behavior, DB/schema або storage. Issue #290 лишається відкритим для наступних малих extraction.

## Локалізація Stable 10.27-r4

Runtime UI та installer підтримують **uk/en/de/es/fr/ko/ja/zh-CN**. Українська лишається канонічною мовою persisted business values; переклад виконується тільки на display-рівні. Довільні ПІБ/назви/шляхи/URL та офіційні українські вихідні форми не перекладаються мовчки. Повний актуальний набір користувацької й адміністративної документації підтримується всіма мовами проєкту.
