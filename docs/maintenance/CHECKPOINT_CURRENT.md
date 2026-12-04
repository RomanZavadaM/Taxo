# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r4.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r4` / `2e08336a507d2599d666b3354870964e8a7f40df` / 8 assets / prerelease=true.
- Product PR #835 → exact immutable product source `2e08336a507d2599d666b3354870964e8a7f40df`.
- Green candidate tree and merged product tree identical: `28c39603a856096040b260b357a3ba27d5568fe8`.
- Exact-source START #47423273125 — **1918/1918 PASS**.
- Windows #47423273917; Win7 #47423272451; macOS Intel+ARM #47423272629 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity PASS.
- Release-trigger PR #836 → `02c7f7af401ed3d749bb4575be36d48c350922e2`; publisher #47425411982 SUCCESS.
- markers: stable `10.28-r3`; full `10.28-r4`.

## r4 architecture slice
- `hours_value_to_minutes`, `minutes_to_db_hours`, `minutes_hhmm`, `minutes_decimal`, `minutes_dual`, `hours_value_hhmm`, `signed_hours_hhmm` now belong to `src/taxo/duration_values.py`.
- Historical `main.<name>` access preserved by import/re-export.
- `main.py`: 15 473 → **15 414**; no-growth guard = 15 414.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.

## Recovery 10.28-r4 TEST — IN PROGRESS
- Public multilingual docs synchronization is in progress.
- Private profile/history and a new separate exactly-10 Drive TEST checkpoint are still required.
- No 10.28-r5 product code before CLOSED / COMPLETE.
