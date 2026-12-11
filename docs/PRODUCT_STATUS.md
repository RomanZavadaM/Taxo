# Taxo — стан продукту

**Актуально 11.12.2026:** **Stable/Latest — v10.29-r8**, exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 clean Stable assets, prerelease=false, GitHub Latest; Stable publisher #48631111429 / run #159 SUCCESS. **Previous Stable / rollback — v10.29-r1**. Новішого Current Test немає.

> **Stable assets:** після owner-authorized packaging maintenance 11.12.2026 усі 4 Portable ZIP мають clean Stable names і зовні, і в кореневій папці всередині. Payload bytes preserved; tag/exact product source незмінні; Setup/START не змінені. Portable ZIP SHA-256 та checksum manifest оновилися лише через зміну ZIP container paths.

## Architecture policy #290 — актуально 11.12.2026
- #290 більше не означає «продовжувати зменшувати `main.py` кожною ревізією».
- Fresh inventory: `main.py` 14 957 lines / ~748 KiB; `src/taxo` 213 Python modules; 113 < 10 KiB; 62 < 5 KiB; 53 version-specific/historical modules.
- Поточний ризик двосторонній: великий legacy `main.py` ще існує, але механічне дроблення вже може погіршити орієнтацію через надмірну кількість дрібних файлів.
- Активний контракт: нові функції — у змістовний домен; старий блок — виносити лише цілісно й за практичної потреби; version-specific residue — поступово консолідувати, коли це безпечно.
- #290 = PAUSED / maintenance guard. Нову product revision лише заради extraction не створювати.

## 10.29-r8 — Stable / Latest / schedule-audit values architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `schedule_audit_day_status_text` moved to `src/taxo/schedule_audit_values.py`.
- `main.py` 14 968 → **14 957** lines; historical `main.schedule_audit_day_status_text` remains available via import/re-export.
- START **2007/2007 PASS**; Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; 8 clean Stable assets; Current Test publisher #48566023401 / run #158 SUCCESS; Stable promotion publisher #48631111429 / run #159 SUCCESS; packaging maintenance publisher #48755222568 / run #162 SUCCESS; no application rebuild/tag move.
- No UI/business behavior, DB/schema, plan/fact, calculations/report behavior, storage/backup, official-output or user-data change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## Historical Test 10.29-r7 — UI-input values architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` moved to `src/taxo/ui_input_values.py`.
- `main.py` 15 004 → **14 968** lines; old `main.<name>` call paths preserved via import/re-export.
- START **1999/1999 PASS**; Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `37746c603665ba10be3bd238f595f7d832c35753`; 8 assets; publisher #48409222176 / run #157 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, calculations/report behavior, storage/backup, official-output or user-data change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## Historical Test 10.29-r6 — report-export values architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `format_hours`, `_month_export_items`, `_default_export_day_type` moved to `src/taxo/report_export_values.py`.
- `main.py` 15 018 → **15 004** lines; old call paths preserved via import/re-export.
- START **1990/1990 PASS**; Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `637356e7c5df694d68f4119e2231e696a8887308`; 8 assets; publisher #48389929945 / run #156 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, report calculation/content, storage/backup or official-output change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## Historical Test 10.29-r5 — clock-duration architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `parse_hours`, `duration_minutes`, `segment_duration`, `_interval_overlap_minutes` moved to `src/taxo/clock_durations.py`.
- `main.py` 15 041 → **15 018** lines; old call paths preserved via import/re-export.
- START **1983/1983 PASS**; Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `f56c4dce5976874676e739f78ab06ea792509819`; 8 assets; publisher #48155254833 / run #155 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, report calculation/content, storage/backup or official-output change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## 10.29-r4 — Historical Test / personnel architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `employee_employed_on` and `employee_name` moved to `src/taxo/personnel_values.py`.
- `main.py` 15 057 → **15 041** lines; old call paths preserved via import/re-export.
- START preflight requires the new module; START **1975/1975 PASS**.
- Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`; 8 assets; publisher #48102386525 / run #154 SUCCESS.
- Defender signature update retries only known transient network/installer errors; malware scan remains mandatory.
- No UI/business behavior, DB/schema, plan/fact, historical-timesheet rule, report calculation/content, storage/backup or official-output change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## 10.29-r3 — Historical Test / monthly-shift architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4` moved to `src/taxo/monthly_shift_values.py`.
- `main.py` 15 120 → **15 057** lines; old call paths preserved via import/re-export.
- START preflight requires the new module; START **1968/1968 PASS**.
- Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `8aaf225787548759f9e2c31416a16d9e1c809159`; 8 assets; publisher #48076529394 / run #153 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, report calculation/content, storage/backup or official-output change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## 10.29-r2 — Historical Test / calendar-values architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` moved to `src/taxo/calendar_values.py`.
- `main.py` 15 141 → **15 120** lines; old call paths preserved via import/re-export.
- START preflight requires the new module; exact-source START **1961/1961 PASS**.
- Windows/Win7/macOS Intel+ARM + Defender/integrity PASS.
- Exact product source `a91e96f5ebac7c792f7358156914079babd7a669`; 8 assets; publisher #48036247867 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, report content, storage/backup or official-output change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## 10.29-r1 — Historical Stable / відновлення основної навігації
- Owner-reported regression from r6/r7 repaired.
- Direct **Табель обліку / Графіки / Звіти** restored in the main sidebar.
- Personnel **Реєстр / Планування / Табель / Звіти** remains available as an additional route.
- r6/r7 guards inverted so hiding primary entries is now a regression failure.
- Main-menu set explicitly compared with Stable r3: no primary section lost.
- Exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`; 8 assets; START 1949/1949; platform/security PASS; Test publisher #47823128673; Stable publisher #47826029577; no rebuild/tag move.
- DB/schema, plan/fact, calculations, storage/backup and official forms unchanged.
- #164/#556 remain OPEN for wider/manual acceptance.

## 10.28-r10 — datetime interval architecture extraction
- Issue #290 bounded behavior-preserving slice.
- `_merge_dt_intervals` + `_subtract_dt_intervals` moved to `src/taxo/datetime_intervals.py`.
- `main.py` 15 172 → 15 141 lines; old call paths preserved via import/re-export.
- START 1944/1944 and full Windows/Win7/macOS + Defender/integrity gates PASS.
- Exact product source: `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`; 8 assets; publisher #47789161383 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, attestation rules, storage/backup or official-output change.
- #290 remains OPEN.

## 10.28-r9 — worklog segment architecture extraction
- Issue #290 bounded behavior-preserving slice.
- 12 pure worklog segment normalization/integrity helpers moved to `src/taxo/worklog_segments.py`.
- `main.py` 15 414 → 15 172 lines; old call paths preserved via import/re-export.
- START 1938/1938 and full Windows/Win7/macOS + Defender/integrity gates PASS.
- Exact product source: `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`; 8 assets; publisher #47690626094 SUCCESS.
- No UI/business behavior, DB/schema, plan/fact, storage/backup or official-output change.
- #290 remains OPEN.

## 10.28-r8 — звіт документів ТЗ на малому viewport
- Issue #556, bounded UI layout slice.
- Дата/календар, два фільтри, summary та actions рознесені по окремих рядках.
- Deterministic live-Tk 900×540 stress guard — PASS; це не physical 150% DPI acceptance.
- DB/schema, plan/fact, report data/content, filename helper, storage/backup та official forms не змінені.
- #556 лишається OPEN; #164/#290 не змішувались.

## 10.28-r7 — єдиний кадровий маршрут у меню «Розділи»
> Historical decision superseded by 10.29-r1 after owner acceptance identified feature/navigation loss.

- Issue #164, bounded UX navigation slice.
- Меню «Розділи»: один canonical route **Працівники → Реєстр**.
- Ordinary section entries **Табель** і **Графік водіїв** прибрані лише з цього меню.
- Personnel/compatibility/service routes та underlying tabs/callbacks збережені.
- Sidebar r6 з одним верхньорівневим «Працівники» та Реєстр / Планування / Табель / Звіти збережений.
- DB/schema, plan/fact, calculations, storage/backup, report contents, filename helpers та official forms не змінені.
- #164 лишається OPEN; #556 і #290 не змішувались.

## 10.28-r6 — один верхньорівневий кадровий вхід
> Historical decision superseded by 10.29-r1; hiding direct Timesheet/Schedules/Reports is no longer the active contract.
- Issue #164, bounded UX navigation slice.
- Один видимий верхньорівневий «Працівники».
- Усередині: Реєстр / Планування / Табель / Звіти; графік водіїв через Працівники → Планування.
- Legacy/core/service routes збережені.

## 10.28-r5 — уніфікація звітів і термінів
- Issue #164, bounded UX slice.
- П-5: один selector формату + одна `Зберегти…` + одна `Відкрити останній`.
- Vehicle document report: selector формату + одна `Зберегти…`.
- Selected-person та legacy work report bars: selector формату + одна `Зберегти…`.
- Контроль №340: user-facing save wording вирівняний до однієї назви.
- Report calculations/content, DB/schema, plan/fact, storage/backup, filename helpers і navigation routes не змінені.
- Дубльовані входи лишаються окремим наступним #164 slice.
- Stable/Latest лишається v10.28-r3; r5 — Current Test prerelease.

## 10.28-r4 — перетворення тривалості
- Issue #290, behavior-preserving architecture slice.
- 7 helper-функцій тривалості перенесені з `main.py` у `src/taxo/duration_values.py`.
- `main.py`: 15 473 → **15 414**; старі `main.<name>` збережені через import/re-export.
- START preflight і regression захищають старі формати десяткових годин / HH:MM / signed balance.
- UI/business behavior, DB/schema, plan/fact, storage/backup, робочі дані та офіційні українські форми не змінені.
- Stable/Latest лишається v10.28-r3; r4 — Test prerelease.

## Версії
- **Stable / Latest:** [v10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
- exact immutable product source: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`
- 8 clean Stable assets; prerelease=false; GitHub Latest
- exact-source START **2007/2007 PASS**
- Windows / Windows 7 / macOS Intel+ARM — SUCCESS; Defender/integrity — PASS
- Stable promotion publisher #48631111429 / run #159 — SUCCESS; packaging maintenance publisher #48755222568 / run #162 — SUCCESS
- **Previous Stable / rollback:** [v10.29-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r1)
- **Current Test:** новішої тестової ревізії немає; r8 уже Stable/Latest.
## Поточний функціональний стан

### Архітектура route schedule — 10.28-r3
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text` перенесені в `src/taxo/route_schedule.py`;
- старі `main.<name>` збережені через import/re-export;
- `main.py`: 15 580 → 15 473 рядки, no-growth guard 15 473;
- новий модуль без Tk та без імпорту `main`;
- UI/business behavior, DB/schema, plan/fact, storage/backup, user data та official Ukrainian output forms не змінені;
- Issue #290 лишається OPEN для ширшої модульності.

### Підготовлений PDF — 10.28-r2
- suggested filename більше не містить internal document ID suffix;
- формат: `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- legacy/invalid timestamp fallback: `дата-невідома`;
- PDF content, controlled revision, snapshot/provenance, catalog/store/index, DB/schema and plan/fact unchanged;
- Issue #164 remains OPEN for the wider filename/UX line.


### Підготовлений DOCX — 10.28-r1
- suggested filename більше не містить internal `snapshot_id`;
- формат: `<назва>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- legacy/invalid time fallback: `дата-невідома`;
- export screens use verified snapshot `created_at + edit_revision`;
- snapshot/provenance, store/index/catalog, DB/schema, plan/fact and DOCX content unchanged;
- Issue #164 remains OPEN for the wider filename/UX line.


### Копія DOCX для редагування — 10.27-r10
- технічне `_edit` та fallback `Taxo_document_edit.docx` прибрані з suggested filename;
- відомий файл → `<stem>_копія-для-редагування.docx`;
- fallback → `Підготовлений_документ_копія-для-редагування.docx`;
- DOCX content, snapshot, catalog/storage, DB/schema, plan/fact unchanged;
- Issue #164 remains OPEN for the wider filename/UX line.


### Простий місячний графік — 10.27-r9
- для одного працівника без ПІБ filename більше не використовує `ID-...`;
- за наявності табельного номера: `працівник-<табельний-номер>`;
- без ПІБ і табельного номера: `працівник-<Taxo-ID>`;
- імена для працівника з ПІБ та multi-employee contract не змінені;
- дані графіка, PDF/XLSX content, DB/schema, plan/fact, storage/backup unchanged;
- Issue #164 remains OPEN for the wider UX/report naming line.


### Контроль №340 — 10.27-r8
- suggested PDF filename: `Контроль_340_YYYY-MM_<ПІБ>.pdf`;
- calculations and PDF contents unchanged;
- Issue #164 remains OPEN for the wider UX/report naming line.


### Назви звіту документів авто — 10.27-r7
- для 4 комбінацій «в експлуатації/усі авто» × «проблемні/усі стани» формуються різні читабельні PDF/XLSX filename;
- дата стану також входить до filename;
- content/filter semantics не змінені;
- Issue #164 лишається OPEN для ширшої UX-лінії.

### Учасники / ТЗ у вузьких вікнах — 10.27-r6
- picker hint і edit identity підлаштовують wraplength під фактичну ширину;
- live Tk перевіряє 760×520 та 520×240 і доступність основних кнопок;
- DB/schema/business/storage unchanged;
- Issue #556 лишається OPEN для ширшого ручного DPI/навігаційного приймання.


### Накази → Учасники / ТЗ — 10.27-r4
- перед збереженням ролі/примітки повторно перевіряється активний наказ;
- застарілий відкритий діалог не може записати зміни у попередній наказ після перемикання реєстру;
- оригінальні роль/примітка лишаються незмінними, діалог лишається відкритим, користувач отримує явне повідомлення;
- нове повідомлення display-localized для uk/en/de/es/fr/ko/ja/zh-CN;
- fresh audit підтвердив наявне regression-покриття add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore;
- БД/schema, plan/fact, frozen participant snapshot, storage contract та офіційні українські форми не змінені;
- Issue #553 закрито як completed після прямого owner acceptance і promotion r4 у Stable.


### Повна локалізація — 10.27-r3
- runtime UI підтримує українську, English, Deutsch, Español, Français, 한국어, 日本語, 简体中文;
- перемикач мови зберігає вибір і застосовує його після перезапуску;
- Windows/Win7 installer має ті самі 8 мов;
- current user/admin/product docs мають 8-мовні дерева;
- persisted business values лишаються канонічними українськими; локалізація не змінює schema/plan/fact/user files;
- Combobox показує localized display, але зберігає canonical value;
- ПІБ, назви ТЗ, назви документів та інші довільні дані користувача не перекладаються як UI;
- офіційні українські вихідні документи не перекладаються автоматично;
- localization completeness та CJK Unicode smoke входять у regression на Windows, Win7 і macOS.


### Архітектура — 10.27-r1
- Issue #290 лишається активною лінією поступового розділення великих Python-файлів;
- r10 owner `src/taxo/waybill_odometer.py` збережений;
- r1 owner `src/taxo/waybill_datetime.py` отримав форматування дат/часу шляхівки;
- `main.py`: 15 617 → 15 597 рядків у r1 (15 738 → 15 597 сумарно за r10+r1);
- старі `main.<function>` збережені через import/re-export;
- schema, plan/fact, user data, storage та зовнішня поведінка не змінені;
- regression фіксує ownership і no-growth budget `15597`.

### Єдиний каталог документів — стан після 10.26-r9
- Issue #289 **CLOSED / completed** після fresh post-r9 inventory;
- активні source families: `paper`, `vault`, `order`, `correspondence`, `employee_document`, `vehicle_document`, `tachograph_scan`, `stoir_document`, `stoir_request_document`;
- r9 exact repair-request documents лишаються у `Data/STOIRDocuments/request_<request_id>/...` з metadata `vehicle_repair_request_documents`, exact request navigation і backup/restore;
- r8 event documents, r7 tachograph scans та r5/r6 source navigation лишаються без змін;
- generated `Output` — шляхівки, бланки підтвердження діяльності, звіти, відомості, графіки й інші PDF/DOCX — не індексуються як source family лише через факт формування;
- OCR/AI: ANALYZE → PROPOSE → REVIEW → явний APPLY; automatic APPLY/merge/physical re-sort вимкнені.


### Єдиний каталог документів — 10.26-r7
- r5/r6 джерела `correspondence`, `employee_document`, `vehicle_document` і exact source navigation збережені;
- додано read-only source `tachograph_scan` із stable `discs.id`;
- scan bytes лишаються у `Data/TachographScans`, metadata — у тахографічній БД; каталог не створює другу копію;
- «Відкрити вибране» відкриває наявний скан; «Перейти до джерела» фокусує exact тахокарту;
- source navigation не запускає legacy auto-recognition і не змінює intervals/status;
- `tachograph_scan:<id>` підтримується у логічних «Моїх папках» без копіювання bytes;
- штатний backup/restore збережений: тахо-БД резервується як раніше, bytes сканів — за штатної опції `include_tacho_scans`;
- інструктажі/інструкції/prepared outputs не дублюються, бо вже проходять через PaperDocuments/DocumentVault;
- СТОІР не має власного file tree; шляхівки відкладені до доказу exact persistent file↔row ownership;
- OCR/AI: ANALYZE → PROPOSE → REVIEW перед явним APPLY; automatic APPLY/merge/re-sort вимкнені.

### Єдиний каталог документів — 10.26-r6
- r5 read-only індексація `correspondence`, `employee_document`, `vehicle_document` збережена;
- вихідні файли не переносяться й не дублюються;
- stable logical keys і stable Taxo ID лишаються основою ідентичності;
- додано окрему дію **«Перейти до джерела»**;
- кореспонденція відкривається на конкретному листі;
- документ працівника — на конкретному записі реєстру, включно з архівним;
- документ ТЗ — у картці потрібного ТЗ з виділеним конкретним документом;
- **«Відкрити вибране»** та **«Перейти до джерела»** не підміняють одне одного;
- vehicle copies перевіряються за size/SHA256, correspondence attachments — штатним integrity-контролем;
- «Мої папки» зберігають logical membership без копіювання bytes;
- backup/restore використовує наявні доменні сховища без паралельної системи;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне сортування файлів у r6 не ввімкнені.

### ТЦК — Stable 10.26-r4
- many-to-many працівник↔ТЗ;
- один працівник може бути на кількох ТЗ;
- ТЗ може мати 0/1/кілька ТЦК-працівників;
- ТЗ без працівника лишається у відомості й експортується з порожнім полем;
- persisted link читається на дату відомості;
- operational driver↔vehicle не підставляється автоматично.

### Документи
- готові документи, PaperDocuments і immutable DocumentVault;
- паперовий підпис окремо від скана;
- optional scans + історія заміни/прибирання;
- пошук, дата, вид, категорія, працівник, ТЗ, скани;
- сортування й дерево «За видами / За датами / Мої папки»;
- власні логічні папки без копіювання bytes;
- контрольовані копії документів працівників і ТЗ;
- full backup/restore з integrity-перевірками.

### Кореспонденція
Вхідні/вихідні, нумерація, вкладення, sent/received facts, history/deadlines, справи/теми та ланцюжки. Реєстрація документа не означає автоматично факт відправлення/отримання.

### Накази
Явні працівники/ТЗ/пари, редагування учасників і закріплень, preview, DOCX/PDF/JPG, історія та backup/restore. Папір лишається первинним там, де це визначено процесом підприємства.

### Інструктажі / стажування
Типові програми БДР/ОП, планові/подієві сесії, immutable revisions, вибір працівників, prepared DOCX, окремий факт проведення/evidence. Створений документ не означає автоматично проведений інструктаж.

### Персонал / графіки / робочий час
Картки працівників, ролі з датами, документи й контроль строків, прості графіки, водійські графіки, план/факт, табелі, П-5, контроль праці/відпочинку та 60-денний реєстр.

### Транспорт / СТОІР
Картки ТЗ, пробіг, документи, Taxo-owned copies з source/size/SHA-256, архівування без видалення bytes, ТО/ремонти, звіти стану документів. Для записаного факту ТО/ремонту r8 дозволяє додати реальні акти, протоколи, рахунки й фото до керованого `Data/STOIRDocuments`; вони входять у backup/restore та read-only каталог.

### Тахограф
Аналогові тахокарти, кандидати розпізнаних інтервалів, ручне підтвердження та протоколи. Автоматичне розпізнавання не підміняє перевірений факт.

## Перевірки

### r1 Test / exact-source verification
- immutable release source `2aed24532792c5c94a6a235ab69961891f1e30da`;
- START #46646174114 — 1839/1839 PASS;
- Windows #46646174016, Win7 #46646173968, macOS Intel/ARM #46646173956 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46648148140 — SUCCESS; 8 canonical assets; prerelease=true.

### r8 Test / exact-source verification
- immutable release source `a4e135f5a620b131d981649090dd31f7da731103`;
- START #46493101879 — 1823/1823 PASS;
- Windows #46493100956, Win7 #46493100866, macOS Intel/ARM #46493101025 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46495365505 — SUCCESS; 8 canonical assets; prerelease=true.

### Stable r4
- exact-source START — 1795/1795 PASS;
- Windows, Win7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + integrity — PASS;
- promotion publisher #46393378846 — SUCCESS.

### r7 Test / exact-source verification
- product candidate `14a649d33f36f736707943447be67901d33a4672`: START #46465249536, Windows #46465249745, Win7 #46465249592, macOS #46465249965 — SUCCESS;
- final immutable source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`: START #46471877930, Windows #46471878052, Win7 #46471878583, macOS #46471878116 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46474095549 — SUCCESS.

### r6 Test / historical verification
- exact release source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`;
- final exact-source START #46437287366, Windows #46437287484, Win7 #46437287340, macOS #46437287470 — SUCCESS;
- publisher #46443441180 — SUCCESS.

## Локалізація — 10.27-r3 candidate
- runtime UI: **uk/en/de/es/fr/ko/ja/zh-CN**;
- видимий language selector у меню; вибір зберігається й застосовується після restart;
- українська — канонічна мова persisted business values;
- display↔canonical mapping не дозволяє перекладу потрапити в SQLite/settings замість канонічного значення;
- Windows/Windows 7 installer: ті самі 8 мов;
- актуальна користувацька й адміністративна документація перекладається всіма мовами проєкту;
- офіційні українські вихідні форми не перекладаються мовчки.

## Дані й резерв
GitHub — канонічне джерело коду/releases/checksums. Робочі дані підприємства не входять у release. Google Drive у процесі розробки використовується як незалежний резерв документації/recovery, а не коду.

## Fresh audit #164/#556 — 05.12.2026

- #164 remains OPEN, but current filename cleanup is largely complete. Confirmed residuals are duplicate navigation paths and inconsistent report UX (notably parallel PDF/Excel actions in P-5 and vehicle-document report).
- #556 remains OPEN for full physical/manual DPI/platform/navigation acceptance. Original eight concrete defects from the issue body are already addressed by existing code/regressions and should not be planned again as unresolved.
- Fresh viewport risk: vehicle-document report has fixed horizontal top/footer at minimum 900×540 and no dedicated small-viewport live gate.
- Full evidence: `docs/maintenance/AUDIT_164_556_2026-12-05.md`.

## Далі
Issue #769 (повна локалізація) завершений і входить у Stable 10.28-r3. Issue #289 (єдиний каталог документів) також завершений. Активні довгі лінії: #290 — maintenance/policy балансу доменів без монолітів і надмірної фрагментації (не автоматичний product slice), #164 — ширший UX/назви, #556 — ручне UI/DPI/навігаційне приймання. Наступну продуктову ревізію обирати лише одним bounded slice після fresh live audit.

[Release index](releases/RELEASE_INDEX.md) · [Release notes r10](releases/RELEASE_NOTES_v10.26-r10.md) · [Release notes r9](releases/RELEASE_NOTES_v10.26-r9.md) · [Release notes r8](releases/RELEASE_NOTES_v10.26-r8.md) · [Release notes r7](releases/RELEASE_NOTES_v10.26-r7.md) · [Release notes r6](releases/RELEASE_NOTES_v10.26-r6.md) · [User manual](guides/USER_MANUAL.md) · [Stable audit r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)


## Історичний Test 10.27-r2 — 01.12.2026
- exact source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`; 8 canonical assets; prerelease=true.
- START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS; publisher #46706005312 SUCCESS.
- `attestation_period.py` owns parsing/formatting of activity-attestation period; main.py 15 597 → 15 579.
- Stable remains 10.27-r1.
- next after recovery: 10.27-r3 localization (Issue #769).

## 10.27-r5 — P-5 filename scope
- `Табель_П5_YYYY-MM_активні-працівники.pdf/.xlsx`;
- `Табель_П5_YYYY-MM_усі-працівники.pdf/.xlsx`;
- contents and formulas of P-5 unchanged;
- plan/fact, DB/schema/storage/backup unchanged;
- Issue #164 remains open for the broader UX line.

