# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r4; новішого Current Test немає.**

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Previous Stable / rollback:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), exact source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets.
- **Previous Test / rollback:** [v10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3), exact source `9bc49065483b26a58064ce6f632bc82751018504`, 8 assets.

## Що завершено у 10.26-r4

- Правильна ТЦК-модель many-to-many: один водій/працівник може бути закріплений за кількома ТЗ; одне ТЗ може мати 0, 1 або кілька ТЦК-працівників.
- Власний/балансовий автобус без ТЦК-водія є допустимим станом, зокрема для несправного, резервного або фактично неукомплектованого ТЗ.
- ТЗ без працівника лишається у відомості та PDF/XLSX; порожнє поле працівника не блокує експорт.
- Для ТЗ із працівником використовується тільки явне збережене ТЦК-закріплення на дату відомості; робоча пара водій↔ТЗ не підставляється мовчки.
- Перекриття строків блокується тільки для дубля тієї самої пари працівник + ТЗ.

## Stable promotion

- Product PR #719 → exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Exact-source CI: START #46379830771 — **1795/1795 PASS**; Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS; Defender/integrity PASS.
- Stable promotion PR #722 final head `9e0523fcaea85bbc2adf389f72f158db7d00c534`: START #46391783235 — **1795/1795 PASS**; Windows #46391783290 — SUCCESS; macOS #46391783287 — SUCCESS; Win7 #46391783220 attempt 1 failed only on Defender signature-update timeout `0x80072ee2`, attempt 2 — SUCCESS with Defender/integrity PASS.
- PR #722 merged as `0ac91fac569faafa41528295ac37495d5074ce8c`.
- Publisher #46393378846 — SUCCESS in stable mode: existing 8 assets reused; tag/target not moved; `v10.26-r4` became prerelease=false and GitHub Latest.

## Аудит втрат і локалізацій

- r2→r4 не видалив жодного product module у `src/taxo`; feature-layer registry зберіг усі попередні шари й додав лише ТЦК-шар r3/r4.
- Повний regression виріс до 1795 тестів і пройшов на Windows, Win7 та macOS Intel/ARM.
- Інтерфейс застосунку Taxo наразі **український**; механізму перемикання мови UI немає.
- Windows installer має українську й англійську мови.
- README/публічний опис підтримується UA/EN/DE/ES/FR/KO/JA. Це локалізація документації, а не інтерфейсу застосунку.

## Що далі

Лінія ТЦК 10.26-r1…r4 закрита. Issue #710 закривається як прийнята власником.

Наступна продуктова лінія — **єдине сховище документів** за preflight Issue #289. Нову кодову ревізію починати тільки після повного stable closeout: public docs → private profile/log → незалежний Google Drive docs backup → фінальна live GitHub звірка.
