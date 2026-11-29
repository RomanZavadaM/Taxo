# HANDOFF_CURRENT — Taxo

**29.11.2026 — Stable/Latest = 10.26-r2; новішого Current Test немає.**

- **Stable/Latest:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Previous Stable / rollback:** [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.
- **Older rollback:** [v10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.

## 10.26-r2 — ТЦК-закріплення

- У картці вибраного ТЗ є пряма дія **«Працівники для ТЦК…»**.
- Для чинного закріплення є **«Редагувати…»** і редагування подвійним кліком.
- Без видалення й повторного додавання змінюються **строк чинності** та **примітка**.
- Примітка показується окремою колонкою.
- Перевірка не дозволяє перекривні строки для того самого працівника й ТЗ.
- Робоча пара водій↔ТЗ лишається окремою; Taxo не підміняє її ТЦК-закріпленням.
- Видалення прямо повідомляє, що прибирається саме ТЦК-закріплення для вибраного ТЗ.

## Перевірка і promotion

- Product exact source: `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Exact-source main: START #46303617483 — **1780/1780 PASS**; Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS; Defender/integrity PASS.
- Test publisher #46304908466 — SUCCESS.
- Stable promotion PR #706 merged as `ae680a61eb5ecaffad2ca999dc60abe8422eb434`.
- Stable publisher #46307587812 — SUCCESS.
- `v10.26-r2` — 8 assets, prerelease=false, GitHub Latest, exact target `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Issue #237 — CLOSED / completed.

## Що далі

README/локалізації та release/state docs під Stable 10.26-r2 завершені й злиті PR #707 як `b5b4fc368248d22512aef3497e23b2943891db46`.

Наступний продуктний крок брати тільки з актуального START_HERE/плану. **Єдине сховище документів** лишається окремою наступною лінією і в 10.26-r2 не змішувалося.
