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

## Recovery r4 — OPEN
- Public documentation/recovery synchronization is in progress.
- Next: synchronize private `profile/taxo` → create/populate a new canonical Drive checkpoint with exactly 10 standard documents → first 10/10 read-back → final status marker → refresh changed public copies + TAXO_PROFILE → repeated 10/10 read-back.

## Next product work
No new code revision starts until r4 recovery is CLOSED / COMPLETE. Stable r1 does not move without explicit owner instruction.
