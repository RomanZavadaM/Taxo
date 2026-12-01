# PROJECT_STATE — Taxo

**Підтверджено 01.12.2026: Stable/Latest = 10.26-r4; Current Test = v10.26-r10, prerelease=true, 8 canonical assets, exact product target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.**

## Поточний Stable
- `v10.26-r4`
- exact immutable product source: `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false; GitHub Latest
- previous rollback: `v10.26-r2`, source `5bf46477780f86de5e5ad42276a29bfdee70ed10`

## Current Test — 10.26-r10
- application/version identity: `10.26-r10`
- release: [v10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10)
- exact immutable product/tag target: `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- prerelease=true; 8 canonical assets
- product PR #756 merged as exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- guarded trigger PR #757 merged as `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`; publisher #46639423269 SUCCESS
- exact-source: START #46637419029 — **1835/1835 PASS**; Windows #46637419044; Win7 #46637418941; macOS #46637418969 — SUCCESS; Defender/integrity PASS
- `.release/stable-current = 10.26-r4`; `.release/full-current = 10.26-r10`

## Issue #289 — completed
Fresh post-r9 inventory confirmed there is no additional honest source-owned file domain to add merely for catalog coverage. Generated `Output` remains excluded. Issue #289 is closed completed.

Current unified catalog source families:
- `paper`
- `vault`
- `order`
- `correspondence`
- `employee_document`
- `vehicle_document`
- `tachograph_scan`
- `stoir_document`
- `stoir_request_document`

## Architecture / modularity — r10
Issue #290 remains OPEN.

First behavior-preserving extraction:
- owner module: `src/taxo/waybill_odometer.py`;
- `main.py`: 15 738 → 15 617 lines;
- extracted functions cover odometer parsing, planned distance, forecast/display, warnings and waybill odometer persistence;
- compatibility names remain re-exported by `main`;
- module has no Tk or `main` dependency;
- regression locks a post-extraction no-growth budget for `main.py`;
- schema, plan/fact and user data unchanged.

## Inventory boundaries
- generated `Output` is not a catalog source by itself;
- OTK belongs to vehicle documents;
- returned/signed paper scans belong to DocumentVault;
- no filename/date guessing manufactures ownership;
- no second document database.

## Backup / restore
- existing main + tacho DB mechanisms remain;
- STOIR event/request documents remain in normal workspace backup with integrity validation;
- TachographScans remain under their existing explicit large-tree option;
- r10 architecture extraction does not change storage or backup semantics.

## AI / OCR boundary
- ANALYZE/INVENTORY read-only;
- PROPOSE remains a proposal;
- REVIEW mandatory;
- APPLY only after explicit confirmation;
- no automatic APPLY, duplicate merge or physical source-file resort.

## Historical anchors
- Taxo 10.3 / `v10.3` — immutable rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Stable r4 exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`.
- r8 exact source `a4e135f5a620b131d981649090dd31f7da731103`.
- r9 exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`.
- r10 exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- older release/tag rollback anchors remain immutable.

## Localization
- Taxo UI: Ukrainian;
- runtime UI language switch: absent;
- Windows installer: UA/EN;
- public README: UA/EN/DE/ES/FR/KO/JA.

## Recovery r10 — OPEN
Product and release are complete. Public multilingual docs, private profile and a new Drive 10-document recovery checkpoint still have to be synchronized/read back.

## Next
Do not start 10.27-r1 until r10 recovery is CLOSED / COMPLETE. After closeout: fresh architecture inventory and one next small behavior-preserving extraction under Issue #290.
