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

## Exact-source proof
- Product source: `2e08336a507d2599d666b3354870964e8a7f40df`.
- START #47423273125 — **1918/1918 PASS**.
- Windows #47423273917 — SUCCESS; Defender + post-scan integrity PASS.
- Win7 #47423272451 — SUCCESS; Defender + post-scan integrity PASS.
- macOS #47423272629 — arm64 + x86_64 SUCCESS.
- Test publisher #47425411982 — SUCCESS; release has exactly 8 assets and tag target `2e08336a507d2599d666b3354870964e8a7f40df`.
