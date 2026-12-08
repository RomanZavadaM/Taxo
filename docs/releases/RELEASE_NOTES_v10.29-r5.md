# Taxo 10.29-r5 — clock-duration helper-и поза main.py

10.29-r5 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого Current Test 10.29-r4.

## Що змінено

З `main.py` у pure module `src/taxo/clock_durations.py` винесено:

- `parse_hours`;
- `duration_minutes`;
- `segment_duration`;
- `_interval_overlap_minutes`.

Історичний доступ `main.<name>` збережено через import/re-export.

`main.py` зменшено з **15 041** до **15 018** рядків.

Новий модуль залежить лише від Python datetime та вже чистого `route_schedule.time_to_minutes`; він не імпортує Tk, базу, workspace або `main`.

## Межа поведінки

Не змінюються UI/навігація, DB/schema, plan/fact, вміст або розрахунки звітів, storage/backup, офіційні форми, локалізації чи користувацькі дані.

Контракти зафіксовані regression-тестами:
- звичайна та нічна тривалість;
- історична семантика однакового часу = 24 години;
- тривалість сегмента;
- перетин datetime-інтервалу з календарним днем.

## Pre-version gate

PR #912 exact head `b949867235587fe7d596d0d9434a68dc7cbfc1b2` пройшов повний gate і merged у `main` як `4927510e1c81b2eec09f98e7df7b7b9ba8bc4db3`.

- START #48140873586 / run #5706 — **1983/1983 PASS**;
- Windows #48140873927 / #3479 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #48140874043 / #2259 — **SUCCESS**, Python 3.8 + Defender + post-scan integrity PASS;
- macOS #48140874865 / #3184 — **Intel + ARM SUCCESS**.

Перший START upload завис після успішних тестів; same-tree retry завершився успішно без зміни вихідного коду.

## Candidate boundary

Machine identity піднята до **10.29-r5**. До окремого finalization:
- `.release/full-current = 10.29-r4`;
- `.release/stable-current = 10.29-r1`;
- Stable/Latest = **v10.29-r1**;
- Current Test = **v10.29-r4**.

Issue #290 лишається OPEN.


## Candidate gate

Кандидат із новою технічною версією пройшов повний повторний цикл після виправлення 37 застарілих перевірок версії:

- 1983/1983 автоматичних тестів — PASS;
- Windows — SUCCESS, Defender + перевірка цілісності PASS;
- Windows 7 — SUCCESS, Defender + перевірка цілісності PASS;
- macOS Intel + ARM — SUCCESS.

Після цього кандидат merged у main як `ae590328325d0c9f37bf9cb6f94bdec5ad20077d`.

## Release finalization

На цьому кроці `.release/full-current` переводиться з **10.29-r4** на **10.29-r5**. `.release/stable-current` навмисно лишається **10.29-r1**.

Після merge цього фіналізаційного кроку його точний commit проходить ще один повний цикл перевірок перед публікацією тестового релізу.


## Опублікований Current Test

- exact immutable source/tag target: `f56c4dce5976874676e739f78ab06ea792509819`;
- START #48148907593 / run #5731 — **1983/1983 PASS**;
- Windows #48148907747 / run #3504 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #48148907497 / run #2284 — **SUCCESS**, Python 3.8 + Defender + integrity PASS;
- macOS #48148907534 / run #3209 — **Intel + ARM SUCCESS**;
- publisher #48155254833 / run #155 — **SUCCESS**;
- release read-back: prerelease=true, exactly 8 assets, tag target exactly the source above;
- Stable/Latest remains **v10.29-r1**.

Один macOS Intel runner у publisher-preflight завис під час повторного regression. Код не змінювався: comment-only retrigger скасував завислий запуск, fresh preflight пройшов повністю.
