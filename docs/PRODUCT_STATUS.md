# Taxo — стан продукту

**Актуально 30.11.2026:** Stable/Latest = **10.26-r4**; у `main` інтегровано **10.26-r6**; Current Test `v10.26-r6` опублікований як prerelease з 8 canonical assets, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`; publisher #46443441180 SUCCESS.

## Версії

- **Stable / Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)
- Stable exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- Stable assets: 8 canonical assets; prerelease=false; GitHub Latest
- **Current Test:** [v10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), exact product target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`
- **Publisher:** #46443441180 — SUCCESS; guarded trigger merge `64ac63f56bf8e4986019d5265bf9600c6cc326cd`
- Published Current Test: **v10.26-r6**, prerelease=true, 8 canonical assets
- Previous Stable / rollback: [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)

## Поточний функціональний стан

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
Картки ТЗ, пробіг, документи, Taxo-owned copies з source/size/SHA-256, архівування без видалення bytes, ТО/ремонти, звіти стану документів.

### Тахограф
Аналогові тахокарти, кандидати розпізнаних інтервалів, ручне підтвердження та протоколи. Автоматичне розпізнавання не підміняє перевірений факт.

## Перевірки

### Stable r4
- exact-source START — 1795/1795 PASS;
- Windows, Win7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + integrity — PASS;
- promotion publisher #46393378846 — SUCCESS.

### r6 Test / exact-source verification
- candidate START #46433311456 — **1808/1808 PASS**;
- final exact-source START #46437287366 — SUCCESS;
- Windows #46437287484 — SUCCESS; Win7 #46437287340 — SUCCESS; macOS #46437287470 — SUCCESS;
- Windows/Win7 Defender/integrity — PASS;
- publisher #46443441180 — SUCCESS.

## Локалізація
- UI Taxo — український;
- runtime language switch/i18n — відсутній;
- Windows installer — українська + English;
- public README — UA/EN/DE/ES/FR/KO/JA.

## Дані й резерв
GitHub — канонічне джерело коду/releases/checksums. Робочі дані підприємства не входять у release. Google Drive у процесі розробки використовується як незалежний резерв документації/recovery, а не коду.

## Далі
Issue #289 продовжується після r6. Наступний slice має додавати наступні наявні доменні документи до єдиного простору без фізичного переносу/дублювання та зберігати AI-схему ANALYZE → PROPOSE → REVIEW без автоматичного APPLY.

[Release index](releases/RELEASE_INDEX.md) · [Release notes r6](releases/RELEASE_NOTES_v10.26-r6.md) · [User manual](guides/USER_MANUAL.md) · [Stable audit r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)
