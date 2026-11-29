# HANDOFF_CURRENT — Taxo

**29.11.2026 — Stable/Latest = 10.25-r10. Новішого Test ще немає.**

- **Stable/Latest:** [v10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact product source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 canonical assets, prerelease=false, draft=false, GitHub Latest.
- **Previous Stable / rollback:** [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), exact source `e3770aa72b0744eee192979a2e569651bac4f257`.
- Stable promotion PR #694 merged as `6ad07f953e840472f4cc235259983370ba6a33d6`.
- Promotion verification head `594d132e9636b9112a4b88ece3417cae97ff794c`: START #46289013149 — **1771/1771 PASS**; Windows #46289013131, Win7 #46289013175, macOS #46289013219 — SUCCESS; Windows Defender/integrity PASS.
- Publisher #46289575653 — SUCCESS; existing immutable release was promoted, tag/source/assets were not rebuilt or moved.

## Підтверджений функціонал Stable 10.25-r10

- Лінія Інструктажів: програми/редакції, квартальне планування, подієві заходи, frozen participants, підготовка і людський fill→review→save→DOCX шлях.
- Відомість ТЦК: окреме явне закріплення працівника за ТЗ, незалежне від робочого водія; ВОС, військове звання, адреса і строки.
- Державні XLSX / Дія: compare/fill-empty/update, атомарне застосування робочих полів, військового профілю, документів, lossless raw snapshot і reconciliation з read-back перед commit та повним rollback.

## Відомий acceptance-дефект

29.11 власник підтвердив: TCC-закріплення за даними є, але керування ним заховане у вікні відомості. У картці/панелі вибраного авто має бути пряма дія **«Працівники для ТЦК…»**. Робоча пара водій↔ТЗ лишається окремою; автоматичної підміни не робити. Feedback записано в Issue #237.

## Що далі

**Єдина наступна продуктова дія: 10.26-r1 — винести керування окремим працівником для ТЦК у контекст вибраного ТЗ, використавши чинне TCC assignment storage/dialog, і пройти regression + Test release.**

Issue #237 лишається OPEN до повторного ручного owner acceptance 10.26-r1.

**Єдине сховище документів поки НЕ починати.**

Recovery: `START_HERE.md → HANDOFF_CURRENT.md → PROJECT_STATE.md → private profile/taxo → live GitHub`.
