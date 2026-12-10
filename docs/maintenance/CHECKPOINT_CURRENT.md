# CHECKPOINT_CURRENT — Taxo

**10.12.2026 — Stable/Latest 10.29-r8 promoted successfully; Stable documentation/recovery #63 IN PROGRESS.**

## Release state
- Stable/Latest: `v10.29-r8`, exact source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; exactly 8 clean Stable assets; prerelease=false; GitHub Latest.
- Previous Stable / rollback: `v10.29-r1`.
- Newer Current Test: none.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r8`.

## Product proof
- Exact-source START #48562874685 — **2007/2007 PASS**.
- Windows #48562874825 / Windows 7 #48562874697 / macOS #48562874746 — SUCCESS.
- Windows/Win7 Defender + integrity — PASS.
- Current Test publisher #48566023401 / run #158 — SUCCESS.
- Stable PR #937 full gate: START #48629739374, Windows #48629739430, Win7 #48629739373, macOS #48629739584 — SUCCESS; Defender/integrity PASS.
- Stable PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`.
- Stable publisher #48631111429 / run #159 — SUCCESS.
- No rebuild/tag move; 7 package assets retained asset ID/SHA-256; checksum manifest regenerated only for clean Stable filenames.

## Stable recovery #63 — IN PROGRESS
- Exactly 105 living docs are being synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Next: merge docs-only change, create `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` with exactly 10 standard recovery documents.
- Required: first source-vs-Drive **10/10 exact** → private TAXO_PROFILE refresh → repeated **10/10 exact** → public CLOSED marker → final same-folder **10/10 exact**.
- Historical Test recovery #62 remains immutable.
- No next product revision before Stable recovery #63 closes.
