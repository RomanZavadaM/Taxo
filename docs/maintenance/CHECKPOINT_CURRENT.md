# CHECKPOINT_CURRENT — Taxo

**10.12.2026 — Current Test 10.29-r8 published / exact-source GREEN; recovery #62 CLOSED / COMPLETE.**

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

## Recovery #62 — CLOSED / COMPLETE
- Docs PR #935 merged as `b5e9d36815ce3448a0d2ef194c9b6a8e5e6a2701`; exactly 105 living Markdown files synchronized; validation #48601145252 SUCCESS.
- Drive checkpoint: `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` / `1fgwniOwr8AgFfc9FZ8SSwR32clGWN95g`; exactly 10 standard documents; historical #61 unchanged.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- Private TAXO_PROFILE refreshed from first-pass record; repeated full read-back: **10/10 exact PASS**.
- Repeated counts: profile 573/573; HANDOFF 23/23; PROJECT_STATE 541/541; WORKLOG 2587/2587; CHECKPOINT 18/18; RELEASE_INDEX 127/127; PRODUCT_STATUS 326/326; START 89/89; README 296/296; storage/AI 274/274.
- This public marker closes recovery. After merge, same-folder refresh and final 10/10 read-back are evidence only.
- No Stable promotion.
