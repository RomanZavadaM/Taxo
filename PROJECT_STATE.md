# PROJECT_STATE — Taxo

**Підтверджено 30.11.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r5, prerelease=true, 8 canonical assets, exact product target `61cf2e6f7cbf28fe8673d02825f204b5d388586e`.**

## Поточний Stable
- **v10.26-r4**
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false
- GitHub Latest
- previous Stable/rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r5
- application/version identity: `10.26-r5`
- release: [v10.26-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r5)
- exact immutable product/tag target: `61cf2e6f7cbf28fe8673d02825f204b5d388586e`
- prerelease=true; 8 canonical assets
- trigger merge `f98808499e7ffd7ff00477f19044ad3cedaecb3b`; publisher #46418443473 SUCCESS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r5`.

### r5 — unified read-only document catalog
- `correspondence`, `employee_document`, `vehicle_document` додані як окремі source types;
- без фізичної міграції/дублювання source-файлів;
- source domains лишаються власниками metadata/files;
- stable logical IDs для «Моїх папок»;
- employee/vehicle relations використовують stable Taxo ID;
- vehicle managed copies перевіряються за size/SHA256;
- correspondence attachments використовують штатну integrity-перевірку;
- missing/hash-mismatch видно як проблему, а не приховується;
- full backup→restore regression з документами працівників, ТЗ і correspondence attachments — PASS;
- OCR/AI APPLY, automatic duplicate merge, physical resort/delete — не входять у r5.

## Доказ r5
На candidate `6b35349c4593e648d6ae089c8aacbb0468b701fb`:
- START #46413462984 — **1801/1801 PASS**;
- Windows #46413462909 — SUCCESS; Defender/integrity PASS;
- Win7 #46413462953 — SUCCESS; Python 3.8 regression + Defender/integrity PASS;
- macOS Intel/ARM #46413463349 — SUCCESS.

Після цього product code не змінювався; `9001595...` додавав лише r5 documentation/release notes перед merge #725.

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

## Next
Завершити recovery/docs + Drive checkpoint для опублікованого Test r5, потім продовжити Issue #289 з наступної фактично вільної ревізії. Stable/Latest r4 не змінювати без прямої команди власника.
