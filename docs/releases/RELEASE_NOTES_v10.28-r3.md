# Taxo v10.28-r3 — route schedule parser винесено з main.py

> Candidate / Current Test line. Stable/Latest залишається **v10.27-r4** до окремого прямого рішення власника.

## Що змінюється

Без нової бізнес-функції. Чистий блок розбору та зворотного формування точок
маршруту винесено з `main.py` у `src/taxo/route_schedule.py` разом зі спільним
перетворенням часу, щоб не дублювати `time_to_minutes`.

Винесено:
- `time_to_minutes`;
- `parse_hhmm`;
- `ROUTE_POINT_TYPES`;
- `parse_route_schedule_text`;
- `route_schedule_to_text`.

Старі імена лишаються доступні як `main.<name>` через import/re-export, тому
зовнішня поведінка не змінюється.

## Архітектурний результат

- `main.py`: **15 580 → 15 473** рядки;
- новий модуль не імпортує Tk або `main`;
- прибрано 107 рядків із монолітного `main.py`;
- START preflight тепер окремо перевіряє наявність `route_schedule.py`;
- regression фіксує ownership/re-export, перехід через північ, round-trip,
  валідацію часу і no-growth budget.

## Межі

- без змін БД/schema, plan/fact, storage/backup або файлів користувача;
- без змін офіційних українських форм;
- без нових залежностей;
- без зміни UI/business behavior;
- Stable/Latest `v10.27-r4` не рухається.

## Pre-version gate

Exact head `310b4320113a30d4c4e19b38adda027ae2f3eee6`:
- START **1909/1909 PASS**;
- Windows — SUCCESS;
- Windows 7 — SUCCESS;
- macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + integrity — PASS.
