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

## Recovery r6 — OPEN
Synchronize public docs → private `profile/taxo` → create/populate a separate exactly-10 Drive r6 TEST checkpoint → first 10/10 → final status marker → refresh changed copies + TAXO_PROFILE → repeated/final 10/10.

## Next product work
No r7 code until r6 recovery is CLOSED / COMPLETE. Then fresh live backlog reconciliation; Issue #164 is the best bounded automated next line, while #556 still needs owner/manual DPI acceptance.
