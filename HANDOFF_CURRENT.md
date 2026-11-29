# HANDOFF_CURRENT — Taxo

**29.11.2026 — Stable/Latest = 10.25-r10; Current Test = 10.26-r1.**

- **Stable/Latest:** [v10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact product source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 canonical assets, prerelease=true, draft=false.
- **Previous Stable / rollback:** [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), exact source `e3770aa72b0744eee192979a2e569651bac4f257`.

## 10.26-r1 — ТЦК-працівник у контексті автомобіля

- У панелі вибраного ТЗ додано пряму дію **«Працівники для ТЦК…»**.
- Вона відкриває той самий explicit TCC employee↔vehicle store/dialog, що й відомість ТЦК.
- ПІБ, рік народження, ВОС, військове звання, адреса та строки лишаються в одному механізмі.
- Робоча пара водій↔ТЗ не змішується з TCC-парою; автоматичної підміни немає.
- **«Взяти робоче закріплення»** лишається тільки явною дією користувача.
- Кнопка включена в чинне адаптивне компонування панелі ТЗ.

## Перевірка і публікація

- Candidate head `6cb059e61c636a578bdef8b18219b1c61b7d3cd3`: START #46291451834 — **1776/1776 PASS**; Windows #46291451741, Win7 #46291451617, macOS #46291451619 — SUCCESS; Defender/integrity PASS.
- Product PR #696 merged → exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Exact-source START #46291940290 — **1776/1776 PASS**; Windows #46291940374, Win7 #46291940350, macOS #46291940315 — SUCCESS; Defender/integrity PASS.
- Release trigger PR #697 merged as `d6b3f579ec7684955043c632276e954d1059423d`.
- Publisher #46293063554 — SUCCESS.
- Release `v10.26-r1`: 8 canonical assets, prerelease=true, exact target `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Stable/Latest лишається `v10.25-r10`.

## Що далі

**Єдина наступна дія — ручне owner acceptance 10.26-r1.** Pre-acceptance static review уже знайшов відомий UX-дефект: у діалозі є «Додати працівника…», «Взяти робоче закріплення» і «Прибрати», але немає явного «Редагувати»/double-click edit для чинного TCC-закріплення. Тому строки/примітку зараз можна змінити лише через «прибрати → додати заново». Також текст видалення «лише з цієї відомості» може вводити в оману щодо області дії. Під час ручного приймання перевірити це окремо разом із ВОС/званням/адресою та незалежністю від робочого водія.

Issue #237 лишається OPEN до цього ручного приймання.

**Єдине сховище документів поки НЕ починати.**

Recovery: `START_HERE.md → HANDOFF_CURRENT.md → PROJECT_STATE.md → private profile/taxo → live GitHub`.
