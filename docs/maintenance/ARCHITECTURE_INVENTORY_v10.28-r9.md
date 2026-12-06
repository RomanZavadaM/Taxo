# Architecture inventory — Taxo v10.28-r9

## Межа кроку

Behavior-preserving Issue #290 extraction. Нової бізнес-функції немає. Product identity на pre-version етапі навмисно лишається **10.28-r8** до повного green START/Windows/Win7/macOS gate.

## Власник логіки

Новий чистий модуль `src/taxo/worklog_segments.py` володіє одним зв'язним блоком нормалізації та перевірки частин зміни:

- `_record_value`;
- `interval_within`;
- `_segment_work_pair`;
- `segments_summary`;
- `normalized_segment_intervals`;
- `segment_overlap_details`;
- `segments_union_minutes`;
- `segments_overlap_minutes`;
- `gaps_minutes`;
- `gaps_summary`;
- `segment_overlap_message`;
- `segment_integrity_issues`.

`main.py` імпортує та re-export-ить ті самі імена, тому старі `main.<name>` та `core.<name>` callers зберігають контракт. `personnel_v91.py` продовжує бачити `core.normalized_segment_intervals` / `core.segments_union_minutes`.

## Межі безпеки

Перед переносом live search не знайшов feature-layer assignment/monkeypatch для extracted names. Новий модуль:

- не імпортує `main`;
- не використовує Tk/messagebox;
- не виконує SQL;
- не читає workspace paths;
- не змінює DB/schema, plan/fact, storage/backup, UI або official forms;
- використовує вже винесені pure dependencies `route_schedule.time_to_minutes` та `duration_values.minutes_hhmm`.

## Розмір

- `main.py` до кроку: **15 414** рядків;
- `main.py` після extraction: **15172** рядків;
- новий `worklog_segments.py`: **255** рядків.

Regression guard: `tests/test_v10_28_r9_worklog_segments_architecture.py`.
START package preflight також вимагає `src\taxo\worklog_segments.py`.

Issue #290 лишається OPEN після цього bounded slice.
