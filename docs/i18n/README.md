# Переклади README Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Стан релізів — 05.12.2026:** Stable/Latest — **v10.28-r3**. Current Test — **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM та Defender/integrity — PASS; publisher #47552575001 SUCCESS. r7 вирівнює меню **«Розділи»** з кадровим sidebar: у звичайній навігації лишається один канонічний **«Працівники»** → Реєстр; дубльовані section entries **«Табель»** і **«Графік водіїв»** прибрані з цього меню, але legacy/core/service routes, табель і графік лишаються доступні через Personnel/compatibility routes. DB/schema, plan/fact, розрахунки, storage/backup, report content, filename helpers та офіційні форми не змінені.
<!-- TAXO_RELEASE_STATE_END -->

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

- **Stable/Latest:** [10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3), exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- Stable promotion publisher #47406626938 — SUCCESS; tag, product source та asset IDs/SHA-256 не змінювалися.
- **Current Test:** окремого новішого Current Test немає.
- **Previous Stable / rollback:** 10.27-r4.
- Exact-source proof: START 1912/1912; Windows/Win7/macOS Intel/ARM + Defender/integrity PASS.

Усі мовні README та повні guide-дерева описують однаковий Stable 10.28-r3. r1/r2 прибирають внутрішні ID з suggested filename prepared DOCX/PDF; r3 — architecture-only Issue #290: route schedule/time helpers перенесено в `src/taxo/route_schedule.py`, `main.py` 15 580 → 15 473, без зміни UI/business behavior, DB/schema або storage.

## Локалізація Stable 10.28-r3

Runtime UI та installer підтримують **uk/en/de/es/fr/ko/ja/zh-CN**. Українська лишається канонічною мовою persisted business values; переклад виконується тільки на display-рівні. Довільні ПІБ/назви/шляхи/URL та офіційні українські вихідні форми не перекладаються мовчки. Повний актуальний набір користувацької й адміністративної документації підтримується всіма мовами проєкту.
