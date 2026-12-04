# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r4.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r4`, exact immutable product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets, prerelease=true.
- Product PR #835 merged as `2e08336a507d2599d666b3354870964e8a7f40df`; merged tree identical to green candidate tree.
- Exact-source START #47423273125 — **1918/1918 PASS**.
- Exact-source Windows #47423273917, Win7 #47423272451, macOS #47423272629 — **SUCCESS**.
- Windows / Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47425411982 — **SUCCESS**; tag target = `2e08336a507d2599d666b3354870964e8a7f40df`.
- `.release/stable-current = 10.28-r3`; `.release/full-current = 10.28-r4`.
- r4: 7 duration-value helpers moved from `main.py` to `src/taxo/duration_values.py`; `main.py` 15 473 → **15 414**.
- No r4 UI/business, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Issues #164, #556, #290 remain OPEN; #290 is the active architecture line.

## Recovery 10.28-r4 TEST — IN PROGRESS
- Public product/release is complete and immutable.
- Living documentation is being synchronized across uk/en/de/es/fr/ko/ja/zh-CN.
- Next required actions: finish public docs → sync private `profile/taxo` → create separate Drive checkpoint #47 → full read-back → mark recovery CLOSED / COMPLETE.
- **Stop-rule:** no 10.28-r5 product code before this recovery is CLOSED / COMPLETE.
