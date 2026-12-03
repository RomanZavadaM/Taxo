# HANDOFF_CURRENT — Taxo

**03.12.2026 — Stable/Latest = v10.27-r4; окремого новішого Current Test немає.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 canonical assets, prerelease=false, GitHub Latest.
- Promotion PR #784 merged as `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 — SUCCESS.
- Promotion не перебудовував product source/tag/assets: asset IDs і SHA-256 лишилися незмінними.
- Exact-source proof: START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r4`.
- Попередній Stable / rollback: `v10.27-r1`.
- Issue #553 закрито як completed після прямого owner acceptance через Stable promotion.
- Runtime localization лишається display-only: uk/en/de/es/fr/ko/ja/zh-CN; persisted business values та офіційні українські вихідні форми не змінюються.
- Issue #290 лишається архітектурною межею: новий код не повертати у великий `main.py`.

## Recovery r4 TEST — CLOSED / COMPLETE
- Test recovery: public closeout #783 → `d20b4509f6a703f6f3a38760cbae701d9c5c2d36`.
- Private final mirror anchor: `a8a91c2991d38994c47be3ce60ef3b27cfeb7eef`.
- Drive: `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`; exactly 10 docs; final mirror 10/10 PASS.

## Stable recovery r4 — CLOSED / COMPLETE
- Public Stable docs/recovery foundation: `46b65366ab7213a41a065a6f00f365f65710273b`.
- Private recovery anchor: `288704c0eeb27b745552e5c4603837aafbf4eec3`.
- Stable Drive checkpoint: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`.
- Exactly 10 standard documents; first full 10/10 and repeated full 10/10 read-back PASS.
- Stable recovery `10.27-r4` is **CLOSED / COMPLETE**.

## Next
After final mirror verification of this closeout, next free product revision is `10.27-r5`. Perform a fresh live backlog reconciliation and take one bounded functional slice. Keep Issue #290 modularity rules in force; do not move new code back into `main.py`.
