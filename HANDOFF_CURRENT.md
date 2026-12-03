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

## Recovery r4 — OPEN
- Product PR #780 merged as exact product source `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Release-trigger PR #781 merged as `d32857b2b3fcf044d7a898b815893cac6db098e0`.
- Published release: `v10.27-r4`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r1`.
- Public recovery docs are being synchronized.
- Recovery is not CLOSED until private `profile/taxo` is synchronized, a new canonical Drive checkpoint contains exactly 10 standard documents, full 10/10 read-back passes, final public/private marker is synchronized, and repeated 10/10 read-back passes.

## Next
Complete r4 recovery only: public docs → private profile/log → Drive exactly 10 docs → first 10/10 read-back → final status marker → refresh changed copies + TAXO_PROFILE → repeated 10/10 read-back. Do not start another code revision and do not move Stable without an explicit owner command.
