# Taxo 10.29-r1 — відновлення основної навігації

10.29-r1 виправляє owner-reported UI regression, що з'явився у 10.28-r6/r7: з основного меню були навмисно приховані прямі входи **«Табель обліку»**, **«Графіки»** та **«Звіти»**, а regression-тести помилково закріпили саме їх відсутність як PASS.

## Що виправлено
- повернуто прямі верхньорівневі **«Табель обліку»**, **«Графіки»**, **«Звіти»**;
- у меню **«Розділи»** збережено прямі **«Табель»** і **«Графік водіїв»**;
- **«Працівники»** як і раніше відкриває новий реєстр;
- внутрішні **Реєстр / Планування / Табель / Звіти** збережені як додатковий шлях;
- Function Registry знову захищає прямі маршрути;
- старі r6/r7 guards розвернуто: приховування основних входів тепер FAIL;
- додано окремий 10.29-r1 regression guard.

## Перевірка втрати інтерфейсу
Набір критичних пунктів порівняно зі Stable 10.28-r3. У 10.29-r1 присутні: **Працівники, Табель обліку, Графіки, Транспорт, Експлуатація, СТОІР, Кореспонденція, Маршрути, Документи, Тахограф, Звіти, Налаштування**. Втрачених основних розділів не знайдено.

## Gate / provenance
- exact immutable product source: `f91b204013de3eed8ce475dd88cfb422e39dffdf`;
- exact-source START #47821912050 — **1949/1949 PASS**;
- Windows #47821911996 — SUCCESS, Defender + post-scan integrity PASS;
- Windows 7 #47821912169 — SUCCESS, Defender + post-scan integrity PASS;
- macOS #47821911955 — Intel x86_64 + ARM64 SUCCESS;
- publisher #47823128673 — SUCCESS;
- release: `v10.29-r1`, 8 canonical assets, prerelease=true, draft=false.

## Не змінено
DB/schema, plan/fact, розрахунки табеля, дані графіків, storage/backup та офіційні форми.

## Stable promotion
Після повного Test gate, перевірки втрат інтерфейсу та синхронізації документації власник прямо схвалив promotion цієї ж ревізії у Stable/Latest.

Promotion використовує **той самий immutable release `v10.29-r1`**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` і ті самі 8 перевірених assets. Нової компіляції та переміщення tag немає. Попередній Stable / rollback після promotion — **v10.28-r3**.


## Stable promotion result
- Stable PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`.
- Stable promotion publisher #47826029577 — **SUCCESS**.
- Existing release `v10.29-r1` changed to `prerelease=false`, `draft=false`, GitHub Latest.
- Exact tag target remains `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exactly 8 existing assets were reused; asset IDs and SHA-256 digests are unchanged from the Test release.
- No rebuild and no tag move.
- Previous Stable / rollback: `v10.28-r3`.


## Stable asset naming maintenance

Після promotion назви опублікованих Stable assets очищено від службового маркера `candidate` без зміни версії, tag або product source. Windows/macOS/START assets зберігають ті самі байти та SHA-256; оновлюється лише checksum-маніфест, щоб він посилався на нові імена файлів.
