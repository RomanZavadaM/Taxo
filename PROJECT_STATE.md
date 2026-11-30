# PROJECT_STATE — Taxo

**Підтверджено 30.11.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r6, prerelease=true, 8 canonical assets, exact product target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`.**

## Поточний Stable
- **v10.26-r4**
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false
- GitHub Latest
- previous Stable/rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r6
- application/version identity: `10.26-r6`
- release: [v10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6)
- exact immutable product/tag target: `f1ff1428b350f4b6d6879f94c94cfe1375531f63`
- prerelease=true; 8 canonical assets
- trigger merge `64ac63f56bf8e4986019d5265bf9600c6cc326cd`; publisher #46443441180 SUCCESS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r6`.

### r5 foundation retained
- `correspondence`, `employee_document`, `vehicle_document` are read-only catalog sources;
- source domains remain owners of metadata/files;
- stable logical IDs and «Мої папки» do not duplicate bytes;
- vehicle managed copies use size/SHA256 verification;
- correspondence attachments use their existing integrity verification;
- backup/restore continues through the domain stores.

### r6 — exact source navigation
- catalog has separate **«Перейти до джерела»** action;
- correspondence jump targets the exact letter by stable Taxo ID;
- employee-document jump targets the exact register row and can expose archived rows;
- vehicle-document jump targets the exact vehicle and exact document row;
- file-open and source-navigation are separate actions;
- no new physical document database, migration, rename, delete or second copy was introduced;
- OCR/AI APPLY, automatic duplicate merge and physical resort remain disabled.

## Доказ r6
Candidate `b42c3049b354e82ed358c2de448e287e2c54ddd0`:
- START #46433311456 — **1808/1808 PASS**;
- Windows #46433311809 — SUCCESS; Defender/integrity PASS;
- Win7 #46433311619 — SUCCESS; Python 3.8 + Defender/integrity PASS;
- macOS Intel/ARM #46433311987 — SUCCESS.

Final immutable release source `f1ff1428b350f4b6d6879f94c94cfe1375531f63`:
- START #46437287366 — SUCCESS;
- Windows #46437287484 — SUCCESS; Defender/integrity PASS;
- Win7 #46437287340 — SUCCESS; Defender/integrity PASS;
- macOS Intel/ARM #46437287470 — SUCCESS;
- publisher #46443441180 — SUCCESS.

## Прийнята ТЦК-модель — Stable r4
- employee↔vehicle для ТЦК — many-to-many;
- один працівник може бути на кількох ТЗ на ту саму дату/період;
- одне ТЗ може мати 0/1/кілька ТЦК-працівників;
- ТЗ без працівника лишається у відомості та експортується з порожнім полем;
- відсутність працівника не є validation error;
- operational driver↔vehicle лишається окремим;
- overlap guard діє для тієї самої пари employee + vehicle.

## Локалізація
- UI Taxo: українська;
- runtime UI language switch: відсутній;
- installer: українська + English;
- public README/docs summary: UA/EN/DE/ES/FR/KO/JA.

## Historical immutable rollback anchors
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Stable r4 closeout checkpoint і Drive backup лишаються історичними доказами Stable r4.
- r5 recovery checkpoint `28_CURRENT_DOCS_2026-11-30_10.26-r5_TEST` лишається історичним Test checkpoint.

## r6 recovery closeout
- Public multilingual docs/recovery PR #736 merged as `7adae5bf7ac96d70e807e4fa842bb1086a434aea`; head `715a0c0a0a46baa4fd0fa69ad8fdcf97dc94b697` passed 1808/1808 + Windows/Win7/macOS + Defender/integrity.
- Private profile/log synchronized: `4f3d5f16f89940df73278432122e3a78fd93731c`, `6371cbbcd5b529beb39ebfb428752fefd0613a1b`, `b1b1416e0e810615c13be9d82cc49fd8765c2fa7`, `e87b4b054f5e7a890be41d98ba0bdc85235ba243`.
- Google Drive checkpoint `29_CURRENT_DOCS_2026-11-30_10.26-r6_TEST`, folder `1gJP3zYcQ_xsXZbqJu0pROn6T3GyV6Cml`, contains exactly 10 recovery documents.
- Read-back of README/HANDOFF/PROJECT_STATE/TAXO_PROFILE verified r6 exact source/publisher and Stable r4. One transient 429 was explicitly rejected as proof; successful retries are the accepted verification.
- Obsolete parallel release-trigger PR #733 closed without merge.
- Final recovery refresh PR #737 merged as `ad6fcb25a4d6114fd94f3d06c268835dadcbf2c2`; documentation-only validation #46447362458 SUCCESS.
- After #737, the changed recovery documents were refreshed in Drive and read back successfully; no stale pending-recovery state remains in the refreshed current-state copies.
- GitHub remains canonical; Drive remains documentation/recovery backup only.
- **r6 recovery closeout = COMPLETE.**

## Next
Start the next product slice in a new chat: fresh live GitHub reconciliation → verify next free revision → continue Issue #289. Stable/Latest r4 must not change without explicit owner instruction.
