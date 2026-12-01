# CHECKPOINT_CURRENT — Taxo

**01.12.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r9 published as prerelease=true, 8 canonical assets, exact target `c2e3b26c0c7a172ce697886930f8a5135eebe722`; publisher #46610755341 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test — r9
- product/tag target: `c2e3b26c0c7a172ce697886930f8a5135eebe722`
- product PR #752; trigger PR #753 merge `90c62e29f1adbe30a6d9ebcab0c07c66110e2c5c`
- publisher #46610755341 SUCCESS
- START #46608734785 — 1831/1831 PASS
- Windows #46608734640 — SUCCESS
- Win7 #46608734649 — SUCCESS
- macOS Intel/ARM #46608734653 — SUCCESS
- Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r9

## r9 scope
- real files attached to exact STOIR repair/defect requests
- stable owner: `vehicle_repair_requests.id + vehicle_id`
- stable file ID: `vehicle_repair_request_documents.id`
- bytes: `Data/STOIRDocuments/request_<request_id>/...`
- read-only catalog source: `stoir_request_document`
- exact source navigation and logical My Folders membership
- workspace backup/restore includes and verifies request documents
- generated Output remains excluded from source discovery

## Modularity
- `main.py`: version only
- new persistence: `stoir_request_documents.py`
- document dialogs: `stoir_documents_ui.py`
- separate r9 feature layer
- large maintenance UI was reduced, not expanded
- strict UI surface gate explicitly validates the approved module move

## Stable r4 acceptance retained
Flexible TCC many-to-many remains unchanged; vehicle may have zero TCC people and still remain/export in the statement; operational driver assignment remains separate.

## Recovery closeout — CLOSED / COMPLETE
- public multilingual docs/recovery PR #754 merged as `3994cd67ee0873795f2a09b3f126fde0c66517dd`;
- private `profile/taxo` recovery anchor: `1a7fadf2dd9f1122df63a9f13f50d45573b12d36`;
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r9_TEST` / `1rwnov_ZiQ0j-1eE-EHmHMZKgKdAVC4Ej`;
- folder count: exactly 10 standard recovery documents;
- first full read-back: PASS for all 10; version-bearing copies confirm r9 exact source, publisher #46610755341 and Stable r4; START_HERE is version-neutral by design;
- GitHub remains canonical; Drive is docs/recovery backup only;
- no r10 product work has been started.

## Next
Finish public docs → private profile → Drive checkpoint/read-back → final CLOSED/COMPLETE marker. No r10 before that.
