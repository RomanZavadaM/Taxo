# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = 10.26-r4; Current Test = v10.26-r9 (prerelease=true, 8 canonical assets, exact target `c2e3b26c0c7a172ce697886930f8a5135eebe722`).**

## Підтверджена база

- **Stable/Latest:** [v10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact immutable product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), exact immutable product/tag target `c2e3b26c0c7a172ce697886930f8a5135eebe722`, prerelease=true, 8 canonical assets.
- Product PR #752 merged as exact product source `c2e3b26c0c7a172ce697886930f8a5135eebe722`.
- Guarded publisher PR #753 merged as `90c62e29f1adbe30a6d9ebcab0c07c66110e2c5c`; publisher #46610755341 — SUCCESS.
- Exact-source r9 checks: START #46608734785 — **1831/1831 PASS**; Windows #46608734640 — SUCCESS; Win7 #46608734649 — SUCCESS; macOS Intel/ARM #46608734653 — SUCCESS; Defender/integrity PASS.
- Release markers: `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r9`.
- Issue #289 remains OPEN.

## Що завершено у 10.26-r9

Fresh inventory після закритого r8 підтвердив: залишковий реальний file-bearing gap — **заявки СТОІР на несправність / ремонт**. Stable owner вже існував як `vehicle_repair_requests.id`, але до r9 заявка не мала власного attachment workflow.

r9 додає реальні файли до exact заявки:

- фото несправності / пошкодження;
- акт / дефектну відомість;
- діагностику / висновок;
- кошторис / рахунок;
- інший документ заявки.

Ownership:
- bytes: `Data/STOIRDocuments/request_<request_id>/...`;
- metadata owner: existing main DB / `vehicle_repair_request_documents`;
- stable document ID: `vehicle_repair_request_documents.id`;
- exact owner: `vehicle_repair_requests.id + vehicle_id`;
- original user file is copied into managed workspace; original is not moved/deleted;
- size/SHA-256, content and managed-path integrity are checked fail-closed.

Unified catalog:
- one new read-only source `stoir_request_document`;
- «Відкрити вибране» opens existing verified file;
- «Перейти до джерела» opens exact vehicle + exact repair request;
- «Мої папки» keep only `stoir_request_document:<id>`;
- normal workspace backup/restore includes and validates request documents.

## Модульність

Owner rule is now explicit in this slice: **new business code does not grow monolithic `main.py`**.

- `main.py` changed only APP_VERSION.
- request file domain: `stoir_request_documents.py`;
- STOIR document dialogs: `stoir_documents_ui.py`;
- feature hookup: `v1026_r9_stoir_request_documents.py`;
- the old event-document dialog was moved out of `vehicle_maintenance_ui.py`, so that file became smaller instead of larger.
- strict UI safeguard records only this exact approved action move and still fails on any other lost action.

## Незмінні межі

- completed maintenance-event docs remain r8 source `stoir_document`;
- OTK remains `vehicle_document`;
- returned/signed paper scans remain DocumentVault;
- tachograph scans remain `tachograph_scan`;
- generated `Output` forms (waybills, activity attestations, reports, schedules, exports) are **not** source families merely because files exist;
- no second physical document DB;
- OCR/AI: **ANALYZE → PROPOSE → REVIEW → explicit APPLY**;
- Stable/Latest must not change without direct owner instruction.

## Recovery r9 — CLOSED / COMPLETE

- Public multilingual docs/recovery PR #754 merged as `3994cd67ee0873795f2a09b3f126fde0c66517dd`.
- Private `profile/taxo` recovery anchor: `1a7fadf2dd9f1122df63a9f13f50d45573b12d36`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r9_TEST`, folder `1rwnov_ZiQ0j-1eE-EHmHMZKgKdAVC4Ej`.
- Drive contains exactly 10 standard recovery documents; first full 10/10 read-back succeeded.
- Version-bearing Drive copies confirm Current Test r9 exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`, publisher #46610755341 and Stable/Latest r4. `START_HERE.md` is intentionally version-neutral.
- GitHub remains canonical; Drive is docs/recovery mirror only.
- Recovery stop-rule is satisfied after this final public status-marker merge and the second Drive refresh/read-back.
- No 10.26-r10 product work has been started.

## Одна наступна дія

Finish public docs → private profile → new Drive checkpoint with exactly 10 standard recovery documents → full read-back → final public/private recovery closeout.
