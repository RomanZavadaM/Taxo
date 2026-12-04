# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.28-r2.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r2`, exact immutable product source `22b0a5c01f2945b8ce6716474295a01472d2b25a`, 8 assets, prerelease=true, draft=false.
- Product PR #820 merged as exact release target `22b0a5c01f2945b8ce6716474295a01472d2b25a`; merge tree is identical to green head `bf3be0aed6bf99c3433639e3d1fcd111c2f8c23c`.
- Exact-source START — **1905/1905 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- Release-trigger PR #821 merged as `6df299eaa75643344c0fdc8259b3a26bfb82f72e`.
- Publisher #47385836304: attempt 1 hit a race while exact-source Windows push-build was still running; after it succeeded, attempt 2 SUCCESS and published the same r2 target.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.28-r2`.
- r2 scope: prepared PDF suggested filename is `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`, with `дата-невідома` fallback and no internal ID.
- PDF content, controlled revision, snapshot/provenance, catalog/store/index/registration, DB/schema, plan/fact unchanged.
- Issue #164 remains OPEN; #556 and #290 remain OPEN.

## Recovery 10.28-r2 TEST — IN PROGRESS
- Publication verified; Stable/Latest remains r4.
- Public multilingual docs/recovery synchronization is the current step.
- Next: private TAXO_PROFILE/DEVELOPMENT_LOG → separate Drive folder with exactly 10 standard recovery documents → first 10/10 → TAXO_PROFILE refresh → repeated 10/10 → final public closeout → final mirror 10/10.
- Не починати 10.28-r3 до CLOSED / COMPLETE.
