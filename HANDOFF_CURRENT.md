# HANDOFF_CURRENT — Taxo

**05.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r6. Recovery r6 docs/private/Drive closeout IN PROGRESS.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r6`, exact immutable product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, 8 assets, prerelease=true.
- Product PR #851 merged as `4a408a0409a55c2111016bf1cae38051d308d876`.
- Release-finalization PR #852 merged as exact product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`.
- Publisher-trigger PR #853 merged as current release-maintenance main `330c10474f96e8dddcb4a38c82c791692f472a20`.
- Exact-source START #47540355765 — **1924/1924 PASS**.
- Exact-source Windows #47540355856 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source Win7 #47540355722 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source macOS #47540355794 — Intel + ARM SUCCESS.
- Test publisher #47541771131 — **SUCCESS**; release `v10.28-r6` has exactly 8 canonical assets and tag target `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`.
- `.release/full-current = 10.28-r6`; `.release/stable-current = 10.28-r3`.

## 10.28-r6 scope — Issue #164
- one visible top-level personnel entry: **«Працівники»**;
- internal personnel navigation: **Реєстр / Планування / Табель / Звіти**;
- existing **«Графік водіїв»** remains available through **Працівники → Планування**;
- legacy/core/service routes remain present for compatibility;
- no DB/schema, plan/fact, work-time calculation, storage/backup, report-content, filename-helper or official-form change;
- Issue #164 remains OPEN for simple/advanced split, later legacy/service cleanup and manual UI acceptance.

## Recovery 10.28-r6 TEST — IN PROGRESS
- Product/release checkpoint is complete and immutable.
- Public multilingual documentation sync is in progress on the r6 docs closeout branch.
- Next: merge public docs → sync private `profile/taxo` → create separate Drive checkpoint → full read-back → mark recovery CLOSED / COMPLETE.
- Do not start 10.28-r7 product work before recovery closure.

## Previous recovery
- 10.28-r5 TEST recovery is **CLOSED / COMPLETE**: public #848/#849/#850, private anchor `ca54a5bf292f422388b47230403ffbfaf064113c`, Drive checkpoint `48_CURRENT_DOCS_2026-12-05_10.28-r5_TEST`, full 10/10 read-back PASS.
