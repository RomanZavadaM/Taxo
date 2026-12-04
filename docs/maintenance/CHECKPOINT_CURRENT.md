# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.27-r4; Current Test v10.28-r3.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=true / draft=false.
- Product PR #825 → exact immutable release target `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START **1912/1912 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Release trigger #826 → `8d79a97e5ac0ffb81d7af3afaa80dcf455768555`; publisher #47402635644 SUCCESS.
- markers: stable `10.27-r4`; full `10.28-r3`.

## r3 architecture slice
- Issue #290 behavior-preserving extraction.
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text` now belong to `src/taxo/route_schedule.py`.
- Historical `main.<name>` access is preserved by import/re-export.
- `main.py`: 15 580 → **15 473** lines; no-growth guard = 15 473.
- New module has no Tk dependency and no import of `main`.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Issue #290 remains OPEN for the wider modularity program.

## Recovery 10.28-r3 TEST — IN PROGRESS
- Publication verified; Stable/Latest remains v10.27-r4.
- Public multilingual docs synchronization is in progress.
- Next: private profile/history and separate Drive checkpoint №45 with exactly 10 standard recovery documents, first/repeated/final read-backs.
- No 10.28-r4 code before recovery is CLOSED / COMPLETE.
