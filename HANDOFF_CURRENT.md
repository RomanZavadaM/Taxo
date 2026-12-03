# HANDOFF_CURRENT — Taxo

**03.12.2026 — власник прямо затвердив v10.27-r4 для Stable/Latest. Promotion підготовлено; live release read-back після merge ще не підтверджений.**

- Ціль promotion: existing release `v10.27-r4`, exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 existing canonical assets.
- Exact-source proof already green: START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- Promotion використовує штатний `publish-current` через `.release/stable-current = 10.27-r4`; без rebuild, tag move або зміни product source.
- Попередній Stable / rollback: `v10.27-r1`.
- Після merge обов'язково перевірити prerelease=false, GitHub Latest, exact tag target і незмінні 8 assets; лише тоді синхронізувати всі README/docs/private/Drive.

## Попередній checkpoint перед promotion

# HANDOFF_CURRENT — Taxo

**03.12.2026 — Stable/Latest = v10.27-r1; Current Test = v10.27-r4.**

## Підтверджена база
- Stable/Latest: `v10.27-r1`, exact immutable source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r4`, exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 canonical assets, prerelease=true, draft=false.
- r4 exact-source proof: START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- r4 publisher #47074674630 — SUCCESS.
- `.release/stable-current = 10.27-r1`; `.release/full-current = 10.27-r4`.
- r4 fixes a stale «Змінити роль / примітку» dialog: after the active order changes, it can no longer write to the previously active order.
- Issue #553 remains OPEN until manual owner acceptance of the end-to-end «Накази → Учасники / ТЗ → друк» path.
- Runtime localization remains display-only in uk/en/de/es/fr/ko/ja/zh-CN; persisted business values and official Ukrainian output forms are unchanged.
- Issue #290 remains OPEN for gradual modularization.

## Recovery r4 — CLOSED / COMPLETE
- Product PR #780 merged as exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Release-trigger PR #781 merged as `d32857b2b3fcf044d7a898b815893cac6db098e0`.
- Public recovery/docs PR #782 merged as `5c9848e192cfe77f7ac2001ac1a710c3bb332e40`.
- Published release: `v10.27-r4`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r1`.
- Private recovery anchor: `30afb85b4d0132e6497e1a642e7a782dc951cebd`.
- Canonical Drive checkpoint: `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`.
- Drive contains exactly 10 standard documents; first full read-back **10/10 PASS** and repeated full read-back **10/10 PASS**.
- Recovery `10.27-r4 TEST` is **CLOSED / COMPLETE**.

## Next
Do a fresh live reconciliation before any new code. Continue the bounded Issue #553 manual-acceptance line; do not rewrite the already-working participant/vehicle mechanism. Stable stays `v10.27-r1` unless the owner explicitly promotes another release, and Issue #290 remains the modularity constraint against moving new code back into `main.py`.
