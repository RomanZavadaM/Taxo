# HANDOFF_CURRENT — Taxo

**03.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.27-r5.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r5`, exact immutable product source `5555ec71fd1b08a01b68e0bc66e812448451933d`, 8 assets, prerelease=true.
- r5 product PR #789 merged as `a1032921903ad47d95474209e4810b6942b3aa9a`; exact PR head START/Windows/Win7/macOS SUCCESS.
- Release-trigger PR #790 merged as `d675c836b4286029a6f846bc3fd960ff464d8b05`; publisher #47139184537 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r5`.
- r5 scope: П-5 filenames distinguish «активні працівники» vs «усі працівники»; report contents and business data unchanged.
- Issue #164 remains OPEN: r5 closes only one bounded filename gap.
- Issue #290 remains the modularity boundary: do not move new code back into `main.py`.

## Stable recovery r4 — CLOSED / COMPLETE
- Drive: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`; exactly 10 docs; repeated + final mirror 10/10 PASS.

## Recovery r5 TEST — CLOSED / COMPLETE
- Public docs/recovery foundation: `79d3ee4d921f06892d26e5b99ca3994b6052d4d6`.
- Private profile close anchor: `74ea71c6de3fd15e126aa85b6ec5d318872a7952`.
- Drive: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`.
- Exactly 10 standard documents; first and repeated full read-back **10/10 PASS**.
- Current Test remains `v10.27-r5`, exact source `5555ec71fd1b08a01b68e0bc66e812448451933d`, 8 assets; Stable/Latest remains `v10.27-r4`.

## Next
After final same-folder mirror verification of this closeout, perform a fresh live backlog audit. The next product revision must be **10.27-r6**; do not reuse r5. Keep Issue #290 modularity rules in force.
