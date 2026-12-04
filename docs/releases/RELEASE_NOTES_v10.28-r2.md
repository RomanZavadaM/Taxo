# Taxo v10.28-r2 — читабельне ім’я prepared PDF

> Candidate / Current Test line. Stable/Latest залишається **v10.27-r4** до окремого прямого рішення власника.

## Що змінено

У PDF-копії контрольованої редакції підготовленого документа suggested filename більше не показує внутрішній фрагмент document ID.

Новий формат:
- нормальний timestamp: `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- legacy/некоректний timestamp: `<назва>_дата-невідома_редакція-N.pdf`.

Приклад: `Інструкція _ тест_2026-12-04_15-09-18_редакція-3.pdf`.

## Межі зміни

- Це filename-only UX slice Issue #164.
- Не змінюються PDF content, controlled revision, snapshot/provenance, catalog/store/index або registration.
- Не змінюються DB/schema, plan/fact, storage/backup чи офіційні українські форми.
- Stable/Latest лишається `v10.27-r4`.

## Regression

- internal ID suffix не потрапляє у suggested filename;
- timestamp і номер редакції лишаються видимими;
- legacy timestamp має явний fallback `дата-невідома`;
- portable filename sanitization збережений;
- pre-version exact head `fe37ed5b077434aac3ae07196c972016b18a5f6d`: START 1905/1905 + Windows/Win7/macOS + security PASS.
