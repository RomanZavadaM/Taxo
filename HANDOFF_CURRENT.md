# HANDOFF_CURRENT — Taxo

**28.11.2026 — Stable/Latest = 10.24-r9; Current Test = 10.25-r10.**

- **Stable/Latest:** [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), exact source `e3770aa72b0744eee192979a2e569651bac4f257`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), exact issued source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 canonical assets, prerelease=true.
- **Previous Test:** [v10.25-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r9), exact source `dee3deded61026ad5e40a91f3406b6f012665e61`, 8 canonical assets, prerelease=true.
- Release-trigger main before this recovery checkpoint: `35f9734fbc0ead92fb14960e864c74ec3ac29756`.

## 10.25-r9 — окремий працівник для відомості ТЦК

- Для відомості ТЦК працівник біля ТЗ ведеться окремим явним закріпленням і може відрізнятися від робочого водія.
- У вікні відомості є «Працівники для ТЦК…»: вибір працівника, строки дії, ПІБ, рік народження, ВОС, військове звання та місце проживання.
- «Взяти робоче закріплення» — лише явна копія за рішенням користувача; автоматичної підміни робочого водія немає.
- Видалення ТЦК-закріплення не змінює експлуатаційний наказ/робочу пару водій↔ТЗ.
- Попередження прямо вказує відсутність працівника саме для відомості ТЦК.
- r9 опублікований окремим Test і не є «пропущеною» ревізією.

## 10.25-r10 — державні XLSX / Дія, атомарне застосування

1. Поточний центр «Дані / Дія / документи…» веде в актуальний preview/import шлях, а не в окремий старий apply.
2. Режими:
   - «Зберегти знімок без змін» — лише фіксація витягу;
   - «Доповнити порожні» — заповнює тільки порожні поля;
   - «Оновити всі з реєстру…» — замінює робочі поля непорожніми значеннями витягу.
3. Порожні значення державного XLSX не очищають наявні дані Taxo.
4. Робочі поля `employees`, `employee_military_profile`, підказки документів, history, lossless raw XLSX і покомпонентна reconciliation записуються одним transaction/rollback-контуром.
5. Для відсутньої людини створення самої картки і військового профілю теж входить у цю саму транзакцію.
6. Перед commit Taxo перечитує кожне застосоване поле з БД. Якщо значення не підтвердилось — весь імпорт скасовується.
7. Якщо падає raw-знімок, reconciliation або read-back — не лишається частково змінених полів чи нової порожньої картки.
8. Після rollback відновлюється і in-memory preview: повторна спроба не посилається на скасований employee_id.
9. Старі робочі бази без `employees.created_at` підтримуються при створенні нової картки.
10. Реальна робоча база власника автоматичними тестами не відкривалась.

## Перевірка і публікація r10

- Candidate exact head `1d2b1ec7f439fc8bb85383304f2d30980db90569`: START #46189166208 — **1771 tests PASS**; Windows #46189166294; Win7 #46189166202; macOS #46189166417 — SUCCESS; Defender/integrity PASS.
- Exact issued source `020d507ba40f565eb2e225d8dcb538188a3909a0`: START #46189742934 — **1771 tests PASS**; Windows #46189742883; Win7 #46189742879; macOS #46189742953 — SUCCESS; Defender/integrity PASS.
- Product PR #691 merged as `020d507ba40f565eb2e225d8dcb538188a3909a0`.
- Release trigger #692 merged as `35f9734fbc0ead92fb14960e864c74ec3ac29756`.
- Publisher #46190311313 — SUCCESS.
- Release `v10.25-r10`: 8 canonical assets, prerelease=true, draft=false, exact target `020d507ba40f565eb2e225d8dcb538188a3909a0`.
- Stable/Latest лишається `v10.24-r9`.

## Що далі

**Issue #237 НЕ закривати до ручного owner acceptance.**

Ручна перевірка тепер має два обов’язкові доповнення:
- **Відомість ТЦК:** «Працівники для ТЦК…» → окремий працівник, ВОС, звання, адреса; перевірити, що робочий водій автоматично не підставляється.
- **Дані / Дія / документи…:** завантажити державний XLSX → звірити → «Доповнити порожні» та/або «Оновити всі з реєстру…» → перевірити фактичні поля картки працівника, військового профілю й «Оригінал держреєстру».

Також повторити ключовий acceptance Інструктажів r8: existing-copy, fill/review/save/DOCX, A4, затверджувач, людська редакція, посада замість внутрішнього номера.

**Єдине сховище документів поки НЕ починати.**

За правилом версій після `10.25-r10` наступна завершена продуктова ревізія — **10.26-r1**.

Recovery: `START_HERE.md → HANDOFF_CURRENT.md → PROJECT_STATE.md → private profile/taxo → live GitHub`.
