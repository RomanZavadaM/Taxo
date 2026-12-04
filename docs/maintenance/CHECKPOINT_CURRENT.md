# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r4.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r4` / `2e08336a507d2599d666b3354870964e8a7f40df` / 8 assets / prerelease=true.
- Product PR #835 → exact immutable source `2e08336a507d2599d666b3354870964e8a7f40df`.
- Exact-source START #47423273125 — **1918/1918 PASS**.
- Windows #47423273917 / Win7 #47423272451 / macOS #47423272629 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47425411982 — **SUCCESS**.
- markers: stable `10.28-r3`; full `10.28-r4`.

## r4 architecture slice
- Issue #290 behavior-preserving extraction.
- `hours_value_to_minutes`, `minutes_to_db_hours`, `minutes_hhmm`, `minutes_decimal`, `minutes_dual`, `hours_value_hhmm`, `signed_hours_hhmm` now belong to `src/taxo/duration_values.py`.
- Historical `main.<name>` access is preserved by import/re-export.
- `main.py`: 15 473 → **15 414** lines; no-growth guard = 15 414.
- New module has no Tk dependency and no import of `main`.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.

## Recovery 10.28-r4 TEST — CLOSED / COMPLETE
- Public multilingual docs sync: PR #838 → `41e5d5d98727c5464a9c1f89053e8b6f4a1aa7ca`.
- Private recovery readiness anchor: `038b6dabd1cbd41d8bc9ad831c9b3f399555fd3a`.
- Drive: `47_CURRENT_DOCS_2026-12-04_10.28-r4_TEST` / `1GKJgN-_8jv5dGNjX83tU9Sz6O2rfuRpn`.
- Exactly 10 standard recovery documents.
- Full read-back: **10/10 PASS**.
- Stable/Latest = `v10.28-r3`; Current Test = `v10.28-r4`; product source/tag/assets unchanged.
- CLOSED / COMPLETE.
- Next: fresh live backlog audit before any 10.28-r5 code.
