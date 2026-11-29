# HANDOFF_CURRENT — Taxo

**29.11.2026 — Stable/Latest = 10.26-r1; Current Test = 10.26-r2.**

- **Stable/Latest:** [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 canonical assets, prerelease=true.
- **Previous Stable / rollback:** [v10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 canonical assets.

## 10.26-r2 — редагування ТЦК-закріплення

- У вікні **«Працівники для ТЦК»** для чинного закріплення є явна дія **«Редагувати…»**.
- Подвійний клік по рядку відкриває те саме редагування.
- Без видалення й повторного додавання змінюються **строк чинності** та **примітка**.
- Примітка показується окремою колонкою.
- Перевірка не дозволяє створити перекривні строки для того самого працівника й ТЗ.
- Працівник і автомобіль під час такого редагування не підміняються; робоча пара водій↔ТЗ лишається окремою.
- Текст видалення уточнений: прибирається саме ТЦК-закріплення для вибраного ТЗ, робоча пара не змінюється.

## Перевірка і публікація

- Product PR #703, final head `7abbf832d00facc130577db0667c8cfede7c2120`: START #46303054122 — **1780/1780 PASS**; Windows #46303054094, Win7 #46303054071, macOS #46303054103 — SUCCESS; Defender/integrity PASS.
- PR #703 merged → exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Exact-source main: START #46303617483 — **1780/1780 PASS**; Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #704 merged as `f76b422d09e6a8ec76b557dea138c4a23dd96789`.
- Publisher #46304908466 — SUCCESS.
- Release `v10.26-r2`: 8 canonical assets, prerelease=true, exact target `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Stable/Latest **не змінено**: `v10.26-r1` лишається GitHub Latest.

## Що далі

**Наступна дія — ручне приймання 10.26-r2 власником.** Перевірити маршрут **Авто → вибране ТЗ → «Працівники для ТЦК…»**: кнопку «Редагувати…», подвійний клік, збереження строків і примітки після повторного відкриття, ВОС/військове звання/адресу, незалежність від робочого водія та зрозуміле видалення.

Issue #237 лишається **OPEN** до цього ручного приймання.

**Єдине сховище документів поки НЕ починати.**

Recovery: `START_HERE.md → HANDOFF_CURRENT.md → PROJECT_STATE.md → private profile/taxo → live GitHub`.
