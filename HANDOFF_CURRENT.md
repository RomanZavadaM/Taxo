# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r2; Current Test = 10.26-r4.**

- **Stable/Latest:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=true.
- **Previous Test / rollback:** [v10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3), exact source `9bc49065483b26a58064ce6f632bc82751018504`, 8 assets.
- **Previous Stable / rollback:** [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.

## 10.26-r4 — правильна модель ТЦК-закріплення

- ТЦК-зв'язок **many-to-many**: один водій / працівник може бути явно закріплений за кількома автобусами / ТЗ, у тому числі на той самий період.
- Одне ТЗ може мати **0, 1 або кілька** ТЦК-працівників.
- Власний / балансовий автобус без ТЦК-водія є допустимим станом, наприклад для несправного, резервного або фактично неукомплектованого ТЗ.
- Таке ТЗ **не зникає з відомості**: воно лишається у PDF/XLSX, а поля працівника порожні.
- Відсутність ТЦК-працівника більше не є validation error і не блокує формування відомості.
- Якщо працівник є, він береться тільки з явного persisted `vehicle_military_transport_workers` на дату відомості.
- Operational driver↔vehicle не підставляється мовчки і не змінюється цим контуром.
- Перекриття строків блокується тільки для дубля тієї самої пари **employee + vehicle**; той самий employee на іншому vehicle допустимий.
- У UI ТЗ без працівника показується як **«Без закріплення»**.

## Перевірка і випуск

- Product PR #719 merged; exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Exact-source main: START #46379830771 — **1795/1795 PASS**; Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #720 merged as `c6d918ca848913f8a7723f7421f44b01ac2375e6`; trigger checks: START #46380815311 — 1795/1795 PASS; Windows #46380815284, Win7 #46380815288, macOS #46380815292 — SUCCESS.
- Publisher #46381757326 — SUCCESS.
- `v10.26-r4` — 8 canonical assets, prerelease=true, exact target `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Stable/Latest лишається `v10.26-r2`.
- Issue #710 — **OPEN**, до ручного приймання власником.

## Що далі

Наступна безпечна дія — **ручне приймання v10.26-r4 власником** по трьох сценаріях:
1. один водій → два автобуси на одну дату;
2. автобус без ТЦК-водія → лишається у відомості та PDF/XLSX;
3. автобус із водієм → ПІБ зберігається після повторного відкриття й потрапляє у PDF/XLSX.

Stable не просувати без прямого рішення власника.

**Єдине сховище документів** лишається окремою наступною продуктною лінією; її preflight зафіксовано в Issue #289, але нову кодову ревізію до закриття цього checkpoint не починати.
