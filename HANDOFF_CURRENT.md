# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.28-r3; окремого новішого Current Test немає.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unchanged assets, prerelease=false, GitHub Latest.
- Previous Stable / rollback: `v10.27-r4`.
- Product PR #825 / exact release target: `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START — **1912/1912 PASS**; Windows/Win7/macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Full Test publisher #47402635644 SUCCESS.
- Stable promotion PR #829 merged as `628720b4567133e53ea97a3f184a0cf1fbc8c617`; publisher #47406626938 SUCCESS.
- `.release/stable-current = 10.28-r3`; `.release/full-current = 10.28-r3`.
- 8 release asset IDs/SHA-256 unchanged across promotion; tag/product source were not moved.
- Issue #164 remains OPEN; #556 and #290 remain OPEN.

## Recovery 10.28-r3 STABLE — FINAL MIRROR PENDING
- Public Stable promotion and complete 105-file documentation sync are merged.
- Private profile/history anchor: `58849995ddbc7e3da391726b44cbe365a827425d`.
- Canonical Drive checkpoint: `46_CURRENT_DOCS_2026-12-04_10.28-r3_STABLE` / `128xqwFDI6zr80hFmxIb84HCiQZt9-_Qp`.
- Folder contains exactly 10 standard recovery documents.
- First full Drive read-back: **10/10 PASS**.
- After refreshing TAXO_PROFILE in the same folder, repeated full read-back: **10/10 PASS**. A trailing Google Docs `.` artifact was detected as 9/10, removed, then the repeated check passed 10/10.
- Next and only allowed action: after this public checkpoint merges, refresh the changed public recovery copies + TAXO_PROFILE in the same folder and run the required final 10/10 mirror. Only then mark CLOSED / COMPLETE.
- Не починати 10.28-r4 до CLOSED / COMPLETE.
