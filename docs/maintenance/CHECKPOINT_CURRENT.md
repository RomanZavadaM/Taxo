# CHECKPOINT_CURRENT — Taxo

**03.12.2026 — Stable/Latest v10.27-r1; Current Test v10.27-r4.**

## Exact anchors
- Stable: `v10.27-r1` / `2aed24532792c5c94a6a235ab69961891f1e30da` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 canonical assets / prerelease=true / draft=false.
- START #47072541871 — **1876/1876 PASS**.
- Windows #47072541751; Win7 #47072542166; macOS Intel/ARM #47072541783 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity — PASS.
- Publisher #47074674630 — SUCCESS.
- markers: stable `10.27-r1`; full `10.27-r4`.

## r4 functional slice
- Active order is re-checked immediately before saving participant/vehicle role or note.
- A stale edit dialog cannot modify the previously active order after the register selection changes.
- The old row remains unchanged, the dialog stays open and the user is told to reopen editing.
- New visible message is translated in all 8 runtime locales.
- Existing #553 coverage for add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore remains intact.
- No database/schema/plan-fact/storage/frozen-snapshot change.
- Issue #553 remains OPEN for manual owner acceptance.

## Release path
- Product PR #780 → `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Exact-source START/Windows/Win7/macOS matrix passed on that SHA.
- Release-trigger PR #781 → `d32857b2b3fcf044d7a898b815893cac6db098e0` with explicit exact product source.
- Publisher #47074674630 — SUCCESS.
- Live release read-back: `v10.27-r4`, exact target `10ee33ff…`, 8 assets, prerelease=true.
- Stable/Latest remains `v10.27-r1`.

## Recovery r4 — CLOSED / COMPLETE
- Public recovery/docs PR #782 merged as `5c9848e192cfe77f7ac2001ac1a710c3bb332e40`.
- Private recovery anchor: `30afb85b4d0132e6497e1a642e7a782dc951cebd`.
- Canonical Drive folder: `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`.
- Folder contains exactly 10 standard recovery documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r1`; Current Test remains `v10.27-r4`.

## Next product work
Perform a fresh live reconciliation, then continue the bounded Issue #553 acceptance line. Do not duplicate already implemented add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore behavior. Keep Issue #290 modularity rules in force and do not move new code back into `main.py`. Stable r1 does not move without explicit owner instruction.
