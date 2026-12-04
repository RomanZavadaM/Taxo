# CHECKPOINT_CURRENT — Taxo

**04.12.2026 — Stable/Latest v10.27-r4; Current Test v10.28-r1.**

## Exact anchors
- Stable: `v10.27-r4` / `10ee33ff66d8f79757ab40291ea7f709951421bb` / 8 assets / GitHub Latest.
- Current Test: `v10.28-r1` / `170a7fa48aabf40c2707aca0d5c604034f62b1a8` / 8 assets / prerelease=true / draft=false.
- Product PR #815 → exact release target `170a7fa48aabf40c2707aca0d5c604034f62b1a8`.
- Exact-source START 1904/1904 PASS; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- Release trigger #816 → `654572ca4e2d9e16454a60ae2b91bcd751659669`; publisher #47368111404 SUCCESS.
- markers: stable `10.27-r4`; full `10.28-r1`.

## r1 functional slice
- Prepared DOCX suggested filename no longer contains internal snapshot ID.
- New format: `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`.
- Legacy/invalid time fallback: `дата-невідома`.
- Both export screens use verified snapshot `created_at + edit_revision`.
- Snapshot/provenance, store/index/catalog, DB/schema, plan/fact and DOCX content unchanged.
- Issue #164 remains OPEN.

## Recovery 10.28-r1 TEST — CLOSED / COMPLETE
- Publication verified; Stable/Latest remains v10.27-r4.
- Public docs foundation: PR #817 → `e2ffc6e6f2c2f1a1947d33b3c00515affe06a2f7`.
- Final public checkpoint: PR #818 → `464d865254dbe5af58f89bbcacaa584b007d7d33`.
- Private profile/history synchronized.
- Drive: `43_CURRENT_DOCS_2026-12-04_10.28-r1_TEST` / `1xOj2HknJN0jDUZZ4DRMEaFdZorL4Zo3j`; exactly 10 standard documents.
- First full 10/10 PASS.
- TAXO_PROFILE refresh + repeated full 10/10 PASS.
- Required final same-folder mirror after PR #818: 10/10 PASS.
- Recovery 10.28-r1 TEST is CLOSED / COMPLETE.
- Next action: fresh live backlog audit before 10.28-r2.
