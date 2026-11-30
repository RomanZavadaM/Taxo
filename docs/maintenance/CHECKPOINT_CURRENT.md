# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r4; новішого Current Test немає.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest
- promotion merge `0ac91fac569faafa41528295ac37495d5074ce8c`
- publisher #46393378846 — SUCCESS

## Verification
- exact product START #46379830771 — **1795/1795 PASS**
- Windows #46379830692 — SUCCESS
- Win7 #46379830588 — SUCCESS
- macOS #46379830600 — SUCCESS
- Defender/integrity — PASS
- promotion PR #722: START #46391783235 — 1795/1795; Windows #46391783290, macOS #46391783287 — SUCCESS; Win7 #46391783220 attempt 2 — SUCCESS, Defender/integrity PASS

## Acceptance
Власник 30.11.2026 підтвердив «вроді працює» і прямо наказав перевести r4 у Stable.

Прийнято:
- один водій → кілька автобусів;
- автобус без водія → допустимий і лишається у відомості/PDF/XLSX;
- автобус із водієм → явне ТЦК-закріплення зберігається на дату відомості;
- робоча пара водій↔ТЗ не підміняється.

## Localization
UI застосунку — український; installer — UA/EN; перекладені README — UA/EN/DE/ES/FR/KO/JA.

## Closeout
- Issue #710 — CLOSED / completed.
- Public docs/recovery #723 merged as `df3a97b6b4ed5bc6ee36875d15b420bf2de5b467`; final checks all green.
- Private profile/log synchronized.
- Stable Drive docs checkpoint: `27_STABLE_DOCS_2026-11-30_10.26-r4`, folder `1FH1Aq8PUVplrnHW6foTosRoIteS_43Bi`, 10 documents, read-back PASS.
- Taxo 10.3 immutable rollback anchor preserved.

## Next
Stable r4 closeout complete. Next product line — unified document storage (Issue #289), after fresh live recovery and revision-number check.
