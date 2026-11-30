# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r8 опублікований як prerelease=true, 8 canonical assets, exact target `a4e135f5a620b131d981649090dd31f7da731103`; publisher #46495365505 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test — r8
- version: 10.26-r8
- product/tag target: `a4e135f5a620b131d981649090dd31f7da731103`
- release: `v10.26-r8`, prerelease=true, 8 canonical assets
- product PR #748 merge `a4e135f5a620b131d981649090dd31f7da731103`
- trigger PR #749 merge `2d4014b699c16da8505736f9292b079cfb35d955`; publisher #46495365505 SUCCESS
- final exact-source START #46493101879 — 1823/1823 PASS
- final exact-source Windows #46493100956 — SUCCESS
- final exact-source Win7 #46493100866 — SUCCESS
- final exact-source macOS Intel/ARM #46493101025 — SUCCESS
- Windows/Win7 Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r8

## r8 scope
- fresh inventory of only real file-bearing domains completed before code;
- selected one domain: real files attached to already recorded STOIR maintenance/repair events;
- bytes: `Data/STOIRDocuments`;
- metadata owner: existing main DB / `vehicle_maintenance_documents`;
- stable ID: `vehicle_maintenance_documents.id`;
- exact owner: `vehicle_maintenance_events.id` + vehicle ID;
- one read-only catalog source `stoir_document`;
- exact source navigation to vehicle + event;
- logical My Folders key without byte duplication;
- full workspace backup/restore includes and validates STOIR files;
- generated `Output` is excluded as a source by itself;
- no second document database and no automatic AI APPLY.

## Inventory decisions
- OTK protocol: already `vehicle_document`;
- returned/signed paper scan: already DocumentVault;
- tachograph scans: already r7 `tachograph_scan`;
- repair-request attachments: not implemented in this slice;
- generated waybills/attestations/reports/schedules: output forms, not independent sources just because files exist.

## Stable r4 acceptance retained
Flexible TCC many-to-many remains unchanged; a vehicle may have zero TCC people and still remain/export in the statement; operational driver assignment remains separate.

## Localization
UI — Ukrainian; installer — UA/EN; README translations — UA/EN/DE/ES/FR/KO/JA.

## Recovery closeout — OPEN
- private `profile/taxo` anchor: `d66379b965371a3911d07c8614fbcdb3f873ac0f`;
- Drive checkpoint folder created: `30_CURRENT_DOCS_2026-11-30_10.26-r8_TEST` / `1jym0jnGW06M2MuEDIMdJnkJP59DAZxI1`;
- public multilingual/current docs are being merged;
- Drive must contain exactly 10 recovery docs and all 10 must be read back after public merge;
- GitHub remains canonical; Drive is docs/recovery backup only.
- **Recovery r8 is NOT CLOSED yet.**

## Next
Finish public docs → populate/read back Drive → final public/private recovery closeout. Do not start r9 before that. Stable r4 remains unchanged without explicit owner instruction.
