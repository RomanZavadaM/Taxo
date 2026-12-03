# Taxo v10.27-r7 — vehicle document report filename scope

> Candidate / Current Test line. Stable/Latest remains **v10.27-r4** until a separate owner decision.

## Що виправлено

У звіті **«Стан документів транспортних засобів»** різні комбінації двох фільтрів більше не пропонують однакове ім’я файла.

Ім’я тепер містить:
- дату стану;
- коло ТЗ: `в-експлуатації` або `усі-авто`;
- коло станів: `проблемні-та-попередження` або `усі-стани`.

Приклад:
`Стан_документів_авто_2026-12-03_в-експлуатації_проблемні-та-попередження.pdf`.

Це прибирає ризик випадкового перезапису іншої вибірки під тим самим ім’ям.

## Межа зміни

- зміст PDF/XLSX не змінюється;
- DB/schema/business rules/storage/backup не змінюються;
- фільтри звіту працюють як раніше;
- нова логіка живе в окремому `src/taxo/vehicle_document_report_filename.py`, не в `main.py`;
- офіційні українські вихідні форми не змінюються.

## Regression

- усі 4 комбінації фільтрів дають різні імена;
- підтримуються тільки PDF/XLSX;
- UI використовує helper замість одного generic filename;
- START package guard вимагає новий helper;
- pre-version START/Windows/Win7/macOS — SUCCESS.
- final candidate tree is validated again after the last version/guard synchronization before merge. Exact-head validation is triggered after the last guard-sync batch.

Issue #164 лишається OPEN для ширшої UX-лінії.
- final validation includes synchronization of all 52 current-version guards reported by the first exact-head START run.
