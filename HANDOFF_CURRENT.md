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

## Recovery r3 — CLOSED / COMPLETE
- Product PR #773 merged as exact product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`.
- Release-maintenance PR #776 merged as `c6df0135662f4bf745a408daf6395e3690a21c31`; it only hardens publisher retries/exact-source selection.
- Final release-trigger PR #777 merged as `0b0006ab80b1c8717afb8ee7343c6053c6325b59`.
- Public recovery foundation PR #778 merged as `210b57791f4dad72fcef68d27d7d4b4f96d80107`.
- Published release: `v10.27-r3`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r1`.
- Private recovery anchor: `4a109d9d8bc13d8605f3c96e1b284945ab7a895a`.
- Canonical Drive checkpoint: `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj`.
- Drive contains exactly 10 standard documents; first full read-back 10/10 PASS and repeated full read-back 10/10 PASS.
- Recovery `10.27-r3 TEST` is **CLOSED / COMPLETE**.

## Next
Start no new code until a fresh live reconciliation is complete. Stable stays `v10.27-r1` unless the owner explicitly promotes another release. Choose the next Taxo functional slice from the live backlog without a big-bang rewrite; Issue #290 modularization remains an architectural constraint, not a reason to move new code back into `main.py`.
