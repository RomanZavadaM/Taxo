# Переклади README Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Стан релізів — 08.12.2026:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 чисто названих Stable assets. **Current Test = v10.29-r2**, exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`, 8 assets, prerelease=true; exact-source START **1961/1961 PASS**, Windows/Windows 7/macOS Intel+ARM — SUCCESS, Defender/integrity — PASS; publisher #48036247867 — SUCCESS. r2 — вузький behavior-preserving крок Issue #290: `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` винесено з `main.py` у `src/taxo/calendar_values.py`; `main.py` 15 141 → 15 120 рядків. UI, DB/schema, plan/fact, звіти, storage/backup, офіційні форми та дані користувача не змінені. Issues #164/#290/#556 лишаються OPEN.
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
