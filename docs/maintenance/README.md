# Maintenance / контрольні матеріали Taxo

**16.12.2026 · [Стабільна 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9) · [Попередня 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)**

- **10.29-r8 Previous Stable / Issue #290:** `schedule_audit_day_status_text` → `src/taxo/schedule_audit_values.py`; `main.py` 14 968 → 14 957; Stable/Latest r8; 2007/2007 + full platform/security gate PASS; exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; Current Test publisher #48566023401; Stable publisher #48631111429; no rebuild/tag move; no UI/DB/storage/forms behavior change.

- **10.29-r7 architecture / Issue #290:** UI-input helpers → `src/taxo/ui_input_values.py`; `main.py` 15 004 → 14 968; Current Test r7; 1999/1999 + full platform/security gate PASS; exact source `37746c603665ba10be3bd238f595f7d832c35753`; publisher #48409222176 SUCCESS; no UI/DB/storage/forms behavior change.

- **10.29-r6 architecture / Issue #290:** report-export helpers → `src/taxo/report_export_values.py`; `main.py` 15 018 → 15 004; Current Test r6; 1990/1990 + full platform/security gate PASS; exact source `637356e7c5df694d68f4119e2231e696a8887308`; publisher #48389929945 SUCCESS; no UI/DB/storage/forms behavior change.
- **10.29-r5 architecture / Issue #290:** clock-duration helpers → `src/taxo/clock_durations.py`; `main.py` 15 041 → 15 018; historical Current Test r5; 1983/1983 + full platform/security gate PASS; exact source `f56c4dce5976874676e739f78ab06ea792509819`; publisher #48155254833 SUCCESS; no UI/DB/storage/forms behavior change.

- **10.29-r4 architecture / Issue #290:** personnel employment/name helpers → `src/taxo/personnel_values.py`; `main.py` 15 057 → 15 041; Current Test r4; 1975/1975 + full platform/security gate PASS; exact source `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`; publisher #48102386525 SUCCESS; no UI/DB/storage/forms behavior change.

- **10.29-r3 architecture / Issue #290:** monthly-shift helpers → `src/taxo/monthly_shift_values.py`; `main.py` 15 120 → 15 057; Current Test r3; 1968/1968 + full platform/security gate PASS; exact source `8aaf225787548759f9e2c31416a16d9e1c809159`; publisher #48076529394 SUCCESS; no UI/DB/storage/forms behavior change.

- **10.29-r2 architecture / Issue #290:** calendar/date helpers → `src/taxo/calendar_values.py`; `main.py` 15 141 → 15 120; Current Test r2; 1961/1961 + full platform/security gate PASS; exact source `a91e96f5ebac7c792f7358156914079babd7a669`; publisher #48036247867 SUCCESS; no UI/DB/storage/forms behavior change.

- **10.29-r1 UI regression repair / Issues #164/#556:** restored direct Табель обліку / Графіки / Звіти; Personnel local routes preserved; primary-menu set matches Stable r3; 1949/1949 + full platform/security gate PASS.

- **10.28-r10 architecture / Issue #290:** `_merge_dt_intervals` + `_subtract_dt_intervals` → `src/taxo/datetime_intervals.py`; `main.py` 15 172 → 15 141; Current Test r10; no UI/DB/storage/forms behavior change.

- [ARCHITECTURE_INVENTORY_v10.28-r9.md](ARCHITECTURE_INVENTORY_v10.28-r9.md) — Issue #290 worklog-segment extraction; main 15 414 → 15 172; Current Test r9.

- **10.28-r8 UI / Issue #556:** vehicle-document status small-viewport layout; date/filters/summary/actions separated into rows; deterministic Tk 900×540 guard; report data/storage unchanged; #556 remains OPEN.

- [ARCHITECTURE_INVENTORY_v10.28-r4.md](ARCHITECTURE_INVENTORY_v10.28-r4.md) — Issue #290 duration-value extraction; main 15 473 → 15 414; historical Test r4.

- [Fresh audit #164 / #556 — 05.12.2026](AUDIT_164_556_2026-12-05.md) — що реально закрито, що лишилося OPEN, і два bounded candidates.

- **10.28-r7 UX / Issue #164 (historical; navigation decision superseded by 10.29-r1):** menu «Розділи» → one canonical Працівники → Реєстр route; duplicate ordinary Табель / Графік водіїв entries removed from that menu; underlying routes preserved.
- **10.28-r6 historical UX / Issue #164 (superseded by 10.29-r1):** one visible top-level «Працівники» entry; internal Реєстр / Планування / Табель / Звіти; driver schedule via Працівники → Планування.
- **10.28-r5 historical UX / Issue #164:** report format/save flow unified.

## Актуальний стан

**16.12.2026 · [Стабільна 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9) · [Попередня 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)**

- У звіті документів авто виберіть PDF або Excel і натисніть «Зберегти…». «Відкрити останній» відкриває останній успішно записаний файл у цьому вікні. Зміна формату або скасування запису не замінює його.
- У перегляді наказу прокручуйте текст. Кнопки створення документів, друку й закриття залишаються доступними. Редагувати можна лише накази, для яких дозволено зміни.
- У формах маршрутів, ТО, ремонту та інтервалів тахографа хрестик і «Скасувати» запитують підтвердження, якщо дані змінено. Виберіть «Ні», щоб продовжити редагування, або «Так», щоб відкинути зміни.

Код випуску `ba884eb92404ca0953cc8a2103af9314bc969e9d`. Вісім файлів. Перевірено 2013 тестів, збірки Windows, Windows 7, macOS Intel та Apple Silicon, Microsoft Defender і цілісність пакетів. Схему бази не змінено. Новішої тестової версії немає.

[Перевірка інтерфейсу](AUDIT_UI_2026-12-16.md). Архітектурне завдання #290 залишається на паузі.

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r3](ARCHITECTURE_INVENTORY_v10.28-r3.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Docs-only CI policy

Після maintenance #251 звичайні зміни `README/HANDOFF/STATE/WORKLOG/docs/**`, включно з release notes та release index, не запускають повне пакування START, Windows 7 або macOS. Обов'язковий Windows PR check лишається і для docs-only виконує lightweight перевірку документації. Зміни product code, tests, build/release/security inputs або самих workflow лишаються full-CI sensitive.
