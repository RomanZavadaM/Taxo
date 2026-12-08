# Taxo 10.29-r4 — кадрові helper-и поза main.py

10.29-r4 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого Current Test 10.29-r3.

## Що змінено

З `main.py` у pure module `src/taxo/personnel_values.py` винесено:

- `employee_employed_on` — перевірка належності працівника до табеля на конкретну дату з урахуванням дати прийняття/звільнення;
- `employee_name` — формування повного ПІБ з наявних частин.

Історичний доступ `main.<name>` збережено через import/re-export.

`main.py` зменшено з **15 057** до **15 041** рядка.

`START.bat` package preflight тепер обов'язково перевіряє наявність `src\taxo\personnel_values.py`.

## Межа поведінки

Не змінюються:

- UI / навігація;
- DB/schema;
- plan/fact;
- правила включення працівника в історичний табель;
- розрахунки та вміст звітів;
- storage/backup;
- офіційні форми;
- локалізації;
- користувацькі дані.

Regression фіксує inclusive дати прийняття/звільнення, legacy-поведінку для порожніх/некоректних дат та формат ПІБ.

## Pre-version gate

PR #905 exact head `7c77701cc60cba9f80527d374c371584a39151bc` пройшов повний gate і merged у `main` як `9fcfc2c0110d6557c439146f12bc39913cf7537a`.

- START #48081947743 / run #5679 — **1975/1975 PASS**;
- Windows #48081947941 / #3449 — **SUCCESS**, Defender + integrity PASS;
- Windows 7 #48081947795 / #2232 — **SUCCESS**, Python 3.8 + Defender + integrity PASS;
- macOS #48081947785 / #3157 — **Intel + ARM SUCCESS**.

## Candidate boundary

Machine identity піднята до **10.29-r4**. До окремого release-finalization checkpoint:

- `.release/full-current = 10.29-r3`;
- `.release/stable-current = 10.29-r1`;
- Stable/Latest = **v10.29-r1**;
- Current Test = **v10.29-r3**.

Issue #290 лишається OPEN.


## Candidate gate

Candidate PR #906 exact head `232f0d1292a6c3f22a846bff87a52d3a39b1d8c6` пройшов повний protected gate і merged у `main` як `2a8d5d3e517a54c0d03875b07ca8a271db5ca023`.

- START #48085348925 / run #5693 — **1975/1975 PASS**;
- Windows #48085348569 / #3463 — **SUCCESS**, Defender + integrity PASS;
- Windows 7 #48085348973 / #2246 — **SUCCESS**, Python 3.8 + Defender + integrity PASS;
- macOS #48085348844 / #3171 — **Intel + ARM SUCCESS**.

## Release finalization

Цей окремий checkpoint переводить `.release/full-current` з **10.29-r3** на **10.29-r4**. `.release/stable-current` навмисно лишається **10.29-r1**.

Merge commit finalization PR має стати immutable exact product source і пройти fresh exact-source gate перед publisher.


## Windows Defender release-gate reliability

Під час фінальної перевірки Windows 7 самі тести, portable та installer були успішні, але оновлення сигнатур Microsoft Defender кілька разів зупинялося на тимчасових помилках Windows Installer (`0x80070652`) та мережевому timeout Microsoft (`0x80072ee2`) до початку сканування пакетів.

Release-gate не послаблено: Defender як і раніше зобов'язаний оновити сигнатури та успішно просканувати всі пакети без remediation перед upload. Для відомих тимчасових помилок додано до 6 повторів із паузою; будь-яка невідома помилка, вичерпання повторів або ненульовий результат самого malware scan продовжує блокувати публікацію.


## Published Current Test

Після finalization виявлено лише тимчасовий збій оновлення сигнатур Defender на Windows 7. Код програми не змінювався. Release-gate отримав контрольовані повтори тільки для відомих тимчасових мережевих/installer-помилок; malware scan та post-scan integrity лишилися обов'язковими.

Повний повторний gate пройшов успішно.

- issued exact source: `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`;
- START #48099377307 / run #5702 — **1975/1975 PASS**;
- Windows #48099377321 / #3472 — **SUCCESS**, Defender + integrity PASS;
- Windows 7 #48099377308 / #2255 — **SUCCESS**, Python 3.8 + Defender + integrity PASS;
- macOS #48099377400 / #3180 — **Intel + ARM SUCCESS**;
- publisher #48102386525 / run #154 — **SUCCESS**;
- release `v10.29-r4`: exactly 8 assets, prerelease=true;
- Stable/Latest remains `v10.29-r1`.
