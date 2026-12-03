# HANDOFF_CURRENT — Taxo

**03.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.27-r6.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r6`, exact immutable product source `5bf5b40001dc24d09600c4b0af9085038494cc64`, 8 assets, prerelease=true, draft=false.
- r6 product PR #793 merged as `92d6c7fa575ca40d771bb85f636ec21d7df530a1`; exact head START **1888/1888 PASS**, Windows/Win7/macOS SUCCESS.
- Release-trigger PR #794 merged as `270fd2069c00868edba0147bc707e279cb1ff034`; publisher #47151689394 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r6`.
- r6 scope: «Накази → Учасники / ТЗ» dynamic wrap у picker/edit-dialog для вузьких вікон; DB/schema/business/storage unchanged.
- Issue #556 remains OPEN for the wider/manual DPI/navigation acceptance line.
- Issue #164 remains OPEN for wider UX/report naming.
- Issue #290 remains the modularity boundary: do not move new code back into `main.py`.

## Stable recovery r4 — CLOSED / COMPLETE
- Drive: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`; exactly 10 docs; repeated + final mirror 10/10 PASS.

## Recovery r5 TEST — CLOSED / COMPLETE
- Drive: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`; exactly 10 docs; final mirror 10/10 PASS.

## Recovery r6 TEST — OPEN
Public docs are being synchronized. Next: private `profile/taxo` → separate exactly-10 Drive checkpoint → first 10/10 → final public/private marker → repeated/final 10/10. No r7 product code before closeout.
