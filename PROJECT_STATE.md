# PROJECT_STATE — Taxo

**Підтверджено 30.11.2026: Stable/Latest = 10.26-r4; новішого Current Test немає.**

## Поточний Stable
- **v10.26-r4**
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false
- GitHub Latest
- previous Stable/rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Прийнята ТЦК-модель
- employee↔vehicle для ТЦК — many-to-many;
- один працівник може бути на кількох ТЗ на ту саму дату/період;
- одне ТЗ може мати 0/1/кілька ТЦК-працівників;
- ТЗ без працівника лишається у відомості та експортується з порожнім полем;
- відсутність працівника не є validation error;
- operational driver↔vehicle лишається окремим;
- overlap guard діє для тієї самої пари employee + vehicle.

## Доказ
- exact-source START #46379830771 — 1795/1795 PASS;
- Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS;
- Windows/Win7 Defender + post-scan integrity PASS;
- promotion PR #722 head `9e0523fcaea85bbc2adf389f72f158db7d00c534`: START 1795/1795; Windows/macOS SUCCESS; Win7 attempt 2 SUCCESS після зовнішнього Defender update timeout `0x80072ee2`;
- promotion merge `0ac91fac569faafa41528295ac37495d5074ce8c`;
- publisher #46393378846 SUCCESS;
- release target лишився `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 assets.

## Аудит цілісності
- r2→r4 не видалив product modules;
- feature-layer registry зберіг усі попередні runtime layers;
- зміни product code між r2 і r4 зосереджені на ТЦК-відомості/UI та додатковому TCC layer;
- історичні release notes/WORKLOG не переписуються заднім числом.

## Мови
- UI Taxo: українська;
- installer: українська + English;
- public README/docs summary: UA/EN/DE/ES/FR/KO/JA.
Перекладені README не означають локалізований UI.

## Historical immutable rollback anchors
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`. This remains a regression/compatibility anchor and does not change current Stable/Latest 10.26-r4.

## Stable closeout
- Public docs/recovery PR #723 merged as `df3a97b6b4ed5bc6ee36875d15b420bf2de5b467`.
- Issue #710 — CLOSED / completed.
- Private `profile/taxo` + development log synchronized.
- Google Drive Stable checkpoint `27_STABLE_DOCS_2026-11-30_10.26-r4`, folder `1FH1Aq8PUVplrnHW6foTosRoIteS_43Bi`, exactly 10 recovery documents, read-back PASS.
- Historical immutable Taxo 10.3 rollback anchor preserved.

## Next
Stable 10.26-r4 closeout complete. Next product line: Issue #289 — unified document storage. Before code, repeat live recovery and verify the next free revision number.
