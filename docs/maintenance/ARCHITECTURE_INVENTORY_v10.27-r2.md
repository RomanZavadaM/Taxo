# Архітектурний inventory перед Taxo 10.27-r2

**Дата:** 01.12.2026  
**Base:** public `main 46c7e0c51a4fd5186c88ef14fcb6acb032b0f65c`  
**Stable/Latest:** `v10.27-r1`  
**Окремого новішого Current Test до slice:** немає.

## Fresh runtime inventory

| Файл | Рядки |
|---|---:|
| `main.py` | 15 597 |
| `src/taxo/personnel_v91.py` | 3 817 |
| `src/taxo/correspondence_ui.py` | 2 415 |
| `src/taxo/document_catalog_ui.py` | 2 026 |
| `src/taxo/tachograph.py` | 1 581 |
| `src/taxo/operations_orders.py` | 1 269 |
| `src/taxo/personnel_month_schedule_r8.py` | 1 026 |
| `src/taxo/workspace.py` | 999 |
| `src/taxo/military_transport_statement_ui.py` | 899 |
| `src/taxo/safety_templates.py` | 562 |

Issue #290 лишається лінією поступового розділення без big-bang rewrite.

## Перевірені кандидати

Маршрутний блок `parse_route_schedule_text` + `route_schedule_to_text` повторно перевірено, але parser і далі залежить від спільного `time_to_minutes`. У r2 його не переносимо і не дублюємо цю логіку.

Обраний менший чистий блок Бланка підтвердження діяльності:

- `parse_attestation_period`;
- `format_attestation_period`.

Новий owner: `src/taxo/attestation_period.py`.

Причини:
- обидві функції не мають Tk, SQL, файлового I/O або залежності від `main`;
- єдина зовнішня залежність — стандартний `datetime`;
- старі `main.<function>` зберігаються через import/re-export;
- `activity_register_60.py` і старі виклики через `core.parse_attestation_period` лишаються сумісними;
- новий regression закриває всі підтримувані формати дат/часу та ownership.

## Результат slice

Після перенесення `main.py` має **15 579 рядків** проти 15 597 до r2.

## Межі

- нової бізнес-логіки немає;
- схема БД, plan/fact, user data і document storage не змінюються;
- Stable/Latest `v10.27-r1` не рухається;
- release/build/security/dependency механізми не змінюються;
- no-growth budget для `main.py` затягується до `15579`.
