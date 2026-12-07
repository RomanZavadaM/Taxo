# HANDOFF_CURRENT — Taxo

**07.12.2026 — Stable/Latest = v10.29-r1. Release, multilingual docs and recovery close are COMPLETE.**

## Підтверджена база
- Stable/Latest: `v10.29-r1`, exact immutable product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, exactly 8 canonical assets, prerelease=false, draft=false, GitHub Latest.
- Product repair PR #883 merged as `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 tested head `efc59165f380042176674dfe11c95245a28af90e`; exact product source after merge: `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exact-source START #47821912050 — **1949/1949 PASS**.
- Exact-source Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47823128673 — SUCCESS.
- Pre-Stable multilingual docs PR #886 → `9c243670eaeec0d750146e4ebce4de2e40a9d195`, 105 living docs, validation #47824253120 SUCCESS.
- Stable PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`; all protected START/Windows/Win7/macOS checks SUCCESS.
- Stable promotion publisher #47826029577 — **SUCCESS**; it executed only “Promote existing current release to stable”; rebuild/download/new-publish steps were skipped.
- Tag target remains `f91b204013de3eed8ce475dd88cfb422e39dffdf`; after owner-approved release maintenance, 7 ZIP/EXE assets keep the same asset IDs/SHA-256 and only `SHA256SUMS_v10_29_r1.txt` was regenerated for the clean filenames.
- `.release/stable-current = 10.29-r1`; `.release/full-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.

## Stable asset naming maintenance — COMPLETE
- Owner explicitly approved a one-time exception: keep **10.29-r1** instead of issuing r2 for filename-only release maintenance.
- PR #890 merged as `c8c7edf98ad1a31be53503aed301a303afd6e2ba` after protected gate: START #47852559330 — **1953/1953 PASS**; Windows #47852558885 / Win7 #47852558828 / macOS #47852558858 — SUCCESS.
- Maintenance publisher #47853783486 — **SUCCESS**.
- Stable release remains `v10.29-r1`, target `f91b204013de3eed8ce475dd88cfb422e39dffdf`, prerelease=false, GitHub Latest.
- Published package names are now clean: `Taxo_v10_29_r1_...` (no service marker `candidate`).
- 7 package assets were renamed in place: asset IDs, sizes and SHA-256 digests are unchanged; no rebuild and no tag move.
- Checksum manifest was regenerated because its filename entries changed; current asset id `846147814`, SHA-256 `4e50647b380cc222ebaff855b40936d94d5d8695faa18807be2a9664f03da31a`.
- Current README download links use the clean Stable filenames.

## 10.29-r1 scope
- restored direct **Табель обліку / Графіки / Звіти** after r6/r7 navigation regression;
- preserved **Працівники → Реєстр / Планування / Табель / Звіти** as an additional path;
- primary menu set explicitly compared with Stable 10.28-r3 — no missing section;
- regression guards now require primary routes to stay visible;
- no DB/schema, plan/fact, timesheet calculations, schedule data, storage/backup or official-form change;
- Issues #164/#556 remain OPEN for wider/manual UX acceptance; #290 remains separate/open.

## Recovery 10.29-r1 Stable — CLOSED / COMPLETE
- Final post-promotion public docs: PR #888 → `88b5a0233ba9c4c9a552cccd7a207775a4a75b46`.
- Separate Drive checkpoint #54: `54_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE` / `1EjA5qnl9gogYVl1HAyDHQreelR-9OI0S`.
- Historical Drive #53 remains unchanged.
- #54 contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- TAXO_PROFILE was refreshed from private source after recording #54; trailing Google Docs "." artifact was detected, removed, and profile re-read passed **227/227 exact**.
- Public recovery close marker is this PR. The required post-marker same-folder refresh/read-back is an evidence-only verification step and does not reopen recovery.

## Recovery #55 — CLOSED / COMPLETE
- New post-maintenance Drive checkpoint: `55_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE_MAINTENANCE` / `1dN16JexUy2u4JW2P49HCQm0xRyfVvWbP`.
- Historical checkpoint #54 remains unchanged.
- #55 contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- First-pass counts: TAXO_PROFILE 246/246; HANDOFF 42/42; PROJECT_STATE 394/394; WORKLOG 2441/2441; CHECKPOINT 37/37; RELEASE_INDEX 120/120; PRODUCT_STATUS 265/265; START_HERE 89/89; README 233/233; DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Private TAXO_PROFILE then recorded #55 and was refreshed in the same folder; the known trailing Google Docs "." artifact was removed explicitly; exact re-read **254/254 PASS**.
- This public marker closes the maintenance recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #55 and run a final full 10/10 mirror verification; that evidence step does not reopen recovery.

## Наступна одна дія
After the final same-folder #55 mirror verification, start the next chat with fresh reconciliation from `START_HERE.md`. The next **product** revision, if a new bounded code slice is selected, is 10.29-r2; do not reuse r1.
