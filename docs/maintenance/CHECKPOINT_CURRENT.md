# CHECKPOINT_CURRENT — Taxo

**08.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r5. Product is published and verified. Multilingual docs/recovery #59 are IN PROGRESS.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 clean Stable assets / prerelease=false / GitHub Latest.
- Current Test: `v10.29-r5` / exact immutable source `f56c4dce5976874676e739f78ab06ea792509819` / exactly 8 assets / prerelease=true / draft=false.
- markers: stable `10.29-r1`; full `10.29-r5`.
- Previous Stable / rollback: `v10.28-r3`.
- Publisher #48155254833 / run #155 — **SUCCESS**.

## Exact-source product gate
- START #48148907593 / run #5731 — **1983/1983 PASS**.
- Windows #48148907747 / run #3504 — **SUCCESS**; Defender + post-scan integrity PASS.
- Windows 7 #48148907497 / run #2284 — **SUCCESS**; Python 3.8 regression + Defender + integrity PASS.
- macOS #48148907534 / run #3209 — **Intel x86_64 + ARM64 SUCCESS**.

## r5 scope — Issue #290
- `parse_hours`, `duration_minutes`, `segment_duration`, `_interval_overlap_minutes` extracted from `main.py` to `src/taxo/clock_durations.py`.
- `main.py` 15 041 → **15 018** lines.
- old `main.<name>` access preserved.
- no UI/navigation, DB/schema, plan/fact, report calculation/content, storage/backup, official-form or user-data change.
- #290 remains OPEN; #164/#556 remain OPEN separately.

## Release read-back
- `v10.29-r5` tag target exactly `f56c4dce5976874676e739f78ab06ea792509819`.
- exactly 8 assets; checksum manifest present.
- Stable/Latest read-back remains `v10.29-r1`.
- r5 is not promoted automatically.

## Recovery #59 — IN PROGRESS
- Historical recovery #58 remains CLOSED / COMPLETE and immutable.
- Multilingual living docs are being synchronized.
- Create a new separate Drive folder only after docs merge, place exactly 10 standard recovery documents, then perform full source-vs-Drive exact read-back.
- Refresh private TAXO_PROFILE in the same #59 and repeat full read-back before closing.
- No Stable promotion is authorized.

## Next
Complete docs sync → Drive recovery #59 → 10/10 exact read-back → private profile refresh → public recovery-close marker.
