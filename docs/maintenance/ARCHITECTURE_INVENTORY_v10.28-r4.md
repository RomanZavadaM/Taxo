# Architecture inventory — Taxo v10.28-r4

## Межа кроку
Behavior-preserving Issue #290 extraction. Нової бізнес-функції немає.

## Власник логіки
`src/taxo/duration_values.py`:
- `hours_value_to_minutes`
- `minutes_to_db_hours`
- `minutes_hhmm`
- `minutes_decimal`
- `minutes_dual`
- `hours_value_hhmm`
- `signed_hours_hhmm`

`main.py` лише імпортує/re-export старих імен для сумісності.

## Результат
- `main.py`: 15 473 → **15 414** рядків.
- модуль без Tk, SQL, файлового I/O та без import `main`.
- `START.bat` preflight перевіряє наявність нового модуля.
- no-growth budget: 15 414.

## Незмінні контракти
- UI та бізнес-поведінка;
- DB/schema;
- plan/fact;
- workspace/storage/backup;
- user-data;
- офіційні українські вихідні форми;
- старі формати тривалості: десяткові години, кома/крапка, HH:MM, signed balance.

## Pre-version proof
PR #833 exact head `27035616a618144f221750f7bae6c39b6355486b`:
START 1918/1918 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Windows/Win7 Defender + integrity PASS.

## Candidate proof
Заповнюється після exact-head CI кандидата 10.28-r4.
