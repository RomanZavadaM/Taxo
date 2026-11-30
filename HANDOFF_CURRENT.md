# HANDOFF_CURRENT — Taxo

**30.11.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r8 (prerelease=true, 8 canonical assets, exact target `a4e135f5a620b131d981649090dd31f7da731103`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), exact immutable product/tag target `a4e135f5a620b131d981649090dd31f7da731103`, prerelease=true, 8 canonical assets.
- **Product PR #748:** merged as exact product source `a4e135f5a620b131d981649090dd31f7da731103`.
- **Publish proof:** guarded trigger PR #749 merge `2d4014b699c16da8505736f9292b079cfb35d955`; publisher #46495365505 — SUCCESS.
- **Exact-source r8 checks:** START #46493101879 — 1823/1823 PASS; Windows #46493100956; Win7 #46493100866; macOS Intel/ARM #46493101025 — SUCCESS; Defender/integrity PASS.
- **Release markers:** `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r8`.
- Issue #289 remains OPEN.

## Що завершено у 10.26-r8

Fresh inventory перед кодом довів, що після r7 не лишалося вже існуючого непредставленого source-owned file-bearing домену. Тому generated/export `Output` не індексується, а вільний текст `document_ref` не видається за файл.

Обрано один slice: **реальні файли, які користувач додає до вже записаного факту ТО/ремонту у СТОІР**.

- bytes: `Data/STOIRDocuments/event_<event_id>/...`;
- metadata owner: наявна основна БД, таблиця `vehicle_maintenance_documents`;
- stable document ID: `vehicle_maintenance_documents.id`;
- exact business owner: `vehicle_maintenance_events.id` + `vehicle_id`;
- типи: акт ТО/ремонту, протокол/висновок, рахунок/накладна, фото робіт/стану, інший документ СТОІР;
- початковий файл користувача копіюється в Taxo-owned workspace storage, але не переноситься і не видаляється;
- size/SHA-256, content type, managed-path і symlink boundary перевіряються fail-closed;
- catalog source `stoir_document` є read-only;
- «Відкрити вибране» відкриває перевірений existing file;
- «Перейти до джерела» відкриває exact ТЗ + exact факт ТО/ремонту;
- «Мої папки» зберігають logical key `stoir_document:<id>`;
- full workspace backup/restore включає й перевіряє STOIR files + metadata.

## Що навмисно не включено

- заявки на несправність/repair requests ще не мають attachment workflow;
- протокол ОТК уже належить `vehicle_document` і не дублюється;
- returned/signed paper scans уже належать DocumentVault;
- tachograph scans лишаються r7 source `tachograph_scan`;
- шляхові листи, бланки підтвердження діяльності, звіти, відомості, графіки й інші generated `Output` PDF/DOCX не є окремим source лише через факт формування.

## Незмінні правила

- Не створювати другу фізичну базу документів.
- Не копіювати/переносити/перейменовувати/видаляти source-файли через catalog.
- Зберігати stable Taxo ID, domain ownership, integrity, logical «Мої папки» та штатний backup/restore.
- OCR/AI: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**.
- Automatic APPLY, automatic duplicate merge і physical re-sort не дозволені.
- Stable/Latest не змінювати без прямої команди власника.

## Recovery r8 — CLOSED / COMPLETE

- Public multilingual docs/recovery PR #750 merged as `98b30343bde92a8fc282b2c4bcc44a2c3b60ca3d`.
- Private `profile/taxo` final recovery anchor: `5b6e2a9f995f25476a3cb4ea0f254c56e74868ee`.
- Drive checkpoint: `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST`, folder `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1`.
- Drive contains exactly 10 standard recovery documents; full read-back of all 10 succeeded after the public docs merge.
- Version-bearing Drive copies confirm Current Test r8 exact source `a4e135f5a620b131d981649090dd31f7da731103`, publisher #46495365505 and Stable/Latest r4. `START_HERE.md` is intentionally version-neutral.
- GitHub remains canonical; Drive is docs/recovery mirror only.
- Recovery stop-rule is satisfied. No 10.26-r9 work was started.

## Одна наступна дія

**У новому чаті зробити fresh live reconciliation і продовжити Issue #289 лише з нового inventory реальних file-bearing доменів. Generated `Output` форми не вважати source-документами лише через наявність PDF/DOCX. Stable/Latest r4 не змінювати без прямої команди власника.**
