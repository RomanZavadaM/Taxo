# HANDOFF_CURRENT — Taxo

01.12.2026: власник затвердив переведення v10.27-r1 у Stable/Latest. Операція promotion розпочата, результат до live read-back НЕ підтверджений.

- Попередній Stable v10.26-r4; exact source 956f7804a34218f7264561a3c1e07a7965965cf0.
- Ціль v10.27-r1; exact source 2aed24532792c5c94a6a235ab69961891f1e30da; 8 existing assets, START 1839/1839 PASS; Windows/Win7/macOS SUCCESS, Defender/integrity PASS.
- Використати існуючий publish-current workflow через stable-current; не перепаковувати, не пересувати tag.
- Наступна дія: звірити live release/latest, SHA і 8 asset IDs/digests, потім README/документацію, private profile та Drive; не починати r2 до closeout.

## Попередній checkpoint (історія)
# HANDOFF_CURRENT — Taxo

**01.12.2026 — Stable/Latest = 10.26-r4; Current Test = v10.27-r1 (prerelease=true, 8 canonical assets, exact target `2aed24532792c5c94a6a235ab69961891f1e30da`).**

## Підтверджена база
- Stable/Latest: `v10.26-r4`, exact source `956f7804a34218f7264561a3c1e07a7965965cf0`; Stable не рухався.
- Current Test: `v10.27-r1`, exact immutable product source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 assets.
- PR #761 — product; PR #762 — guarded trigger; publisher #46648148140 SUCCESS.
- Exact-source: START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.27-r1`.
- Issue #289 CLOSED; Issue #290 OPEN.

## 10.27-r1
- `waybill_date_range_label` + `waybill_time_label` → `src/taxo/waybill_datetime.py`.
- Compatibility `main.<function>` збережена через import/re-export.
- `main.py`: **15 617 → 15 597**.
- no Tk/`main` dependency; regression locks ownership і no-growth `15597`.
- no new business logic; no schema/plan-fact/storage/user-data change.
- route schedule parser deferred because of shared `time_to_minutes` dependency.

## Recovery r1 — CLOSED / COMPLETE

- Public multilingual docs/recovery PR #763 merged as `363b9a8aecd79494715f095e65d74f4ac845b5f5`.
- Private profile/history anchor: `8099b7bf5743486425122e584a6315672bf93cf9`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.27-r1_TEST` / `1FdndgPnBIw_iVXYxJo723HLEWT1RWLmb`.
- Folder contains exactly **10** standard recovery documents.
- First full 10/10 read-back: **PASS**; all files readable, version-bearing copies confirm Current Test r1 exact source `2aed24532792c5c94a6a235ab69961891f1e30da`, publisher #46648148140 and Stable/Latest r4; `START_HERE.md` is version-neutral by design.
- This final public status-marker does not alter product/tag/assets or Stable.
- After merge, the changed recovery docs are refreshed in the same Drive folder and a second 10/10 read-back closes the mirror verification.
- No 10.27-r2 product work started during closeout.


