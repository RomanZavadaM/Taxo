# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.28-r3; окремого новішого Current Test немає.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 unchanged assets / prerelease=false / GitHub Latest.
- Previous Stable / rollback: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Product PR #825 → exact immutable release target `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START **1912/1912 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Full Test publisher #47402635644 SUCCESS.
- Stable promotion PR #829 → `628720b4567133e53ea97a3f184a0cf1fbc8c617`; publisher #47406626938 SUCCESS.
- markers: stable `10.28-r3`; full `10.28-r3`.
- Existing 8 asset IDs/SHA-256 reused; no rebuild/tag move/revision reuse.

## r3 architecture slice
- Issue #290 behavior-preserving extraction.
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text` now belong to `src/taxo/route_schedule.py`.
- Historical `main.<name>` access is preserved by import/re-export.
- `main.py`: 15 580 → **15 473** lines; no-growth guard = 15 473.
- New module has no Tk dependency and no import of `main`.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Issue #290 remains OPEN for the wider modularity program.

## Recovery 10.28-r3 STABLE — FINAL MIRROR PENDING
- Private anchor: `58849995ddbc7e3da391726b44cbe365a827425d`.
- Drive: `46_CURRENT_DOCS_2026-12-04_10.28-r3_STABLE` / `128xqwFDI6zr80hFmxIb84HCiQZt9-_Qp`.
- Exactly 10 standard recovery documents.
- First read-back: **10/10 PASS**.
- Repeated read-back after TAXO_PROFILE refresh: **10/10 PASS**; one trailing Google Docs `.` artifact was detected, removed and rechecked rather than ignored.
- After this public checkpoint merges: same-folder final mirror/read-back of changed public recovery files + TAXO_PROFILE.
- CLOSED / COMPLETE only after that final 10/10.
- No 10.28-r4 before closeout.
