# HANDOFF_CURRENT — Taxo

**07.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r10. Recovery r10 TEST — IN PROGRESS.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r10`, exact immutable product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 canonical assets, prerelease=true.
- Pre-version PR #877 merged as `36572691d442ae637a77686e78dfc8e4330b38f2`; final pre-version head `33f00811d09a3d2b164dd0b5d1f529c305ee5393`.
- Candidate PR #878 final head `b4facfa2f680216590316eaab3bf00f6fd34f452`, merged as `f8ed37bb4faa9531a3e507d576e63ad33c242bc5`.
- Release-finalization PR #879 merged as exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`.
- Exact-source START #47786821260 — **1944/1944 PASS**.
- Exact-source Windows #47786821269 / Win7 #47786821231 / macOS #47786821243 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**; macOS ARM64 + x86_64 SUCCESS.
- Publisher-trigger PR #880 merged as `c5eb89346d1ed2582843419f802968817156adef`; publisher #47789161383 — **SUCCESS**.
- `.release/full-current = 10.28-r10`; `.release/stable-current = 10.28-r3`.
- Open product issues remain separate: #164, #290, #556.

## 10.28-r10 scope — Issue #290
- `_merge_dt_intervals` + `_subtract_dt_intervals` moved from `main.py` to `src/taxo/datetime_intervals.py`;
- historical `main.<name>` access preserved by import/re-export;
- `main.py`: 15 172 → **15 141** lines;
- new module has no Tk, SQL, workspace paths, mutable application state or import of `main`;
- no UI/business behavior, DB/schema, plan/fact, attestation rules, storage/backup or official-form change;
- Issue #290 remains **OPEN**.

## Recovery 10.28-r10 TEST — IN PROGRESS
- Product release is published and immutable.
- Public multilingual documentation foundation is being synchronized across uk/en/de/es/fr/ko/ja/zh-CN.
- Historical Drive checkpoint #52 must not be modified.
- Next recovery checkpoint: new separate `53_CURRENT_DOCS_2026-12-07_10.28-r10_TEST` with exactly 10 standard documents and full source-vs-Drive **10/10** read-back.
- No 10.29-r1 product work before recovery is CLOSED / COMPLETE.

## Previous recovery
- 10.28-r9 TEST — **CLOSED / COMPLETE**; public #874/#875; Drive #52; final 10/10 PASS.
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive #50; final 10/10 PASS.
