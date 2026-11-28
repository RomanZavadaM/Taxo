# HANDOFF_CURRENT — Taxo

**28.11.2026 — Stable/Latest = 10.24-r9; Current Test = 10.25-r8.**

- **Stable/Latest:** [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), exact source `e3770aa72b0744eee192979a2e569651bac4f257`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.25-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r8), exact issued source `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`, 8 canonical assets, prerelease=true.
- Release-trigger main before this recovery checkpoint: `dbf2f556296b2c2bd80d73127eae73efae55638f`.

## 10.25-r8 — завершено

r8 доводить той самий блок Бібліотеки шаблонів / Інструктажів після додаткового віртуального проходу r7:

1. Робочий шлях у формі читається людською мовою: **«Заповніть дані для документа» → «Перевірити документ»**.
2. У вікні підготовленого документа далі видно **«Зберегти підготовлений документ» → «Зберегти DOCX у Taxo» / «Зберегти копію DOCX…»**.
3. Користувацькі повідомлення більше не показують `in-memory`, `preview`, `snapshot`, `immutable` та інший внутрішній жаргон.
4. Вкладка «Поля для заповнення» більше не показує внутрішні ID та технічні типи змінних — лише назву поля та його обов'язковість.
5. Підказка пар водій–ТЗ також переведена на звичайну мову.
6. Внутрішня безпечна механіка PreparedDocuments snapshot, SHA-256, immutable source і exact provenance **не послаблена**.
7. UI surface gate не вимкнений: чотири перейменування кнопок записані як явні дозволені заміни, а будь-яке інше зникнення видимої дії й далі валить regression.
8. r7 функціонал лишається: existing-copy open path, прямий fill/prepare, людські типи шаблонів, signer suggestion, A4 DOCX, посада замість внутрішнього номера.
9. Реальна робоча база власника автоматичними тестами не відкривалась.

## Перевірка і публікація r8

- Candidate exact head `76518b0ddfcdef4c44bfb7986492e9cc0ce4fb10`: START #46170060819 — **1754 tests PASS**; Windows #46170060824; Win7 #46170060813; macOS #46170060829 — SUCCESS; Defender/integrity PASS.
- Exact issued source `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`: START #46170541611 — **1754 tests PASS**; Windows #46170541555; Win7 #46170541606; macOS #46170541577 — SUCCESS; Defender/integrity PASS.
- Product PR #686 merged as `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`.
- Release trigger #687 merged as `dbf2f556296b2c2bd80d73127eae73efae55638f`.
- Publisher #46171346030 — SUCCESS.
- Release `v10.25-r8`: 8 canonical assets, prerelease=true, draft=false, exact target `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`.
- Stable/Latest лишається `v10.24-r9`.

## Що далі

**Issue #237 НЕ закривати до ручного owner UI acceptance r8.**

Під час приймання насамперед перевірити:
- Бібліотека → існуюча власна копія відкривається без червоної помилки;
- «Заповнити поля / підготувати» → форма зрозуміла без технічних термінів;
- «Поля для заповнення» → немає внутрішніх ID/типів;
- шлях «Перевірити документ» → «Зберегти підготовлений документ» → DOCX зрозумілий;
- prepared DOCX: A4, «ЗАТВЕРДЖЕНО», людська редакція `rN`, ПІБ + посада, без внутрішнього номера;
- попередні r7/r6/r5 сценарії: програми, квартали БДР/ОП, люди, event addendum, prepared/conducted, history, reopen, X/Закрити/Скасувати, мале вікно.

**Єдине сховище документів поки НЕ починати.** Лише після owner acceptance вирішувати, чи закривати #237 і переходити до наступного великого блоку.

Recovery: `START_HERE.md → HANDOFF_CURRENT.md → PROJECT_STATE.md → private profile/taxo → live GitHub`.
