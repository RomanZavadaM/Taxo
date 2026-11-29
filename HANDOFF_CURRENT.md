# HANDOFF_CURRENT — Taxo

**29.11.2026 — Stable/Latest = 10.26-r2; Current Test = 10.26-r3.**

- **Stable/Latest:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3), exact product source `9bc49065483b26a58064ce6f632bc82751018504`, 8 canonical assets, prerelease=true.
- **Previous Stable / rollback:** [v10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1), exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.

## 10.26-r3 — водій / працівник для відомості ТЦК

- У картці ТЗ основний вхід — **«Водій для ТЦК…»**; основний список бере активних водіїв.
- Окремо лишено **«Додати працівника…»**, бо для ТЦК може бути потрібна інша особа, ніж робочий водій.
- ТЦК-закріплення не підміняє operational driver↔vehicle і не створюється з нього мовчки.
- Нове або відредаговане закріплення мусить діяти **на дату відомості**.
- Після запису Taxo перечитує persisted link на ту саму дату до commit; якщо зв'язок не читається, зміна скасовується.
- У таблиці відомості показується ПІБ фактично закріпленого водія / працівника на дату відомості.
- PDF/XLSX беруть того самого persisted працівника і ту саму дату.
- Для ТЗ «Власний / балансовий парк» без persisted ТЦК-водія/працівника експорт блокується й пропонується перейти до закріплення; порожня графа більше не є звичайним шляхом.

## Перевірка і випуск

- Final product PR #714 merged; exact product source: `9bc49065483b26a58064ce6f632bc82751018504`.
- Exact-source main: START #46313632300 — **1790/1790 PASS**; Windows #46313632171, Win7 #46313632186, macOS #46313632195 — SUCCESS; Defender/integrity PASS.
- Старий release-trigger #715 для неповного source `1590082...` закрито як superseded і не використано.
- Final release-trigger PR #716 merged as `507dafe6749f3667dbcc008ee32449c17c024f66`.
- Publisher #46314751795 — SUCCESS.
- `v10.26-r3` — 8 canonical assets, prerelease=true, exact target `9bc49065483b26a58064ce6f632bc82751018504`.
- Stable/Latest лишається `v10.26-r2`.
- Issue #710 — **OPEN**, до ручного приймання власником.

## Що далі

Наступна безпечна дія — **ручне приймання v10.26-r3 власником** саме по сценарію ТЦК: закріпити водія → закрити/відкрити → побачити ПІБ у відомості → сформувати PDF/XLSX і перевірити ПІБ. Stable не просувати без прямого рішення власника.

**Єдине сховище документів** лишається окремою наступною продуктною лінією; її preflight зафіксовано в Issue #289, але нову кодову ревізію до закриття цього checkpoint не починати.
