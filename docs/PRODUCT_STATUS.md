# Taxo — стан продукту

**Актуально 01.12.2026:** Stable/Latest = **10.26-r4**; у `main` інтегровано **10.26-r10**; Current Test `v10.26-r10` опублікований як prerelease з 8 canonical assets, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`; publisher #46639423269 SUCCESS.

## Версії

- **Stable / Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)
- Stable exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- Stable assets: 8 canonical assets; prerelease=false; GitHub Latest
- **Current Test:** [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), exact product target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- **Publisher:** #46639423269 — SUCCESS; guarded trigger merge `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`
- Published Current Test: **v10.26-r10**, prerelease=true, 8 canonical assets
- Previous Stable / rollback: [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)

## Поточний функціональний стан

### Архітектура — 10.26-r10
- Issue #290: перший behavior-preserving extraction;
- `main.py`: 15 738 → 15 617 рядків;
- `src/taxo/waybill_odometer.py` тепер володіє odometer/route-distance parsing, forecast/display, warnings та save/read показників шляхівки;
- старі `main.<function>` лишаються доступні через import/re-export;
- новий модуль не залежить від Tk або `main`;
- regression guard фіксує post-extraction no-growth budget;
- schema, plan/fact, user files, backup semantics і Stable не змінено;
- Issue #289 закритий completed після fresh post-r9 inventory.


### Єдиний каталог документів — 10.26-r9
- СТОІР отримав окремий source-owned файловий домен для документів уже записаного факту ТО/ремонту;
- bytes: `Data/STOIRDocuments`; metadata: існуюча основна БД, таблиця `vehicle_maintenance_documents`; stable ID: `vehicle_maintenance_documents.id`;
- підтримуються акт ТО/ремонту, протокол/висновок, рахунок/накладна, фото робіт/стану та інший документ СТОІР;
- оригінал користувача не переноситься й не видаляється; Taxo зберігає керовану копію з size/SHA-256 та перевіркою межі сховища;
- єдиний каталог додає лише read-only source `stoir_document`; «Відкрити вибране» відкриває перевірений файл, «Перейти до джерела» — exact ТЗ + exact факт ТО/ремонту;
- `stoir_document:<id>` підтримується у «Моїх папках» без дублювання bytes;
- full workspace backup/restore включає STOIR documents і перевіряє їхню цілісність;
- generated `Output` — шляхові листи, бланки підтвердження діяльності, звіти, відомості, графіки та інші PDF/DOCX — не індексуються як окреме джерело лише через факт формування;
- заявки на несправність/ремонтні заявки ще не мають attachment workflow і не змішані з цим slice;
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

## Локалізація
- UI Taxo — український;
- runtime language switch/i18n — відсутній;
- Windows installer — українська + English;
- public README — UA/EN/DE/ES/FR/KO/JA.

## Дані й резерв
GitHub — канонічне джерело коду/releases/checksums. Робочі дані підприємства не входять у release. Google Drive у процесі розробки використовується як незалежний резерв документації/recovery, а не коду.

## Далі
Issue #289 лишається відкритим після r8. Наступний slice обирається тільки після нового inventory реальних file-bearing доменів: physical bytes, metadata owner, stable ID, відсутність дублювання через Paper/Vault, exact source navigation і backup/restore. Generated/export `Output` не є кандидатом сам по собі. До повного recovery-closeout r8 нову ревізію не починати.

[Release index](releases/RELEASE_INDEX.md) · [Release notes r8](releases/RELEASE_NOTES_v10.26-r8.md) · [Release notes r7](releases/RELEASE_NOTES_v10.26-r7.md) · [Release notes r6](releases/RELEASE_NOTES_v10.26-r6.md) · [User manual](guides/USER_MANUAL.md) · [Stable audit r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)
