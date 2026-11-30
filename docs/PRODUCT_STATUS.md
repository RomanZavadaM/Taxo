# Taxo — стан продукту

**Актуально 30.11.2026: Stable/Latest = 10.26-r4; новішого Current Test немає.**

- **Stable / Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)
- exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest
- previous Stable / rollback: [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)

## Прийнятий функціональний стан

### ТЦК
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

## Перевірки Stable
- exact-source START — 1795/1795 PASS;
- Windows, Win7, macOS Intel/ARM — SUCCESS;
- Windows/Win7 Defender + integrity — PASS;
- promotion publisher #46393378846 — SUCCESS.

Порівняння r2→r4 не показало видалених product modules; feature-layer registry зберіг усі попередні runtime layers.

## Локалізація
- UI Taxo — український;
- runtime language switch/i18n — відсутній;
- Windows installer — українська + English;
- public README — UA/EN/DE/ES/FR/KO/JA.

## Дані й резерв
GitHub — канонічне джерело коду/releases/checksums. Робочі дані підприємства не входять у release. Google Drive у процесі розробки використовується як незалежний резерв документації/recovery, а не коду.

## Наступна продуктова лінія
**Unified document storage — Issue #289.** Поточні document stores не переносити й не дублювати фізично; наступний етап має об'єднати їх у спільний індекс/каталог без втрати provenance.

[Release index](releases/RELEASE_INDEX.md) · [User manual](guides/USER_MANUAL.md) · [Stable audit](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)
