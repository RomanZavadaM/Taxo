# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.27-r4; Current Test v10.28-r2.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.28-r2` / `22b0a5c01f2945b8ce6716474295a01472d2b25a` / 8 assets / prerelease=true / draft=false.
- Product PR #820 → exact release target `22b0a5c01f2945b8ce6716474295a01472d2b25a`; green head tree identical.
- Exact-source START 1905/1905 PASS; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- Release trigger #821 → `6df299eaa75643344c0fdc8259b3a26bfb82f72e`; publisher #47385836304 attempt 2 SUCCESS.
- markers: stable `10.27-r4`; full `10.28-r2`.

## r2 functional slice
- Prepared PDF suggested filename no longer contains internal document ID suffix.
- New format: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`.
- Legacy/invalid time fallback: `дата-невідома`.
- PDF content, controlled revision, snapshot/provenance, catalog/store/index, DB/schema, plan/fact unchanged.
- Issue #164 remains OPEN.

## Recovery 10.28-r2 TEST — IN PROGRESS
- Publication verified; Stable/Latest remains v10.27-r4.
- Public multilingual docs synchronization in progress.
- Next: private profile/history and separate exactly-10 Drive checkpoint with first/repeated/final 10/10 read-backs.
