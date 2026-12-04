# Architecture inventory — Taxo v10.28-r3

## Межа кроку
Behavior-preserving Issue #290 extraction. Нової бізнес-функції немає.

## Власник логіки
`src/taxo/route_schedule.py`:
- `time_to_minutes`
- `parse_hhmm`
- `ROUTE_POINT_TYPES`
- `parse_route_schedule_text`
- `route_schedule_to_text`

`main.py` лише імпортує/re-export старих імен для сумісності.

## Результат
- `main.py`: 15 580 → 15 473 рядки.
- module без Tk і без import `main`.
- `START.bat` preflight перевіряє наявність нового модуля.
- no-growth budget: 15 473.

## Незмінні контракти
- DB/schema;
- plan/fact;
- workspace/storage/backup;
- user-data;
- UI/business behavior;
- офіційні українські вихідні форми;
- midnight rollover/route schedule semantics.

## Proof
Exact product source: `18a3109524e5ca935d05e89f65baf6f9171d1747`.
START 1912/1912 PASS; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
Stable promotion publisher #47406626938 SUCCESS.
