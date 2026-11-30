# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r7 опублікований як prerelease=true, 8 canonical assets, exact target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`; publisher #46474095549 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test — r7
- version: 10.26-r7
- product/tag target: `b411ba4e982a97fa2892e8b9dfcef7785959cb05`
- release: `v10.26-r7`, prerelease=true, 8 canonical assets
- product PR #739 merge `4d7a40c84df103162c4a02bc4fc19c4188dd9fa0`
- release-notes PR #740 merge `b411ba4e982a97fa2892e8b9dfcef7785959cb05`
- trigger PR #741 merge `a09916b021db42463a7ed03382cbf2db299533ef`; publisher #46474095549 SUCCESS
- final exact-source START #46471877930 — SUCCESS
- final exact-source Windows #46471878052 — SUCCESS
- final exact-source Win7 #46471878583 — SUCCESS
- final exact-source macOS Intel/ARM #46471878116 — SUCCESS
- Windows/Win7 Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r7

## r7 scope
- inventory of real file/document-bearing domains completed;
- only tachograph scans selected as the r7 new source;
- bytes remain in `Data/TachographScans`; metadata remains owned by tacho DB;
- stable source ID = `discs.id`;
- catalog adapter is read-only and does not duplicate bytes;
- source path boundary + current size/SHA256 are checked;
- separate open-file and exact source-navigation actions;
- source navigation does not run auto-recognition;
- `tachograph_scan:<id>` works in logical My Folders;
- backup/restore regression covers exact record + scan;
- no second document database and no automatic AI APPLY.

## Inventory decisions
- briefings/instructions/prepared outputs: already represented by PaperDocuments/DocumentVault;
- STOIR: no own managed file tree;
- tacho control protocols: DB history;
- waybills: deferred pending exact persistent file↔row ownership proof.

## Stable r4 acceptance retained
Flexible TCC many-to-many remains unchanged; a vehicle may have zero TCC people and still remain/export in the statement; operational driver assignment remains separate.

## Localization
UI — Ukrainian; installer — UA/EN; README translations — UA/EN/DE/ES/FR/KO/JA.

## Recovery closeout
- public r7 docs/recovery PR #742 merged as `6bdc2a1d4154a4980deea9b9f39f988af4aeabf1`;
- corrected #742 head `d664be3718c7d11c148fef1c702523c597fb0007`: START #46476287398, Windows #46476287247, Win7 #46476287287, macOS #46476287297 — SUCCESS;
- historical Taxo 10.3 rollback anchor restored after regression caught its accidental removal; test was not weakened;
- private `profile/taxo` synchronized through `4ae2fcf43f529442374867fc16ce271772313764`;
- Google Drive checkpoint `30_CURRENT_DOCS_2026-11-30_10.26-r7_TEST`, folder `1UL3WtNzRX087bAxGQ5TBz3v_O6E4HF25`, exactly 10 recovery docs;
- full read-back of all 10 docs — PASS; version-bearing copies confirm r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`, publisher #46474095549 and Stable/Latest r4;
- GitHub remains canonical; Drive is docs/recovery backup only.
- **Recovery closeout r7: COMPLETE.**

## Next
Use a new chat for the next product revision. Reconcile live GitHub, verify the next free revision after r7 and repeat inventory before adding another Issue #289 source. Do not promote Stable without explicit owner instruction.
