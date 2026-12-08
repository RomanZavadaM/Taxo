# Taxo 10.29-r2 — чисті календарні helper-и поза main.py

10.29-r2 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого Stable maintenance checkpoint 10.29-r1. Ревізія не додає нової бізнес-функції: спільні чисті helper-и форматування дати та календаря винесено з монолітного `main.py` у `src/taxo/calendar_values.py`.

## Що змінено

У pure module винесено:

- `MONTH_NAMES_UA`;
- `fmt_date`;
- `month_dates`;
- `month_name_ua`.

Історичний API збережено через import/re-export у `main.py`. Додатково зафіксована точна сумісність: `MONTH_NAMES_UA` лишається `list`, а `fmt_date(s=...)` зберігає стару keyword-сигнатуру.

`main.py` зменшено з **15 141** до **15 120** рядків. `START.bat` package preflight вимагає `src\taxo\calendar_values.py`.

Новий модуль не імпортує Tk, `main`, SQL, workspace paths або mutable application state.

Не змінюються UI/навігація, DB/schema, plan/fact, розрахунки чи вміст звітів, імена вихідних файлів, storage/backup, офіційні форми, локалізації або користувацькі дані. Issues #164 і #556 цим slice не закриваються; Issue #290 лишається OPEN.

## Pre-version gate

PR #893, exact head `7b4fb17699dd9e5942116b3853762d94cba47459`, пройшов повний pre-version gate і merged у `main` як `6a36bb2abf962e9f880e9f319d8ae53055c124c0`.

Evidence:

- START #48022058981 / run #5627 — **1961/1961 PASS**;
- Windows #48022059150 / run #3393 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #48022059063 / run #2180 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #48022059200 / run #3105 — **ARM64 + x86_64 SUCCESS**.

## Candidate / release boundary

На candidate-етапі machine identity піднята до **10.29-r2**. Stable/Latest лишається **v10.29-r1**, а `.release/full-current` навмисно лишається **10.29-r1** до окремого release-finalization checkpoint.

Після повного candidate gate окремий release-finalization PR синхронізує `.release/full-current = 10.29-r2` і лише залежні release guards. Його merge commit має стати immutable exact product source і пройти fresh exact-source START/Windows/Windows 7/macOS Intel+ARM + Defender/integrity перед guarded publisher.


## Candidate gate

Candidate PR #894 exact head `e9c8ad3f66a326260c5348f569a1461fd8e4a54d` пройшов повний gate і merged у `main` як `045123524999c612235657cce2e83a9463a74e93`.

- START #48024999220 / run #5640 — **1961/1961 PASS**;
- Windows #48024999318 / run #3406 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #48024999263 / run #2193 — **SUCCESS**, Python 3.8 regression + Defender + post-scan integrity PASS;
- macOS #48024999206 / run #3118 — **x86_64 + ARM64 SUCCESS**.

## Release finalization

Цей окремий checkpoint переводить `.release/full-current` з **10.29-r1** на **10.29-r2** і синхронізує лише залежні release-boundary guards. `.release/stable-current` навмисно лишається **10.29-r1**. Merge commit finalization PR має стати immutable exact product source; після merge він повинен пройти fresh exact-source gate перед publisher.


## Publication result

- release: **v10.29-r2 / Taxo 10.29-r2**;
- exact immutable tag target: `a91e96f5ebac7c792f7358156914079babd7a669`;
- prerelease=true, draft=false;
- exactly **8** release assets;
- exact-source START #48034146528 / run #5647 — **1961/1961 PASS**;
- exact-source Windows #48034146444 / run #3413 — **SUCCESS**, Defender + post-scan integrity PASS;
- exact-source Windows 7 #48034146505 / run #2200 — **SUCCESS**, Defender + post-scan integrity PASS;
- exact-source macOS #48034146660 / run #3125 — **Intel x86_64 + ARM64 SUCCESS**;
- publisher-trigger PR #896 merged as `303053e893bb823274761d8a22238d3e996d37ad`;
- publisher #48036247867 / run #152 — **SUCCESS**;
- `.release/full-current = 10.29-r2`;
- `.release/stable-current = 10.29-r1`;
- **Stable/Latest remains v10.29-r1**; r2 is not promoted automatically.
