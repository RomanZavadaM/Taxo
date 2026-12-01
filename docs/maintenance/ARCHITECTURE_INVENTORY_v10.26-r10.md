# Архітектурний inventory перед Taxo 10.26-r10

**Дата:** 01.12.2026  
**Base:** public `main 2e707641908d6638d2c2400b1255a35c891212ca`  
**Stable/Latest:** `v10.26-r4`  
**Current Test до slice:** `v10.26-r9`

## Фактичний розмір ключових runtime-файлів до r10

| Файл | Рядки | Функції |
|---|---:|---:|
| `main.py` | 15 738 | 493 |
| `src/taxo/personnel_v91.py` | 3 817 | 92 |
| `src/taxo/tachograph.py` | 1 581 | 69 |
| `src/taxo/operations_orders.py` | 1 269 | 55 |
| `src/taxo/operations_orders_ui.py` | 144 | 4 |

Issue #290 вимагає малих behavior-preserving extraction, а не big-bang rewrite.

## Обраний r10 slice

З `main.py` виноситься один зв'язний блок **одометра / пробігу шляхівки**:
парсинг, плановий пробіг, прогноз/відображення, consistency warnings,
збереження та читання `vehicle_odometer_readings`.

Новий owner: `src/taxo/waybill_odometer.py`.

## Межі

- зовнішня поведінка і схема БД не змінюються;
- plan/fact semantics не змінюються;
- `main.<function>` лишаються доступні через import/re-export;
- новий модуль не імпортує Tk і не залежить від `main`;
- Stable/Latest r4 не рухається;
- regression фіксує post-extraction line budget `15617` для `main.py`.
