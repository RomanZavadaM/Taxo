# Переклади README Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Стан релізів — 08.12.2026:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 чисто названих Stable assets. **Current Test = v10.29-r5**, exact immutable source `f56c4dce5976874676e739f78ab06ea792509819`, 8 assets, prerelease=true; START **1983/1983 PASS**, Windows/Windows 7/macOS Intel+ARM — SUCCESS, Defender/integrity — PASS; publisher #48155254833 / run #155 — SUCCESS. r5 — вузький behavior-preserving крок Issue #290: `parse_hours`, `duration_minutes`, `segment_duration`, `_interval_overlap_minutes` винесено з `main.py` у `src/taxo/clock_durations.py`; `main.py` 15 041 → 15 018 рядків. UI, DB/schema, plan/fact, розрахунки та вміст звітів, storage/backup, офіційні форми й дані користувача не змінені. Issues #164/#290/#556 лишаються OPEN.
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

- **Stable/Latest:** [10.29-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r1), exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.29-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r4), exact source `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`, 8 assets, prerelease=true; START 1975/1975 + platform/security PASS; publisher #48102386525 SUCCESS.
- Stable promotion publisher #47406626938 — SUCCESS; tag, product source та asset IDs/SHA-256 не змінювалися.
- **Previous Stable / rollback:** 10.28-r3.
- Exact-source proof: START 1912/1912; Windows/Win7/macOS Intel/ARM + Defender/integrity PASS.

Усі мовні README та повні guide-дерева описують однакові Stable 10.29-r1 і Current Test 10.29-r4. r4 — architecture-only Issue #290: кадрові helper-и перенесено в `src/taxo/personnel_values.py`, `main.py` 15 057 → 15 041, без зміни UI/business behavior, DB/schema, plan/fact або storage.

## Локалізація Stable 10.29-r1

Runtime UI та installer підтримують **uk/en/de/es/fr/ko/ja/zh-CN**. Українська лишається канонічною мовою persisted business values; переклад виконується тільки на display-рівні. Довільні ПІБ/назви/шляхи/URL та офіційні українські вихідні форми не перекладаються мовчки. Повний актуальний набір користувацької й адміністративної документації підтримується всіма мовами проєкту.
