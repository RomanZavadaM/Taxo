# Taxo — стан продукту

**Актуально 30.11.2026:** Stable/Latest = **10.26-r4**; у `main` інтегровано **10.26-r5**; Current Test `v10.26-r5` опублікований як prerelease з 8 canonical assets, exact target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`; publisher #46418443473 SUCCESS.

## Версії

- **Stable / Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)
- Stable exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- Stable assets: 8 canonical assets; prerelease=false; GitHub Latest
- **Current Test:** [v10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5), exact product target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`
- **Publisher:** #46418443473 — SUCCESS; guarded trigger merge `f98808499e7ffd7ff00477f19044ad3cedaecb3b`
- Published Current Test: **v10.26-r5**, prerelease=true, 8 canonical assets, exact target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`
- Previous Stable / rollback: [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)

## Поточний функціональний стан

### Єдиний каталог документів — 10.26-r5
- загальний каталог read-only індексує `correspondence`, `employee_document`, `vehicle_document`;
- вихідні файли не переносяться й не дублюються;
- stable logical keys: `correspondence:<id>`, `employee_document:<id>`, `vehicle_document:<id>`;
- однакові ПІБ/назви/дати не є підставою для злиття записів;
- працівники й ТЗ фільтруються за стабільними Taxo ID;
- контрольовані vehicle copies перевіряються за size/SHA256;
- correspondence attachments відкриваються через штатну integrity-перевірку;
- «Мої папки» зберігають logical membership без копіювання bytes;
- backup/restore використовує наявні доменні сховища без паралельної системи;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне сортування файлів у r5 не ввімкнені.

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
Картки ТЗ, пробіг, документи, Taxo-owned copies з source/size/SHA-256, архівування без видалення bytes, ТО/ремонти, звіти стану документів.

### Тахограф
Аналогові тахокарти, кандидати розпізнаних інтервалів, ручне підтвердження та протоколи. Автоматичне розпізнавання не підміняє перевірений факт.

## Перевірки

### Stable r4
- exact-source START — 1795/1795 PASS;
- Windows, Win7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + integrity — PASS;
- promotion publisher #46393378846 — SUCCESS.

### r5 Test / exact-main verification
- candidate START #46413462984 — **1801/1801 PASS**;
- exact-main START #46415744015 — SUCCESS;
- Windows #46415744040 — SUCCESS; Win7 #46415744087 — SUCCESS; macOS #46415744133 — SUCCESS;
- Defender/integrity — PASS;
- publisher #46418443473 — SUCCESS.

## Локалізація
- UI Taxo — український;
- runtime language switch/i18n — відсутній;
- Windows installer — українська + English;
- public README — UA/EN/DE/ES/FR/KO/JA.

## Дані й резерв
GitHub — канонічне джерело коду/releases/checksums. Робочі дані підприємства не входять у release. Google Drive у процесі розробки використовується як незалежний резерв документації/recovery, а не коду.

## Далі
Issue #289 продовжується після r5. Наступні кроки не повинні фізично переносити або дублювати вже керовані документи без окремої міграційної задачі й явного приймання.

[Release index](releases/RELEASE_INDEX.md) · [Release notes r5](releases/RELEASE_NOTES_v10.26-r5.md) · [User manual](guides/USER_MANUAL.md) · [Stable audit r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)
