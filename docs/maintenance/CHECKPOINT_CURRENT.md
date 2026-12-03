# CHECKPOINT_CURRENT — Taxo

**03.12.2026 — Stable/Latest v10.27-r4; Current Test v10.27-r5.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.27-r5` / `5555ec71fd1b08a01b68e0bc66e812448451933d` / 8 assets / prerelease=true.
- r5 product PR #789 → `a1032921903ad47d95474209e4810b6942b3aa9a`; exact PR-head START/Windows/Win7/macOS SUCCESS.
- Release trigger #790 → `d675c836b4286029a6f846bc3fd960ff464d8b05`; publisher #47139184537 SUCCESS.
- markers: stable `10.27-r4`; full `10.27-r5`.

## r5 functional slice
- P-5 filename includes period + employee scope.
- Active-only and all-employees exports cannot silently propose the same filename.
- PDF/XLSX contents, plan/fact, DB/schema/storage/backup unchanged.
- New helper is outside `main.py`.
- Issue #164 remains OPEN for wider UX cleanup.

## Recovery r5 — CLOSED / COMPLETE
- Public docs/recovery foundation: `79d3ee4d921f06892d26e5b99ca3994b6052d4d6`.
- Private profile close anchor: `74ea71c6de3fd15e126aa85b6ec5d318872a7952`.
- Canonical Drive folder: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`.
- Exactly 10 documents; first and repeated full read-back 10/10 PASS.
- Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r5`.

## Next product work
After final mirror verification, fresh backlog reconciliation first. Next revision is **10.27-r6**; do not reuse r5. Keep Issue #290 modularity rules in force.
