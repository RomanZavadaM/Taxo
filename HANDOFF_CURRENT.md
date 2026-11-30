# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r7 (prerelease=true, 8 canonical assets, exact target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), exact product/tag target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, prerelease=true, 8 canonical assets.
- **Publish proof:** guarded trigger PR #741 merge `a09916b021db42463a7ed03382cbf2db299533ef`; publisher #46474095549 — SUCCESS.
- **Exact-source r7 checks:** START #46471877930; Windows #46471878052; Win7 #46471878583; macOS Intel/ARM #46471878116 — SUCCESS; Defender/integrity PASS.
- **Release markers:** `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r7`.
- **Previous Stable / rollback:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), source `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Issue #289 remains OPEN.

## Що завершено у 10.26-r7

Перед кодом виконано inventory file/document-bearing доменів. В r7 підключено **тільки тахографічні скани** як один цілісний третій slice Issue #289:

- bytes живуть у `Data/TachographScans`;
- metadata owner — тахографічна БД `Data/tachograph_test.sqlite3`, таблиця `discs`;
- stable identity — `discs.id`; logical catalog key — `tachograph_scan:<id>`;
- adapter читає source read-only, не копіює/не переносить/не перейменовує/не видаляє bytes;
- каталог перевіряє, що `source_path` лишається у керованому дереві, і read-only показує поточні size/SHA256;
- **«Відкрити вибране»** відкриває existing scan;
- **«Перейти до джерела»** відкриває вкладку «Тахограф» і фокусує exact `discs.id`;
- source navigation не запускає legacy auto-recognition і не змінює intervals/status;
- «Мої папки» зберігають лише logical membership `tachograph_scan:<id>`;
- backup/restore лишився штатним: тахо-БД резервується як раніше; scan bytes входять у full backup за `include_tacho_scans`.

## Inventory: що навмисно не додано

- Інструктажі/інструкції/стажування й prepared template outputs уже представлені через PaperDocuments/DocumentVault — окремий source дублював би документ.
- STOIR має `document_ref`, але не власний managed file tree.
- Tachograph control protocols — DB history, не standalone files.
- Waybill outputs у `Output/Waybills` не підключені: exact persistent file↔row ownership потребує окремого доказу; filename/date guessing заборонене.

## Доказ r7

Product candidate `14a649d33f36f736707943447be67901d33a4672`:
- START #46465249536 — SUCCESS;
- Windows #46465249745 — SUCCESS; Defender/integrity PASS;
- Win7 #46465249592 — SUCCESS; Python 3.8 + Defender/integrity PASS;
- macOS Intel/ARM #46465249965 — SUCCESS.

Product merge PR #739 → `4d7a40c84df103162c4a02bc4fc19c4188dd9fa0`:
- exact-main START #46466571813; Windows #46466571943; Win7 #46466571912; macOS #46466571806 — SUCCESS.

Final immutable release source `b411ba4e982a97fa2892e8b9dfcef7785959cb05` (release-notes PR #740):
- START #46471877930 — SUCCESS;
- Windows #46471878052 — SUCCESS; Defender/integrity PASS;
- Win7 #46471878583 — SUCCESS; Defender/integrity PASS;
- macOS Intel/ARM #46471878116 — SUCCESS;
- publisher #46474095549 — SUCCESS;
- tag target verified = `b411ba4e982a97fa2892e8b9dfcef7785959cb05`; prerelease=true; 8 canonical assets.
- Stable/Latest verified = v10.26-r4.

## Незмінні правила

- Не створювати другу фізичну базу документів.
- Не копіювати/переносити/перейменовувати/видаляти source-файли через catalog.
- Зберігати stable Taxo ID, domain ownership, integrity, logical «Мої папки» та штатний backup/restore.
- OCR/AI: **ANALYZE → PROPOSE → REVIEW** перед явним **APPLY**.
- Automatic APPLY, automatic duplicate merge і physical re-sort не дозволені.
- Stable/Latest не змінювати без прямої команди власника.

## Документація і recovery

- Public README/довідки UA/EN/DE/ES/FR/KO/JA оновлюються до published r7 у поточному docs-closeout.
- UI Taxo — український; runtime language switch відсутній; Windows installer — UA/EN.
- GitHub — canonical для code/releases/docs history.
- Новий Drive r7 docs/recovery checkpoint має бути створений після merge public closeout і перевірений read-back; до цього recovery r7 ще не вважати CLOSED.

## Одна наступна дія

**Завершити public docs closeout → синхронізувати private `profile/taxo` → створити й read-back перевірити r7 Drive checkpoint → зробити фінальний recovery refresh. Після CLOSED наступний product slice Issue #289 починати лише з нового inventory; Stable r4 не змінювати.**
