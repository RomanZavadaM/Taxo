# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r5 опублікований як prerelease=true, 8 canonical assets, exact target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`; publisher #46418443473 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest
- publisher #46393378846 — SUCCESS

## Current Test — r5
- version: 10.26-r5
- product/tag target: `61cf2e6f7cbf28fe8673d02825f204b5d388586e`
- release: `v10.26-r5`, prerelease=true, 8 canonical assets
- trigger merge `f98808499e7ffd7ff00477f19044ad3cedaecb3b`; publisher #46418443473 SUCCESS
- START #46413462984 — **1801/1801 PASS**
- Windows #46413462909 — SUCCESS
- Win7 #46413462953 — SUCCESS
- macOS Intel/ARM #46413463349 — SUCCESS
- Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r5

## r5 scope
- unified read-only catalog adds correspondence, employee documents and vehicle documents;
- no copying/moving/renaming/deleting source files;
- stable logical IDs and «Мої папки» membership only;
- vehicle copy size/SHA256 verification;
- correspondence attachment integrity verification;
- backup/restore regression for all three new source families;
- no OCR/AI APPLY or automatic physical reorganization.

## Stable r4 acceptance retained
- flexible TCC many-to-many;
- one employee → multiple vehicles;
- vehicle with zero TCC employees remains valid and exportable;
- operational driver assignment remains separate.

## Localization
UI — Ukrainian; installer — UA/EN; README translations — UA/EN/DE/ES/FR/KO/JA.

## Recovery closeout
- Public docs/recovery PR #727 merged as `6ae582d6a2b6b07494d535048baa6b4a7deb2311`.
- Drive checkpoint `28_CURRENT_DOCS_2026-11-30_10.26-r5_TEST`, folder `1205QC3cszZEViV6D9oAatnaQmCOubVWQ`, exactly 10 recovery documents; read-back PASS.
- Private profile/log synchronized.

## Next
Continue Issue #289 from the next free revision. Do not promote Stable without explicit owner instruction.
