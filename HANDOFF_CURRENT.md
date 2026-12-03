# HANDOFF_CURRENT — Taxo

**03.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.27-r7.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r7`, exact immutable product source `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, 8 assets, prerelease=true, draft=false.
- Product PR #797 merged as `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`; final PR head `433542e47398319117b21047a2d5e0ceb9a6819b` and merge source have identical tree `b58d4c2fcab22e4d6c7b38d247e8aa8e30bbe424`.
- Final PR head START **1892/1892 PASS**, Windows/Win7/macOS SUCCESS; merge-source push START/Windows/Win7/macOS also SUCCESS.
- Release-trigger PR #798 merged as `bb9db295f87788ec6e1afa5b0b27d4b91fc3c80e`; publisher #47165097397 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r7`.
- r7 scope: report «Стан документів транспортних засобів» includes date + vehicle scope + status scope in PDF/XLSX filenames; report contents and filters unchanged.
- Issue #164 remains OPEN for the wider UX/report naming line.
- Issue #556 remains OPEN for broader/manual DPI/navigation acceptance.
- Issue #290 remains the modularity boundary: do not move new code back into `main.py`.

## Stable recovery r4 — CLOSED / COMPLETE
- Drive: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`; exactly 10 docs; final mirror 10/10 PASS.

## Recovery r5 TEST — CLOSED / COMPLETE
- Drive: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`; exactly 10 docs; final mirror 10/10 PASS.

## Recovery r6 TEST — CLOSED / COMPLETE
- Drive: `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO`; exactly 10 docs; final mirror 10/10 PASS.

## Recovery r7 TEST — CLOSED / COMPLETE
- Public docs/recovery foundation: `faa86bcf68c3b9ed30b169499d0d6acf8f5ab5e5`.
- Private recovery anchor: `8242fc9362bbd25d8652328fbd380a5f02dd80a8`.
- Drive: `39_CURRENT_DOCS_2026-12-03_10.27-r7_TEST` / `1v4XaRakzWmKbJ6lIjKS-rybmZvS-WLuJ`.
- Exactly 10 standard documents; first and repeated full read-back **10/10 PASS**.
- Current Test remains `v10.27-r7`, exact source `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, 8 assets; Stable/Latest remains `v10.27-r4`.

## Next
After final same-folder mirror verification of this closeout, perform a fresh live backlog audit. The next product revision must be **10.27-r8**; do not reuse r7. Keep Issue #290 modularity rules in force. Issue #164 and #556 remain open for bounded/manual UX work.
