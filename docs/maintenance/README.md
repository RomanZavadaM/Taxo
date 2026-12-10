# Maintenance / контрольні матеріали Taxo

- **10.29-r8 architecture / Issue #290:** `schedule_audit_day_status_text` → `src/taxo/schedule_audit_values.py`; `main.py` 14 968 → 14 957; Current Test r8; 2007/2007 + full platform/security gate PASS; exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; publisher #48566023401 SUCCESS; no UI/DB/storage/forms behavior change.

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

- **Current Test:** [10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8), exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets, prerelease=true; START 2007/2007 + platform/security PASS; publisher #48566023401 SUCCESS.
- **Stable/Latest:** [10.29-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r1), exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets, prerelease=false, GitHub Latest.
- **Stable asset-name maintenance:** PR #890 / publisher #47853783486; clean `Taxo_v10_29_r1_...` filenames, 7 package assets unchanged by ID/SHA-256, checksum manifest regenerated only for filename entries.
- **Promotion:** PR #829 → `628720b4567133e53ea97a3f184a0cf1fbc8c617`; publisher #47406626938 SUCCESS; existing tag/product source/assets reused without rebuild.
- **Exact product proof:** START 1912/1912 PASS; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3).
- **Promotion proof:** Stable publisher #47826029577 SUCCESS; same tag/source/8 assets reused, no rebuild/tag move.

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r3](ARCHITECTURE_INVENTORY_v10.28-r3.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 виніс одометр/пробіг шляхівки у `waybill_odometer.py`; 10.27-r1 — форматування дати/часу в `waybill_datetime.py`; 10.27-r2 — helpers періоду підтвердження діяльності в `attestation_period.py`; 10.28-r3 — route schedule у `route_schedule.py`; 10.28-r4 — duration helpers у `duration_values.py`; 10.28-r9 — 12 pure worklog-segment helpers у `worklog_segments.py`; 10.28-r10 — два pure datetime interval helpers у `datetime_intervals.py`; 10.29-r2 — calendar/date helpers у `calendar_values.py`; 10.29-r3 — monthly-shift helpers у `monthly_shift_values.py`; 10.29-r4 — personnel helpers у `personnel_values.py`. 10.29-r5 додав `clock_durations.py`, r6 — `report_export_values.py`, r7 — `ui_input_values.py`, r8 — `schedule_audit_values.py`. Поточний r8 `main.py`: **14 957** рядків; compatibility збережено import/re-export.

Issue #290 лишається OPEN для наступних малих behavior-preserving extraction після повного recovery. Issue #289 завершений; Stable/Latest = 10.29-r1.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.

## Docs-only CI policy

Після maintenance #251 звичайні зміни `README/HANDOFF/STATE/WORKLOG/docs/**`, включно з release notes та release index, не запускають повне пакування START, Windows 7 або macOS. Обов'язковий Windows PR check лишається і для docs-only виконує lightweight перевірку документації. Зміни product code, tests, build/release/security inputs або самих workflow лишаються full-CI sensitive.

