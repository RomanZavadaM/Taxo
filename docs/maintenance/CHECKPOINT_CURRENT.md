# CHECKPOINT_CURRENT — Taxo

**01.12.2026 — Stable/Latest v10.27-r1, 8 assets, exact source `2aed24532792c5c94a6a235ab69961891f1e30da`; окремого новішого Current Test немає.**

## Exact anchors
- Stable: `v10.27-r1` / `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Previous Stable / rollback: `v10.26-r4` / `956f7804a34218f7264561a3c1e07a7965965cf0`.
- START #46646174114 — 1839/1839 PASS.
- Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- markers after promotion: stable `10.27-r1`; full `10.27-r1`.

## Architecture r1
- Issue #290 OPEN.
- `waybill_date_range_label` + `waybill_time_label` → `src/taxo/waybill_datetime.py`.
- compatibility re-export preserved.
- `main.py` 15 617 → **15 597**.
- no business/schema/plan-fact/storage/user-data change.
- route schedule parser deferred due shared `time_to_minutes`.

## Recovery r1 — CLOSED / COMPLETE
- Public multilingual docs/recovery PR #763 merged as `363b9a8aecd79494715f095e65d74f4ac845b5f5`.
- Private profile/history anchor: `8099b7bf5743486425122e584a6315672bf93cf9`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.27-r1_TEST` / `1FdndgPnBIw_iVXYxJo723HLEWT1RWLmb`.
- Exactly 10 standard recovery documents.
- First full 10/10 read-back: **PASS**. All files readable; version-bearing copies confirm r1 exact source `2aed24532792c5c94a6a235ab69961891f1e30da`, publisher #46648148140 and Stable/Latest r4; START_HERE is version-neutral.
- After this status-marker merges, refresh changed public recovery docs in the same Drive folder and repeat the full 10/10 read-back.
- Next free code revision after Stable closeout and final mirror verification: **10.27-r2**. Previous Stable `v10.26-r4` remains rollback.


## Stable promotion proof — 01.12.2026
- PR #765 merge: `0f08c573dbc8f03848573f6bd8e518304c6a33b2`.
- Publisher #46683654237: SUCCESS.
- Live GitHub: `v10.27-r1` = Latest, prerelease=false, draft=false, 8 unchanged canonical assets, tag target `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Promotion-branch CI: START #46680971367; Windows #46680971292; Win7 #46680971386; macOS #46680971237 — SUCCESS; Defender/integrity PASS.
- Public multilingual README/docs synchronized.
- New Stable Drive checkpoint: `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs`.
- Closeout **CLOSED / COMPLETE**: private anchor `1fa72d8b952b1f6b7b2276fe048704b4e3092bd9`; Drive folder `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs` contains exactly 10 standard documents; first full 10/10 read-back PASS.
- After this final public marker merges, refresh changed recovery copies + TAXO_PROFILE in the same folder and repeat 10/10 as mirror verification.
