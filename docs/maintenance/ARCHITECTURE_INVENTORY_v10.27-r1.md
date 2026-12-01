# Архітектурний inventory перед Taxo 10.27-r1

**Дата:** 01.12.2026  
**Base:** public `main 1ebeac8472fb21fad6676a66a31f86ae1599f351`  
**Stable/Latest:** `v10.26-r4`  
**Published Current Test до slice:** `v10.26-r10`

## Fresh runtime inventory

| Файл | Рядки | Функції |
|---|---:|---:|
| `main.py` | 15 617 | 485 |
| `src/taxo/personnel_v91.py` | 3 817 | 92 |
| `src/taxo/correspondence_ui.py` | 2 415 | 67 |
| `src/taxo/document_catalog_ui.py` | 2 026 | 52 |
| `src/taxo/tachograph.py` | 1 581 | 69 |
| `src/taxo/operations_orders.py` | 1 269 | 55 |
| `src/taxo/personnel_month_schedule_r8.py` | 1 026 | 30 |
| `src/taxo/workspace.py` | 999 | 38 |
| `src/taxo/military_transport_statement_ui.py` | 899 | 29 |
| `src/taxo/safety_templates.py` | 562 | 4 |

Issue #290 лишається лінією поступового розділення без big-bang rewrite.

## Обраний slice 10.27-r1

З `main.py` виноситься один малий чистий блок форматування дати/часу шляхівки:

- `waybill_date_range_label`;
- `waybill_time_label`.

Новий owner: `src/taxo/waybill_datetime.py`.

Причини вибору:
- обидві функції вже покриті старим regression у `tests/test_v8_70_r5.py`;
- немає SQL, Tk, файлового I/O або залежності від `main`;
- зовнішні `main.<function>` лишаються через import/re-export;
- після extraction `main.py` має 15 597 рядків.

## Що свідомо не беремо в цей slice

Наступний близький кандидат — `parse_route_schedule_text` + `route_schedule_to_text`.
Його зараз не переносимо, бо parser використовує спільний `time_to_minutes`; залежність треба розв'язати окремо без дублювання загальної логіки часу.

## Межі

- нової бізнес-логіки немає;
- схема БД, plan/fact, user data і document storage не змінюються;
- Stable/Latest `v10.26-r4` не рухається;
- release/build/security/dependency механізми не змінюються;
- regression фіксує новий no-growth budget `15597` для `main.py`.
