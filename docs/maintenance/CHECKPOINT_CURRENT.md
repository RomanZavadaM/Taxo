# CHECKPOINT_CURRENT — Taxo

**10.12.2026 — Current Test 10.29-r8 published / exact-source GREEN; recovery #62 IN PROGRESS.**

## Release state
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`; 8 clean Stable assets; unchanged.
- Current Test: `v10.29-r8`, exact source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; exactly 8 assets; prerelease=true.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r1`.

## Product proof
- START #48562874685 — **2007/2007 PASS**.
- Windows #48562874825 / Windows 7 #48562874697 / macOS #48562874746 — SUCCESS.
- Windows/Win7 Defender + integrity — PASS.
- Publisher #48566023401 / run #158 — SUCCESS.
- Issue #290 bounded extraction: `schedule_audit_day_status_text` → `src/taxo/schedule_audit_values.py`; `main.py` 14 968 → 14 957; behavior unchanged.

## Recovery #62 — IN PROGRESS
- Exactly 105 living docs are being synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN.
- Next: merge/validate docs-only change, then create `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` with exactly 10 standard recovery documents.
- Required: first source-vs-Drive **10/10 exact** → private TAXO_PROFILE refresh → repeated **10/10 exact** → public CLOSED marker → final same-folder mirror/read-back evidence.
- Historical #61 remains immutable.
- No Stable promotion and no next product-code revision before recovery #62 closes.
