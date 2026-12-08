# Taxo 10.29-r3 — monthly-shift helper-и поза main.py

10.29-r3 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого Current Test 10.29-r2.

## Що змінено

З `main.py` у pure module `src/taxo/monthly_shift_values.py` винесено:

- `monthly_shift_report_filename`;
- `_monthly_shift_print_cell`;
- `_split_month_days_a4`.

Історичний доступ `main.<name>` збережено через import/re-export.

`main.py` зменшено з **15 120** до **15 057** рядків.

`START.bat` package preflight тепер обов'язково перевіряє наявність `src\taxo\monthly_shift_values.py`.

## Межа поведінки

Не змінюються:

- UI / навігація;
- DB/schema;
- plan/fact;
- логіка розрахунку графіка;
- вміст PDF/XLSX звітів;
- storage/backup;
- офіційні форми;
- локалізації;
- користувацькі дані.

Контракти назв файлів, друку клітинок і поділу місяця на A4 зафіксовані regression-тестами.

## Pre-version gate

PR #899 exact head `65d13dbda152a5dbf786199ae4cb3e86b28df38e` пройшов повний gate і merged у `main` як `7a7fb7b6af09924d68270f09c07c972918b9388d`.

- START #48040866100 / run #5651 — **1968/1968 PASS**;
- Windows #48040866054 / #3419 — **SUCCESS**, Defender + integrity PASS;
- Windows 7 #48040866089 / #2204 — **SUCCESS**, Python 3.8 + Defender + integrity PASS;
- macOS #48040866108 / #3129 — **Intel + ARM SUCCESS**.

## Candidate boundary

Machine identity піднята до **10.29-r3**. До окремого release-finalization checkpoint:

- `.release/full-current = 10.29-r2`;
- `.release/stable-current = 10.29-r1`;
- Stable/Latest = **v10.29-r1**;
- Current Test = **v10.29-r2**.

Issue #290 лишається OPEN.


## Candidate gate

Candidate PR #900 exact head `cb6b694d63dd556f7b37d5c33d4308b71db14fba` пройшов повний protected gate і merged у `main` як `b63c7726c4564068bb27adc60058cb033d13424a`.

- START #48068572656 / run #5668 — **1968/1968 PASS**;
- Windows #48068572721 / #3436 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #48068572675 / #2221 — **SUCCESS**, Python 3.8 regression + Defender + post-scan integrity PASS;
- macOS #48068572652 / #3146 — **Intel + ARM SUCCESS**.

## Release finalization

Цей окремий checkpoint переводить `.release/full-current` з **10.29-r2** на **10.29-r3** і синхронізує лише залежні release-boundary guards. `.release/stable-current` навмисно лишається **10.29-r1**.

Merge commit finalization PR має стати immutable exact product source і пройти fresh exact-source gate перед publisher.


## Publication result

- release: **v10.29-r3 / Taxo 10.29-r3**;
- exact immutable tag target: `8aaf225787548759f9e2c31416a16d9e1c809159`;
- prerelease=true, draft=false;
- exactly **8** release assets;
- exact-source START #48072174298 — **1968/1968 PASS**;
- exact-source Windows #48072174429 — **SUCCESS**, Defender + post-scan integrity PASS;
- exact-source Windows 7 #48072174299 — **SUCCESS**, Defender + post-scan integrity PASS;
- exact-source macOS #48072174334 — **Intel x86_64 + ARM64 SUCCESS**;
- publisher #48076529394 / run #153 — **SUCCESS**;
- `.release/full-current = 10.29-r3`;
- `.release/stable-current = 10.29-r1`;
- **Stable/Latest remains v10.29-r1**; r3 is not promoted automatically.
