# CHECKPOINT_CURRENT — Taxo

**03.12.2026 — Stable/Latest v10.27-r4; окремого новішого Current Test немає.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 canonical assets / prerelease=false / GitHub Latest.
- START #47072541871 — **1876/1876 PASS**.
- Windows #47072541751; Win7 #47072542166; macOS Intel/ARM #47072541783 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity — PASS.
- Promotion PR #784 → `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 — SUCCESS.
- Asset IDs and SHA-256 digests unchanged from the verified r4 Test release.
- markers: stable `10.27-r4`; full `10.27-r4`.
- previous Stable / rollback: `v10.27-r1`.

## r4 accepted functional slice
- Active order is re-checked immediately before saving participant/vehicle role or note.
- A stale edit dialog cannot modify a previously active order after the register selection changes.
- Existing add/search/edit/remove/reopen/preview/DOCX/PDF/JPG/backup→restore coverage remains intact.
- Issue #553 is **CLOSED / completed** after explicit owner acceptance.
- No DB/schema/plan-fact/storage/frozen-snapshot change.
- Localization remains display-only for uk/en/de/es/fr/ko/ja/zh-CN.

## Previous r4 Test recovery — CLOSED / COMPLETE
- Public Test closeout #783: `d20b4509f6a703f6f3a38760cbae701d9c5c2d36`.
- Private final Test mirror anchor: `a8a91c2991d38994c47be3ce60ef3b27cfeb7eef`.
- Drive: `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`; exactly 10 docs; final mirror 10/10 PASS.

## Stable recovery r4 — CLOSED / COMPLETE
- Public Stable docs/recovery foundation: `46b65366ab7213a41a065a6f00f365f65710273b`.
- Private recovery anchor: `288704c0eeb27b745552e5c4603837aafbf4eec3`.
- Canonical Drive folder: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`.
- Folder contains exactly 10 standard recovery documents.
- First full 10/10 read-back PASS; after TAXO_PROFILE refresh, repeated full 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r4`; previous Stable / rollback remains `v10.27-r1`.

## Next product work
After final same-folder mirror verification of this closeout, perform fresh live backlog reconciliation and begin one bounded `10.27-r5` functional slice. Keep Issue #290 modularity rules in force.
