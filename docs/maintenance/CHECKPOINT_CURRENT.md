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

## Recovery 10.28-r2 TEST — CLOSED / COMPLETE
- Publication verified; Stable/Latest remains v10.27-r4.
- Public docs foundation: PR #822 → `415862a474e867ed527d2a700f26f983dfa656d7`.
- Final public checkpoint: PR #823 → `eac20ad56c3e73b0fbb05d142f18cfd9eefd5530`.
- Private profile/history synchronized.
- Drive: `44_CURRENT_DOCS_2026-12-04_10.28-r2_TEST` / `1wxauEKo7mNp7Oi58IGXLEqF6cDO6uE9D`; exactly 10 standard documents.
- First full 10/10 PASS.
- TAXO_PROFILE refresh + repeated full 10/10 PASS.
- Required final same-folder mirror after PR #823: 10/10 PASS.
- Recovery 10.28-r2 TEST is CLOSED / COMPLETE.
- Next action: fresh live backlog audit before 10.28-r3.
