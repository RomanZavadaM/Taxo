# Taxo v10.27-r1 — candidate

> Architecture-only slice for Issue #290. Stable/Latest remains **v10.26-r4**.

## Що змінюється

Без нової бізнес-функції. Дві чисті функції форматування дати/часу шляхівки
винесено з `main.py` у `src/taxo/waybill_datetime.py`.

Старі імена лишаються доступні як `main.waybill_date_range_label` та
`main.waybill_time_label`, тому зовнішня поведінка не змінюється.

## Архітектурний результат

- `main.py`: 15 617 → 15 597 рядків;
- новий модуль не імпортує Tk або `main`;
- існуючий regression поведінки збережено;
- новий regression перевіряє ownership/re-export і no-growth budget.

## Межі

- без змін БД, plan/fact, файлів користувача та UI-поведінки;
- без нових залежностей;
- без змін release/build/security механізмів;
- Stable/Latest `v10.26-r4` не рухається.
