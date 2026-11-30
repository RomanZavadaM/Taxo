# Stable closeout audit — Taxo 10.26-r4 — 30.11.2026

## Підсумок
Taxo 10.26-r4 прийнята власником і переведена у Stable/Latest без перебудови виданих файлів.

- Release: `v10.26-r4`
- Exact product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- Assets: 8 canonical
- Stable promotion merge: `0ac91fac569faafa41528295ac37495d5074ce8c`
- Publisher: #46393378846 — SUCCESS
- Previous Stable rollback: `v10.26-r2`

## Що перевірено перед Stable

### Функції
Порівняння exact source r2 → r4 не показало видалених product modules у `src/taxo`.
Зміни коду зосереджені на:
- `military_transport_statement.py`;
- `military_transport_statement_ui.py`;
- новому additive TCC feature layer;
- версійній ідентичності.

`feature_layers.py` зберігає всі попередні runtime layers у тому самому порядку та додає TCC layer. Старі модулі не замінені і не виключені.

### Regression / platforms
Exact product source:
- START #46379830771 — 1795/1795 PASS;
- Windows #46379830692 — SUCCESS;
- Win7 #46379830588 — SUCCESS;
- macOS Intel/ARM #46379830600 — SUCCESS;
- Defender/integrity — PASS.

Stable promotion head:
- START #46391783235 — 1795/1795 PASS;
- Windows #46391783290 — SUCCESS;
- macOS #46391783287 — SUCCESS;
- Win7 #46391783220 attempt 1 — лише зовнішній Defender signature-update timeout `0x80072ee2`; attempt 2 — SUCCESS, Defender/integrity PASS.

### ТЦК
Прийнята модель:
- один водій/працівник може бути на кількох ТЗ;
- ТЗ може мати 0/1/кілька ТЦК-працівників;
- ТЗ без працівника не зникає з відомості;
- PDF/XLSX не блокуються через порожнє поле працівника;
- persisted працівник читається на дату відомості;
- operational driver↔vehicle не підставляється мовчки.

### Локалізації
Фактичний стан:
- UI застосунку — український;
- runtime i18n/language switch відсутній;
- Windows installer — українська + English;
- публічні README — UA/EN/DE/ES/FR/KO/JA.

Тому прапори/перекладені README означають переклад документації, а не локалізований UI.

## Документація
Під час closeout виявлено застарілі актуальні довідки, що ще називали Stable 10.24-r3 або 10.26-r2. Вони оновлюються до Stable 10.26-r4. Історичні release notes, старі audit snapshots і WORKLOG не переписуються заднім числом.

## Резервування
GitHub лишається канонічним джерелом коду, history, tests, releases і checksums.
Google Drive використовується тільки як незалежний резерв документації/recovery/private-profile, без дублювання коду та release assets.

## Завершення лінії
Лінія ТЦК 10.26-r1 → r4 вважається закритою після:
1. public docs closeout у main;
2. закриття Issue #710;
3. private profile/development log sync;
4. Google Drive stable docs checkpoint + read-back;
5. фінальної live GitHub звірки.

Наступна продуктова лінія: Issue #289 — unified document storage.
