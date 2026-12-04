# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.28-r3.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r3`, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=true, draft=false.
- Product PR #825 merged as exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START — **1912/1912 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Release-trigger PR #826 merged as `8d79a97e5ac0ffb81d7af3afaa80dcf455768555`; publisher #47402635644 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.28-r3`.
- r3 scope: `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text` moved from `main.py` to pure `src/taxo/route_schedule.py`.
- Historical `main.<name>` access remains through import/re-export; `main.py` 15 580 → 15 473 lines.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Issue #164 remains OPEN; #556 and #290 remain OPEN.

## Recovery 10.28-r3 TEST — IN PROGRESS
- Publication verified; Stable/Latest remains `v10.27-r4`.
- Public multilingual docs/recovery synchronization is the current step.
- Next: private `TAXO_PROFILE.md` / `taxo-history/DEVELOPMENT_LOG.md` → Drive checkpoint №45 with exactly 10 standard documents → first 10/10 → profile refresh → repeated 10/10 → final public checkpoint → final same-folder mirror/read-back → CLOSED / COMPLETE.
- Не починати 10.28-r4 до CLOSED / COMPLETE.
