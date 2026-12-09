# HANDOFF_CURRENT — Taxo

**09.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r6. Product, multilingual documentation and recovery #60 are CLOSED / COMPLETE.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r6`, exact immutable source/tag target `637356e7c5df694d68f4119e2231e696a8887308`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r6`; `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164, #290 and #556 remain OPEN and separate.

## 10.29-r6 — що зроблено
- Один вузький архітектурний крок Issue #290 без зміни поведінки програми.
- `format_hours`, `_month_export_items`, `_default_export_day_type` винесено з `main.py` до `src/taxo/report_export_values.py`.
- Старі способи виклику збережені.
- `main.py` зменшено з 15 018 до **15 004** рядків.
- Інтерфейс, база даних, план/факт, розрахунки й вміст звітів, сховище документів, резервні копії, офіційні форми та дані користувача не змінювалися.

## Перевірка і публікація
- START #48273921458 — **1990/1990 PASS**.
- Windows #48273921729 — SUCCESS; Microsoft Defender і перевірка цілісності — PASS.
- Windows 7 #48273921443 — SUCCESS; Microsoft Defender і перевірка цілісності — PASS.
- macOS #48273921463 — Intel та Apple Silicon SUCCESS.
- Publisher #48389929945 / run #156 — **SUCCESS**.
- Release read-back: `v10.29-r6`, prerelease=true, draft=false, exactly 8 assets, tag target exactly `637356e7c5df694d68f4119e2231e696a8887308`.
- Stable/Latest read-back remains `v10.29-r1`; promotion не виконувалася.

## Recovery
- #54 Stable 10.29-r1 — CLOSED / COMPLETE.
- #55 Stable asset-name maintenance — CLOSED / COMPLETE.
- #56–#59 Current Test r2–r5 — CLOSED / COMPLETE.
- #60 Current Test 10.29-r6 — **CLOSED / COMPLETE**.
- Drive folder: `60_CURRENT_DOCS_2026-12-09_10.29-r6_TEST` / `1L1IFFVWZo3KeyygkoJ1yc6DNWAJ6AxOg`.
- Exactly 10 standard recovery documents; historical #59 remains unchanged.
- First full read-back: **10/10 exact PASS**.
- After private TAXO_PROFILE refresh, repeated full read-back: **10/10 exact PASS**.
- Repeated counts: TAXO_PROFILE **491/491**, HANDOFF **30/30**, PROJECT_STATE **496/496**, WORKLOG **2548/2548**, CHECKPOINT **20/20**, RELEASE_INDEX **125/125**, PRODUCT_STATUS **310/310**, START_HERE **89/89**, README **281/281**, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION **274/274**.
- Публічну документацію синхронізовано у 105 файлах усіма 8 мовами.

## Наступна дія
Fresh-reconcile from `START_HERE.md` before the next bounded product slice. Do not promote r6 to Stable without explicit owner approval.