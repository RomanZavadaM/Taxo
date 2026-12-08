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
