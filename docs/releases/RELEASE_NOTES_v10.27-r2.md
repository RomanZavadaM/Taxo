# Taxo v10.27-r2 — Current Test

> Published Current Test / prerelease. Exact source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`; 8 canonical assets; START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS. Stable/Latest remains **v10.27-r1**.

## Що змінюється

Без нової бізнес-функції. Дві чисті функції розбору та форматування періоду
Бланка підтвердження діяльності винесено з `main.py` у
`src/taxo/attestation_period.py`.

Старі імена лишаються доступні як `main.parse_attestation_period` та
`main.format_attestation_period`, тому зовнішня поведінка не змінюється.

## Архітектурний результат

- `main.py`: 15 597 → 15 579 рядків;
- новий модуль не імпортує Tk або `main`;
- маршрутний parser не чіпався і `time_to_minutes` не дублювався;
- regression перевіряє ownership/re-export, підтримувані формати і no-growth budget.

## Межі

- без змін БД, plan/fact, файлів користувача та UI-поведінки;
- без нових залежностей;
- без змін release/build/security механізмів;
- Stable/Latest `v10.27-r1` не рухається.
