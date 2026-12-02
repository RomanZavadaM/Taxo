# CHECKPOINT_CURRENT — Taxo

**02.12.2026 — Stable/Latest v10.27-r1; Current Test v10.27-r3.**

## Exact anchors
- Stable: `v10.27-r1` / `2aed24532792c5c94a6a235ab69961891f1e30da` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.27-r3` / `4a13bae3ef4790f01ae65e8da0717d7ea014aac7` / 8 canonical assets / prerelease=true / draft=false.
- START #46957941240 — **1875/1875 PASS**.
- Windows #46957941216; Win7 #46957941325; macOS Intel/ARM #46957941162 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity — PASS.
- Publisher #46969384618 — SUCCESS.
- markers: stable `10.27-r1`; full `10.27-r3`.

## Localization r3
- Runtime UI: uk/en/de/es/fr/ko/ja/zh-CN.
- Persistent language choice with restart application.
- Windows and Windows 7 installer: the same 8 languages.
- Current user/admin/product documentation: all 8 project languages.
- Display-only boundary: database/schema/plan/fact/canonical business values/user files are not translated or rewritten.
- Combobox display↔canonical adapter stores canonical values only.
- Arbitrary user/entity values (names, vehicle labels, document titles) are not phrase-translated.
- Official Ukrainian output documents remain Ukrainian unless a separate explicit output mode exists.
- Cross-platform Unicode smoke and localization completeness gates are part of regression.

## Release path
- Product PR #773 → `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`.
- Publisher initially hit GitHub artifact-storage HTTP 503; no release/tag was created by failed attempts.
- Maintenance PR #776 → `c6df0135662f4bf745a408daf6395e3690a21c31`: exact-source parsing + per-artifact bounded retry.
- Final trigger PR #777 → `0b0006ab80b1c8717afb8ee7343c6053c6325b59`.
- `v10.27-r3` tag target read-back = exact product source `4a13bae…`.
- Stable/Latest remains `v10.27-r1`.

## Recovery r3 — OPEN
- Canonical Drive folder: `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj`.
- A second empty duplicate folder was renamed `34_DUPLICATE_EMPTY_2026-12-02_10.27-r3_TEST`; it is not a recovery checkpoint.
- Next: merge public recovery docs → synchronize private `profile/taxo` → populate exactly 10 standard Drive docs → 10/10 read-back → final status marker → refresh changed copies + TAXO_PROFILE → repeated 10/10 read-back.

## Next product work
No new code revision starts until r3 recovery is CLOSED / COMPLETE. Stable r1 does not move without explicit owner instruction.
