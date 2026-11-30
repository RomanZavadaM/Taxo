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

## Recovery r8 — OPEN

- Private `profile/taxo` synchronized through `d66379b965371a3911d07c8614fbcdb3f873ac0f`.
- Drive folder створено: `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST`, ID `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1`.
- Public multilingual README/help/storage/release docs підготовлені в recovery branch.
- **Drive folder ще не вважати готовим:** 10 recovery docs та final read-back мають бути виконані після merge поточної docs/recovery хвилі.
- GitHub лишається canonical; Drive — docs/recovery mirror only.
- **Recovery r8 НЕ CLOSED. Stop-rule: не починати 10.26-r9.**

## Одна наступна дія

**Завершити public docs/recovery merge → заповнити Drive checkpoint рівно 10 recovery-документами → зробити повний read-back → фінально позначити recovery r8 CLOSED/COMPLETE у public/private state.**
