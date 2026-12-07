# Переклади README Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Стан релізів — 07.12.2026:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 незмінних canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM — SUCCESS; Defender/integrity — PASS. Test publisher #47823128673 і Stable promotion publisher #47826029577 — SUCCESS; promotion перевикористав той самий tag/source/assets без rebuild або tag move. Попередній Stable / rollback — **v10.28-r3**. r1 повертає прямі **«Табель обліку» / «Графіки» / «Звіти»**, зберігаючи **Працівники → Реєстр / Планування / Табель / Звіти** як додатковий шлях. DB/schema, plan/fact, storage/backup та офіційні форми не змінені. Issues #164/#556 лишаються OPEN для ширшого/manual UX acceptance.

> **Stable assets:** опубліковані файли 10.29-r1 мають чисті назви без службового `candidate`; version/tag/product source не змінені, пакети не перебудовувалися.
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

- **Stable/Latest:** [10.29-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r1), exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- Stable promotion publisher #47406626938 — SUCCESS; tag, product source та asset IDs/SHA-256 не змінювалися.
- **Current Test:** окремого новішого Current Test немає.
- **Previous Stable / rollback:** 10.28-r3.
- Exact-source proof: START 1912/1912; Windows/Win7/macOS Intel/ARM + Defender/integrity PASS.

Усі мовні README та повні guide-дерева описують однаковий Stable 10.29-r1. r1/r2 прибирають внутрішні ID з suggested filename prepared DOCX/PDF; r3 — architecture-only Issue #290: route schedule/time helpers перенесено в `src/taxo/route_schedule.py`, `main.py` 15 580 → 15 473, без зміни UI/business behavior, DB/schema або storage.

## Локалізація Stable 10.29-r1

Runtime UI та installer підтримують **uk/en/de/es/fr/ko/ja/zh-CN**. Українська лишається канонічною мовою persisted business values; переклад виконується тільки на display-рівні. Довільні ПІБ/назви/шляхи/URL та офіційні українські вихідні форми не перекладаються мовчки. Повний актуальний набір користувацької й адміністративної документації підтримується всіма мовами проєкту.
