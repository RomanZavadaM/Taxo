# HANDOFF_CURRENT — Taxo

**02.12.2026 — Stable/Latest = v10.27-r1; Current Test = v10.27-r3.**

## Підтверджена база
- Stable/Latest: `v10.27-r1`, exact immutable source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r3`, exact immutable product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, 8 canonical assets, prerelease=true, draft=false.
- r3 exact-source proof: START #46957941240 — 1875/1875 PASS; Windows #46957941216; Win7 #46957941325; macOS #46957941162 — SUCCESS; Windows/Win7 Defender + integrity PASS.
- r3 publisher #46969384618 — SUCCESS.
- `.release/stable-current = 10.27-r1`; `.release/full-current = 10.27-r3`.
- Issue #769 product scope is integrated: runtime UI, Windows/Win7 installer and current documentation support uk/en/de/es/fr/ko/ja/zh-CN.
- Localization is display-only: persisted canonical business values remain Ukrainian; user/entity data is not phrase-translated; official Ukrainian output forms are not silently translated.
- Issue #290 remains OPEN for gradual modularization.

## Recovery r3 — OPEN
- Product PR #773 merged as exact product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`.
- Release-maintenance PR #776 merged as `c6df0135662f4bf745a408daf6395e3690a21c31`; it only hardens publisher retries/exact-source selection.
- Final release-trigger PR #777 merged as `0b0006ab80b1c8717afb8ee7343c6053c6325b59`.
- Published release: `v10.27-r3`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r1`.
- Canonical Drive checkpoint: `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj`.
- Recovery is not CLOSED until public docs merge, private `profile/taxo` is synchronized, the Drive folder contains exactly 10 standard documents and full 10/10 read-back passes twice (before and after final public marker).

## Next
Complete r3 recovery only: public docs → private profile/log → Drive exactly 10 docs → first 10/10 read-back → final public/private marker → repeated 10/10 read-back. Do not move Stable without an explicit owner command.
