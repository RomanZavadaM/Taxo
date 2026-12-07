# CHECKPOINT_CURRENT — Taxo

**07.12.2026 — Stable/Latest v10.29-r1. Release and recovery CLOSED / COMPLETE.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / exactly 8 assets with clean Stable filenames / prerelease=false / GitHub Latest.
- Product repair PR #883 → `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 → exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exact-source START #47821912050 — **1949/1949 PASS**.
- Exact-source Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — SUCCESS; Defender/integrity PASS.
- Test publisher #47823128673 — SUCCESS.
- Pre-Stable docs PR #886 → `9c243670eaeec0d750146e4ebce4de2e40a9d195`; 105 living docs; validation #47824253120 SUCCESS.
- Stable PR #887 protected gate: START #47824962273 / Windows #47824962068 / Win7 #47824962342 / macOS #47824962198 — all SUCCESS; Defender/integrity PASS.
- Stable PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`.
- Stable promotion publisher #47826029577 — **SUCCESS**; existing release promoted without rebuild/tag move.
- markers: stable `10.29-r1`; full `10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.

## r1 regression repair
- restored direct **Табель обліку / Графіки / Звіти**;
- kept Personnel **Реєстр / Планування / Табель / Звіти** as an additional route;
- direct main-menu comparison with previous Stable r3 found no lost primary section;
- regression guards now fail if those primary routes are hidden;
- no DB/schema/plan-fact/storage/official-form change.

## Recovery 10.29-r1 Stable — CLOSED / COMPLETE
- Final Stable docs: PR #888 → `88b5a0233ba9c4c9a552cccd7a207775a4a75b46`.
- Drive #54: `54_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE` / `1EjA5qnl9gogYVl1HAyDHQreelR-9OI0S`.
- Historical Drive #53 remains unchanged.
- Exactly **10** standard recovery docs.
- First complete source-vs-Drive read-back: **10/10 PASS**.
- First counts: profile 199/199; handoff 25/25; state 376/376; worklog 2421/2421; checkpoint 24/24; release index 120/120; product status 263/263; START_HERE 89/89; README 232/232; storage/AI 274/274.
- TAXO_PROFILE after private checkpoint record was refreshed; one trailing Google Docs "." artifact was removed; profile exact read-back **227/227 PASS**.
- Post-marker same-folder refresh/full 10/10 is required as final close evidence and does not reopen recovery.

## Post-Stable asset-name maintenance
- Owner-approved one-time no-version-bump maintenance; product remains **10.29-r1**.
- PR #890 → `c8c7edf98ad1a31be53503aed301a303afd6e2ba`; START 1953/1953 + Windows/Win7/macOS gate SUCCESS.
- Publisher #47853783486 SUCCESS.
- 7 package assets renamed in place to `Taxo_v10_29_r1_...` with unchanged asset IDs/SHA-256; no rebuild/tag move.
- Checksum manifest regenerated for new filenames: asset id `846147814`, SHA-256 `4e50647b380cc222ebaff855b40936d94d5d8695faa18807be2a9664f03da31a`.
- Historical recovery #54 stays unchanged; final post-maintenance recovery will be separate Drive checkpoint #55 with full 10/10 read-back.

## Recovery #55 — CLOSED / COMPLETE
- Drive: `55_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE_MAINTENANCE` / `1dN16JexUy2u4JW2P49HCQm0xRyfVvWbP`; historical #54 unchanged.
- Exactly 10 standard recovery docs.
- First full source-vs-Drive read-back: **10/10 PASS**.
- First counts: profile 246/246; handoff 42/42; state 394/394; worklog 2441/2441; checkpoint 37/37; release index 120/120; product status 265/265; START 89/89; README 233/233; storage/AI 274/274.
- TAXO_PROFILE refreshed after private #55 record; trailing "." artifact removed; exact re-read **254/254 PASS**.
- Public close marker is this checkpoint update; final post-marker same-folder 10/10 verification follows as evidence only.
