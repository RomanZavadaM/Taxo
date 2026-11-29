# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після переведення v10.26-r2 у Stable/Latest.**

## Поточні випуски
- **Stable/Latest:** v10.26-r2 — exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** новішого Test після Stable 10.26-r2 немає.
- **Previous Stable / rollback:** v10.26-r1 — exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.
- **Older rollback:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.

## 10.26-r2
- У вибраному ТЗ доступне окреме явне **«Працівники для ТЦК…»**.
- Чинне TCC employee↔vehicle закріплення має **«Редагувати…»** і double-click edit.
- Строки чинності та примітка редагуються без remove + re-add; примітка видима в таблиці.
- Overlap guard збережений.
- Працівник/ТЗ не підмінюються мовчки; operational driver↔vehicle assignment лишається окремим.
- Remove confirmation прямо пояснює область дії.

## Перевірка й випуск
- Product exact source: `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Exact-source main: START #46303617483 — **1780/1780 PASS**; Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS; Defender/integrity PASS.
- Test publisher #46304908466 — SUCCESS, 8 canonical assets.
- Stable promotion PR #706 merged as `ae680a61eb5ecaffad2ca999dc60abe8422eb434`.
- Stable publisher #46307587812 — SUCCESS; existing v10.26-r2 promoted without rebuilding assets.
- Release `v10.26-r2`: prerelease=false, GitHub Latest, exact target `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Issue #237 — CLOSED / completed.

## Historical immutable rollback anchors
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`. This anchor is retained for regression and installer/bundle compatibility checks; it does not change the current Stable/Latest assignment.

## Next
Stable/readme normalization is complete: docs PR #707 merged as `b5b4fc368248d22512aef3497e23b2943891db46`.

The next product line may proceed from START_HERE/HANDOFF. Unified document storage remains the separate next task and was not mixed into 10.26-r2.
