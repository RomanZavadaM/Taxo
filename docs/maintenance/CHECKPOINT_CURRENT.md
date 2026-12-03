# CHECKPOINT_CURRENT — Taxo

**03.12.2026 — Stable/Latest v10.27-r4; Current Test v10.27-r7.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.27-r7` / `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f` / 8 assets / prerelease=true.
- Product PR #797 merged as `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`; PR-head `433542e47398319117b21047a2d5e0ceb9a6819b` has identical tree `b58d4c2fcab22e4d6c7b38d247e8aa8e30bbe424`.
- PR exact head START **1892/1892 PASS**; Windows/Win7/macOS SUCCESS.
- Merge-source push START/Windows/Win7/macOS SUCCESS; release target is this verified merge source.
- Release trigger #798 → `bb9db295f87788ec6e1afa5b0b27d4b91fc3c80e`; publisher #47165097397 SUCCESS.
- markers: stable `10.27-r4`; full `10.27-r7`.

## r7 functional slice
- «Стан документів транспортних засобів» filename encodes report date + active/all vehicles + issues/all statuses.
- All four filter combinations produce distinct readable PDF/XLSX names.
- Report content/filter semantics, DB/schema/business/storage/backup and official Ukrainian forms are unchanged.
- Helper owner: `src/taxo/vehicle_document_report_filename.py`; no new logic in `main.py`.
- Issue #164 remains OPEN for broader UX/report naming.

## Previous recoveries
- Stable r4: CLOSED / COMPLETE; Drive `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`; final 10/10 PASS.
- r5 TEST: CLOSED / COMPLETE; Drive `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`; final 10/10 PASS.
- r6 TEST: CLOSED / COMPLETE; Drive `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO`; final 10/10 PASS.

## Recovery r7 TEST — CLOSED / COMPLETE
- Public docs/recovery foundation: `faa86bcf68c3b9ed30b169499d0d6acf8f5ab5e5`.
- Private recovery anchor: `8242fc9362bbd25d8652328fbd380a5f02dd80a8`.
- Canonical Drive folder: `39_CURRENT_DOCS_2026-12-03_10.27-r7_TEST` / `1v4XaRakzWmKbJ6lIjKS-rybmZvS-WLuJ`.
- Exactly 10 documents; first and repeated full read-back 10/10 PASS.
- Stable/Latest remains `v10.27-r4`; Current Test remains `v10.27-r7`.

## Next product work
After final mirror verification, fresh live backlog reconciliation first. Next revision is **10.27-r8**; do not reuse r7. Keep Issue #290 modularity rules in force.
