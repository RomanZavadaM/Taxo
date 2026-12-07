# Документація Taxo

## Актуальний стан — 07.12.2026

- **Stable / Latest:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** 10.28-r10, exact source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets, prerelease=true; START 1944/1944 + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS; publisher #47789161383 SUCCESS.
- r10 — Issue #290 architecture: `_merge_dt_intervals` + `_subtract_dt_intervals` → `src/taxo/datetime_intervals.py`; `main.py` 15 172 → 15 141; user behavior не змінено.
- r9 — Issue #290 architecture: 12 pure worklog-segment helpers винесено в `src/taxo/worklog_segments.py`; `main.py` 15 414 → 15 172; user behavior не змінено.
- r8 — historical Issue #556 UI: vehicle-document report small-viewport layout.
- r7 — Issue #164 UX navigation: меню «Розділи» має один canonical route Працівники → Реєстр; duplicate ordinary Табель / Графік водіїв прибрані з цього меню; underlying personnel/service routes збережені.
- r6 — historical Test: один видимий верхньорівневий «Працівники» + внутрішні Реєстр / Планування / Табель / Звіти; driver schedule через Працівники → Планування.
- r1/r2 прибрали внутрішні ID із suggested filename prepared DOCX/PDF та залишили читабельний timestamp + revision.
- r4 — architecture-only Issue #290: duration-value helpers → `src/taxo/duration_values.py`; `main.py` 15 473 → 15 414; behavior/data contracts unchanged.
- r3 — architecture-only Issue #290: route schedule/time helpers винесені у `src/taxo/route_schedule.py`; `main.py` 15 580 → 15 473; поведінка, DB/schema і storage не змінені.
- Stable localization boundary: uk/en/de/es/fr/ko/ja/zh-CN, display-only.
- Історичні release notes/audits не переписуються як поточний стан.

## Користувацькі довідки
- [Короткий старт](guides/QUICK_START.md)
- [Повна інструкція користувача](guides/USER_MANUAL.md)
- [Адміністрування, workspace і backup](guides/ADMIN_GUIDE.md)
- [Персонал](guides/PERSONNEL_GUIDE.md)
- [Звіти й друк](guides/REPORTS_GUIDE.md)
- [Експлуатація та СТОІР](guides/OPERATIONS_STOIR_GUIDE.md)
- [Тахограф](guides/TACHOGRAPH_GUIDE.md)
- [Типові проблеми](guides/TROUBLESHOOTING.md)

## Система і дані
- [Огляд системи](SYSTEM_OVERVIEW.md)
- [Модель даних і зберігання](DATA_MODEL_AND_STORAGE.md)
- [Збереження документів та AI-класифікація](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Стан продукту](PRODUCT_STATUS.md)

## Розробка / recovery
- [START_HERE](../START_HERE.md)
- [HANDOFF_CURRENT](../HANDOFF_CURRENT.md)
- [PROJECT_STATE](../PROJECT_STATE.md)
- [Release index](releases/RELEASE_INDEX.md)
- [Release notes 10.28-r10 — Test](releases/RELEASE_NOTES_v10.28-r10.md)
- [Release notes 10.28-r7 — Test](releases/RELEASE_NOTES_v10.28-r7.md)
- [Release notes 10.28-r6 — historical Test](releases/RELEASE_NOTES_v10.28-r6.md)
- [Release notes 10.28-r5 — historical Test](releases/RELEASE_NOTES_v10.28-r5.md)
- [Release notes 10.28-r4 — historical Test](releases/RELEASE_NOTES_v10.28-r4.md)
- [Release notes 10.28-r3 — Stable](releases/RELEASE_NOTES_v10.28-r3.md)
- [Release notes 10.28-r2](releases/RELEASE_NOTES_v10.28-r2.md)
- [Release notes 10.28-r1](releases/RELEASE_NOTES_v10.28-r1.md)
- [Release notes 10.27-r10](releases/RELEASE_NOTES_v10.27-r10.md)
- [Release notes 10.27-r9](releases/RELEASE_NOTES_v10.27-r9.md)
- [Release notes 10.27-r8](releases/RELEASE_NOTES_v10.27-r8.md)
- [Release notes 10.27-r7](releases/RELEASE_NOTES_v10.27-r7.md)
- [Release notes 10.27-r4 — Stable](releases/RELEASE_NOTES_v10.27-r4.md)
- [Release notes 10.27-r3](releases/RELEASE_NOTES_v10.27-r3.md)
- [Release notes 10.27-r2](releases/RELEASE_NOTES_v10.27-r2.md)
- [Release notes 10.27-r1](releases/RELEASE_NOTES_v10.27-r1.md)
- [Release notes 10.26-r10](releases/RELEASE_NOTES_v10.26-r10.md)
- [Release notes 10.26-r9](releases/RELEASE_NOTES_v10.26-r9.md)
- [Release notes 10.26-r8](releases/RELEASE_NOTES_v10.26-r8.md)
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
