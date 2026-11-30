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
- Public docs/recovery closeout: in progress in the current r6 documentation PR.
- Private `profile/taxo` and Drive checkpoint are completed only after public docs merge/read-back; do not mark them SUCCESS before factual verification.

## Next
Finish r6 docs/private/Drive recovery closeout, then continue Issue #289 from the next actually free revision. Stable/Latest r4 must not change without explicit owner instruction.
