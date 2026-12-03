# Taxo v10.27-r7 — vehicle document report filename scope

> Current Test / prerelease. Stable/Latest remains **v10.27-r4** until a separate owner decision.
>
> Exact immutable release source: `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`; final PR head `433542e47398319117b21047a2d5e0ceb9a6819b` has the identical product tree and passed START 1892/1892 + Windows/Win7/macOS.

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
- final PR head START 1892/1892 + Windows/Win7/macOS — SUCCESS;

Issue #164 лишається OPEN для ширшої UX-лінії.

Перший exact-head START виявив 52 застарілі current-version guards; їх синхронізовано до r7 без послаблення тестів, після чого фінальна матриця стала зеленою.
