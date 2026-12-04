# Taxo v10.28-r3 — Stable

> Stable / Latest за рішенням власника від 04.12.2026. Exact immutable product source: `18a3109524e5ca935d05e89f65baf6f9171d1747`. Використовуються ті самі 8 перевірених assets, що були опубліковані у Test; tag і product source не рухаються.

## Що входить у Stable 10.28-r3

Це накопичений стабільний випуск після v10.27-r4.

### 10.28-r1 — читабельне ім’я prepared DOCX
- suggested filename більше не показує внутрішній `snapshot_id`;
- формат: `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- fallback для старого/некоректного timestamp: `дата-невідома`;
- вміст DOCX, snapshot/provenance, catalog/store/index, DB/schema, plan/fact не змінені.

### 10.28-r2 — читабельне ім’я prepared PDF
- suggested filename більше не показує внутрішній document ID;
- формат: `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- fallback для старого/некоректного timestamp: `дата-невідома`;
- PDF content, controlled revision, snapshot/provenance, catalog/store/index, DB/schema, plan/fact не змінені.

### 10.28-r3 — route schedule parser винесено з main.py
Без нової бізнес-функції. У чистий `src/taxo/route_schedule.py` винесено:
- `time_to_minutes`;
- `parse_hhmm`;
- `ROUTE_POINT_TYPES`;
- `parse_route_schedule_text`;
- `route_schedule_to_text`.

Старі `main.<name>` збережені через import/re-export, тому зовнішня поведінка не змінюється.

## Архітектурний результат
- `main.py`: **15 580 → 15 473** рядки;
- новий модуль не імпортує Tk або `main`;
- START preflight окремо перевіряє `route_schedule.py`;
- regression фіксує ownership/re-export, midnight inference, round-trip, валідацію часу і no-growth budget.

## Межі
- без змін DB/schema, plan/fact, storage/backup або файлів користувача;
- без змін офіційних українських форм;
- без нових залежностей;
- без зміни UI/business behavior у r3;
- робоче сховище користувача не входить у release і не потребує перенесення через це оновлення.

## Перевірка exact source
Exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`:
- START **1912/1912 PASS**;
- Windows — SUCCESS;
- Windows 7 — SUCCESS;
- macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + post-scan integrity — PASS;
- повний Test publisher #47402635644 — SUCCESS;
- 8 canonical release assets.
