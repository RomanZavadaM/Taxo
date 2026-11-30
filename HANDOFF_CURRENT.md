# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r6 (prerelease=true, 8 canonical assets, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), exact product/tag target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`, prerelease=true, 8 assets.
- **Publish proof:** guarded trigger PR #735 merge `64ac63f56bf8e4986019d5265bf9600c6cc326cd`; publisher #46443441180 — SUCCESS.
- **Exact-source r6 checks:** START #46437287366; Windows #46437287484; Win7 #46437287340; macOS Intel/ARM #46437287470 — SUCCESS; Defender/integrity PASS.
- **Release markers:** `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r6`.
- **Previous Stable / rollback:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), source `5bf46477780f86de5e5ad42276a29bfdee70ed10`.

## Що завершено у 10.26-r6

Issue #289 «Єдине сховище документів» продовжено другим логічним етапом:

- r5 read-only каталог кореспонденції, документів працівників і ТЗ збережено без фізичного дублювання;
- додано окрему дію **«Перейти до джерела»**;
- кореспонденція відкривається на конкретному листі за stable Taxo ID;
- документ працівника відкривається на конкретному записі реєстру, включно з архівним;
- документ ТЗ відкривається у картці потрібного ТЗ з виділеним конкретним документом;
- **«Відкрити вибране»** лишається дією для перевіреного файла, а **«Перейти до джерела»** — для вихідного запису;
- source-файли не копіюються, не переносяться, не перейменовуються й не видаляються каталогом;
- vehicle size/SHA256, correspondence integrity, «Мої папки» і доменний backup/restore збережені;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне пересортування файлів у r6 не ввімкнені;
- модель ТЦК Stable r4 не змінювалася.

## Доказ r6

Product candidate `b42c3049b354e82ed358c2de448e287e2c54ddd0`:
- START #46433311456 — **1808/1808 PASS**;
- Windows #46433311809 — SUCCESS; Defender/integrity PASS;
- Win7 #46433311619 — SUCCESS; Python 3.8 + Defender/integrity PASS;
- macOS Intel/ARM #46433311987 — SUCCESS.

Final immutable source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`:
- START #46437287366 — SUCCESS;
- Windows #46437287484 — SUCCESS; Defender/integrity PASS;
- Win7 #46437287340 — SUCCESS; Defender/integrity PASS;
- macOS Intel/ARM #46437287470 — SUCCESS;
- publisher #46443441180 — SUCCESS.

## Що не завершено

- Issue #289 лишається OPEN: r6 закриває навігацію до трьох уже підключених доменних джерел, але не весь майбутній єдиний простір документів.
- Наступний product slice має визначити й підключити наступні наявні доменні документи без створення другої фізичної бази.
- AI/OCR лишається тільки майбутньою схемою ANALYZE → PROPOSE → REVIEW; APPLY і фізичне переміщення автоматично не дозволені.
- Stable/Latest не змінювати без прямої команди власника.

## Документація і локалізація

- живі README/довідки синхронізовано зі станом r4 Stable + published r6 Test;
- public README translations: UA/EN/DE/ES/FR/KO/JA;
- UI Taxo — український; runtime language switch відсутній;
- Windows installer — українська + English.

## Recovery / backup r6

- Public multilingual docs/recovery PR #736 merged as `7adae5bf7ac96d70e807e4fa842bb1086a434aea`; head `715a0c0a0a46baa4fd0fa69ad8fdcf97dc94b697` — 1808/1808 PASS, Windows/Win7/macOS SUCCESS, Defender/integrity PASS.
- Private `profile/taxo`: r6 state commit `4f3d5f16f89940df73278432122e3a78fd93731c`; Drive verification commit `6371cbbcd5b529beb39ebfb428752fefd0613a1b`.
- Private development log: r6 release entry `b1b1416e0e810615c13be9d82cc49fd8765c2fa7`; Drive verification `e87b4b054f5e7a890be41d98ba0bdc85235ba243`.
- Google Drive checkpoint `29_CURRENT_DOCS_2026-11-30_10.26-r6_TEST`, folder `1gJP3zYcQ_xsXZbqJu0pROn6T3GyV6Cml`, contains exactly 10 recovery documents.
- Drive read-back of README/HANDOFF/PROJECT_STATE/TAXO_PROFILE confirms r6, exact source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`, publisher #46443441180 and Stable/Latest r4. A transient first Google Docs 429 was retried and was not counted as PASS.
- Obsolete parallel release-trigger PR #733 closed without merge; issued r6 release remains #735 / publisher #46443441180.
- Final recovery refresh PR #737 merged as `ad6fcb25a4d6114fd94f3d06c268835dadcbf2c2`; docs-only validation #46447362458 SUCCESS.
- After #737 merge, HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG were refreshed in the same Drive checkpoint and read back successfully; no stale pending-recovery marker remains in those refreshed copies.
- GitHub remains canonical; Drive is documentation/recovery backup only.
- **10.26-r6 recovery is closed.**

## Одна наступна дія

**У новому чаті виконати fresh live GitHub reconciliation, перевірити наступну фактично вільну ревізію й продовжити Issue #289 наступним логічним slice єдиного каталогу. Stable/Latest r4 не змінювати без прямої команди власника.**
