# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.28-r1.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r1`, exact immutable product source `170a7fa48aabf40c2707aca0d5c604034f62b1a8`, 8 assets, prerelease=true, draft=false.
- Product PR #815 merged as exact release target `170a7fa48aabf40c2707aca0d5c604034f62b1a8`.
- Exact-source START — **1904/1904 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Defender/integrity PASS.
- Release-trigger PR #816 merged as `654572ca4e2d9e16454a60ae2b91bcd751659669`; publisher #47368111404 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.28-r1`.
- r1 scope: prepared-DOCX suggested filename no longer exposes internal snapshot ID; format is `<title>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`, with `дата-невідома` fallback.
- Snapshot/provenance, store/index/catalog/registration, DB/schema, plan/fact and DOCX content unchanged.
- Issue #164 remains OPEN; #556 and #290 remain OPEN.

## Recovery 10.28-r1 TEST — CLOSED / COMPLETE
- Public multilingual docs/recovery foundation PR #817 merged as `e2ffc6e6f2c2f1a1947d33b3c00515affe06a2f7`.
- Final public recovery checkpoint PR #818 merged as `464d865254dbe5af58f89bbcacaa584b007d7d33`.
- Private TAXO_PROFILE/DEVELOPMENT_LOG synchronized.
- Drive checkpoint: `43_CURRENT_DOCS_2026-12-04_10.28-r1_TEST` / `1xOj2HknJN0jDUZZ4DRMEaFdZorL4Zo3j`.
- Exactly 10 standard recovery documents.
- First full read-back: **10/10 PASS**.
- TAXO_PROFILE refresh + repeated full read-back: **10/10 PASS**.
- Required final same-folder mirror after PR #818: **10/10 PASS**.
- Recovery `10.28-r1 TEST` is **CLOSED / COMPLETE**.
- Next: fresh live backlog audit before any 10.28-r2 code.
