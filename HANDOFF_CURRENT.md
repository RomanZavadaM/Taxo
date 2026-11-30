# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r5 (prerelease=true, 8 canonical assets, exact target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5), exact product/tag target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`, prerelease=true, 8 assets.
- **Publish proof:** guarded trigger PR #726 merge `f98808499e7ffd7ff00477f19044ad3cedaecb3b`; publisher #46418443473 — SUCCESS.
- **Release markers:** `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r5`.
- **Previous Stable / rollback:** [v10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2), source `5bf46477780f86de5e5ad42276a29bfdee70ed10`.

## Що завершено у 10.26-r5

Перший slice Issue #289 «Єдине сховище документів»:

- загальний каталог read-only індексує **кореспонденцію**, **документи працівників** і **документи ТЗ**;
- source-файли не копіюються, не переносяться, не перейменовуються й не видаляються каталогом;
- власником файла/метаданих лишається вихідний домен;
- stable keys: `correspondence:<id>`, `employee_document:<id>`, `vehicle_document:<id>`;
- працівники й ТЗ зв'язуються за стабільними Taxo ID, а не за ПІБ/назвою;
- vehicle copies перевіряються за наявністю, size і SHA256;
- correspondence attachments відкриваються через штатний integrity-контроль;
- «Мої папки» додають лише logical membership без другої копії bytes;
- backup→restore regression підтверджує повторне читання тих самих доменних даних/файлів після відновлення;
- OCR/AI APPLY, автоматичне злиття дублів і фізичне сортування файлів у r5 не ввімкнені.

## Доказ r5

Candidate `6b35349c4593e648d6ae089c8aacbb0468b701fb`:

- START #46413462984 — **1801/1801 PASS**;
- Windows #46413462909 — SUCCESS; Defender/integrity PASS;
- Windows 7 #46413462953 — SUCCESS; Python 3.8 regression + Defender/integrity PASS;
- macOS Intel/ARM #46413463349 — SUCCESS;
- live UI-gate «Документи → Каталог» 760×470 — PASS у regression.

Після candidate був лише docs commit `9001595f4cf05610ef38652f4e8c1260d44a83fd`; product code не змінювався. PR #725 інтегровано у `main` merge-комітом `61cf2e6f7cbf28fe8673d02825f204b5d388586e`.

## Що не завершено

- Issue #289 не закритий: r5 — лише перший read-only catalog slice;
- r5 не промотований у Stable/Latest; Stable лишається r4;
- recovery/docs closeout завершено: public PR #727 merged as `6ae582d6a2b6b07494d535048baa6b4a7deb2311`; Google Drive checkpoint `28_CURRENT_DOCS_2026-11-30_10.26-r5_TEST`, folder `1205QC3cszZEViV6D9oAatnaQmCOubVWQ`, рівно 10 recovery-документів; read-back PASS.

## Документація і локалізація

- живі README/довідки синхронізовані зі станом r4 Stable + published r5 Test;
- public README translations: UA/EN/DE/ES/FR/KO/JA;
- UI Taxo — український; runtime language switch відсутній;
- Windows installer — українська + English.

## Одна наступна дія

**Recovery/docs + Drive closeout для Test r5 завершено. Наступна продуктова дія — продовжити Issue #289 з наступної фактично вільної ревізії. Stable/Latest r4 не змінювати без прямої команди власника.**
