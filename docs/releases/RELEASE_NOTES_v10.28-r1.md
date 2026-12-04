# Taxo v10.28-r1 — читабельне ім’я підготовленого DOCX

> Candidate / Current Test line. Stable/Latest залишається **v10.27-r4** до окремого прямого рішення власника.

## Що змінено

При експорті підготовленого DOCX Taxo більше не показує у suggested filename останні 8 символів внутрішнього `snapshot_id`.

Новий формат:
- `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- для старого/некоректного часу — читабельний fallback `дата-невідома`.

Обидва екрани експорту беруть час створення та номер редакції з перевіреного snapshot summary.

## Межі зміни

- filename-only UX slice Issue #164;
- internal snapshot ID і provenance всередині DOCX не змінюються;
- snapshot/store/index/catalog/registration не змінюються;
- DB/schema, plan/fact, DOCX content і official Ukrainian forms не змінюються;
- Stable/Latest лишається `v10.27-r4`.

## Regression

- читабельний timestamp + редакція;
- internal `snapshot` / `pd-` не входять у filename contract;
- legacy time має людський fallback;
- обидва export screens використовують `created_at + edit_revision`;
- candidate identity = `10.28-r1`, stable marker = `10.27-r4`.
