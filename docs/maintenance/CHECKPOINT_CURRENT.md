# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r6 опублікований як prerelease=true, 8 canonical assets, exact target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`; publisher #46443441180 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest
- publisher #46393378846 — SUCCESS

## Current Test — r6
- version: 10.26-r6
- product/tag target: `f1ff1428b350f4b6d6879f94c94cfe1375531f63`
- release: `v10.26-r6`, prerelease=true, 8 canonical assets
- trigger PR #735 merge `64ac63f56bf8e4986019d5265bf9600c6cc326cd`; publisher #46443441180 SUCCESS
- final exact-source START #46437287366 — SUCCESS
- final exact-source Windows #46437287484 — SUCCESS
- final exact-source Win7 #46437287340 — SUCCESS
- final exact-source macOS Intel/ARM #46437287470 — SUCCESS
- Windows/Win7 Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r6

## r6 scope
- r5 unified read-only catalog sources retained: correspondence, employee documents, vehicle documents;
- separate **«Перейти до джерела»** action added;
- exact correspondence/employee-document/vehicle-document rows are targeted by stable Taxo IDs;
- archived employee/vehicle document rows can be revealed for source navigation;
- no copying/moving/renaming/deleting source files;
- no second physical document database;
- vehicle copy size/SHA256 and correspondence attachment integrity retained;
- no OCR/AI APPLY or automatic physical reorganization.

## Stable r4 acceptance retained
- flexible TCC many-to-many;
- one employee → multiple vehicles;
- vehicle with zero TCC employees remains valid and exportable;
- operational driver assignment remains separate.

## Localization
UI — Ukrainian; installer — UA/EN; README translations — UA/EN/DE/ES/FR/KO/JA.

## Recovery closeout
- Public multilingual docs/recovery PR #736 merged as `7adae5bf7ac96d70e807e4fa842bb1086a434aea`; head `715a0c0a0a46baa4fd0fa69ad8fdcf97dc94b697`: START 1808/1808, Windows/Win7/macOS SUCCESS, Defender/integrity PASS.
- Private `profile/taxo` and development log synchronized; Drive-verification anchors: profile `6371cbbcd5b529beb39ebfb428752fefd0613a1b`, log `e87b4b054f5e7a890be41d98ba0bdc85235ba243`.
- Google Drive checkpoint `29_CURRENT_DOCS_2026-11-30_10.26-r6_TEST`, folder `1gJP3zYcQ_xsXZbqJu0pROn6T3GyV6Cml`, exactly 10 recovery docs; README/HANDOFF/PROJECT_STATE/TAXO_PROFILE read-back PASS.
- Previous r5 Drive checkpoint remains preserved.
- Obsolete PR #733 closed without merge.
- Final public recovery PR #737 merged as `ad6fcb25a4d6114fd94f3d06c268835dadcbf2c2`; docs-only validation #46447362458 SUCCESS.
- HANDOFF_CURRENT / PROJECT_STATE / CHECKPOINT_CURRENT / WORKLOG were refreshed in the same r6 Drive checkpoint after #737 and read back successfully.
- **Recovery closeout r6: COMPLETE.**

## Next
In a new chat, reconcile live GitHub, verify the next free revision and continue Issue #289. Do not promote Stable without explicit owner instruction.
