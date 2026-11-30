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
- Public r6 docs/recovery PR: in progress.
- Private profile/log and Drive r6 checkpoint: pending factual completion after public merge.
- Previous r5 Drive checkpoint remains preserved.

## Next
Finish public/private/Drive r6 closeout, then continue Issue #289 from the next free revision. Do not promote Stable without explicit owner instruction.
