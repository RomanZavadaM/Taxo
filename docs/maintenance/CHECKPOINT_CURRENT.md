# CHECKPOINT_CURRENT — Taxo

**03.12.2026 — Stable/Latest v10.27-r4; Current Test v10.27-r6.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.27-r6` / `5bf5b40001dc24d09600c4b0af9085038494cc64` / 8 assets / prerelease=true.
- r6 product PR #793 → `92d6c7fa575ca40d771bb85f636ec21d7df530a1`; exact head START **1888/1888 PASS**, Windows/Win7/macOS SUCCESS.
- Release trigger #794 → `270fd2069c00868edba0147bc707e279cb1ff034`; publisher #47151689394 SUCCESS.
- markers: stable `10.27-r4`; full `10.27-r6`.

## r6 functional slice
- «Учасники / ТЗ» picker hint dynamically wraps to real container width.
- edit-dialog identity dynamically wraps to real container width.
- live regression: 760×520 picker, 520×240 edit dialog, main action buttons visible/in-bounds.
- DB/schema/business/storage/official forms unchanged.
- Issue #556 remains OPEN for broader/manual DPI/navigation acceptance.

## Previous recovery r5 — CLOSED / COMPLETE
- Drive: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`; exactly 10 documents; final mirror 10/10 PASS.

## Recovery r6 — CLOSED / COMPLETE
- Public docs/recovery foundation: `ebe12b1cae342221bf5c73feef5e42e86f5759e6`.
- Private recovery anchor: `2a8584a287a7526ccb5630e32356e935442a1a66`.
- Canonical Drive folder: `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO`.
- Exactly 10 documents; first and repeated full read-back 10/10 PASS.
- Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r6`.

## Next product work
After final mirror verification, fresh live backlog reconciliation first. Next revision is **10.27-r7**; do not reuse r6. Issue #556 remains open for owner/manual DPI acceptance; Issue #164 remains a bounded automated UX line. Keep Issue #290 modularity rules in force.
