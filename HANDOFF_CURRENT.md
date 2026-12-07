# HANDOFF_CURRENT — Taxo

**07.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r10. Recovery r10 TEST — CLOSED / COMPLETE.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r10`, exact immutable product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 canonical assets, prerelease=true.
- Pre-version PR #877 merged as `36572691d442ae637a77686e78dfc8e4330b38f2`.
- Candidate PR #878 final head `b4facfa2f680216590316eaab3bf00f6fd34f452`, merged as `f8ed37bb4faa9531a3e507d576e63ad33c242bc5`.
- Release-finalization PR #879 merged as exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`.
- Exact-source START #47786821260 — **1944/1944 PASS**.
- Exact-source Windows #47786821269 / Win7 #47786821231 / macOS #47786821243 — **SUCCESS**; Windows/Win7 Defender + post-scan integrity PASS.
- Publisher-trigger PR #880 merged as `c5eb89346d1ed2582843419f802968817156adef`; publisher #47789161383 — **SUCCESS**.
- Public multilingual docs foundation PR #881 merged as `0881897a2eb32591b11c2a7bc641b57c62318c94`.
- `.release/full-current = 10.28-r10`; `.release/stable-current = 10.28-r3`.

## 10.28-r10 scope — Issue #290
- `_merge_dt_intervals` + `_subtract_dt_intervals` moved from `main.py` to `src/taxo/datetime_intervals.py`;
- `main.py`: 15 172 → **15 141** lines;
- historical `main.<name>` access preserved by import/re-export;
- no UI/business behavior, DB/schema, plan/fact, attestation rules, storage/backup or official-form change;
- Issue #290 remains **OPEN**; #164/#556 remain separate.

## Recovery 10.28-r10 TEST — CLOSED / COMPLETE
- Public docs foundation: PR #881 → `0881897a2eb32591b11c2a7bc641b57c62318c94`.
- Private readiness source used for repeated Drive verification: `f826eecd992bccd73cd479d6aa92ac1d60ed22b4`.
- Drive checkpoint #53: `53_CURRENT_DOCS_2026-12-07_10.28-r10_TEST` / `1IGk0BlCvTibU6vFCu7pmCQ16AMCvuWRh`; historical #52 was not modified.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**; TAXO_PROFILE **151/151**, WORKLOG **2388/2388** non-empty paragraphs.
- Recovery status is **CLOSED / COMPLETE**.
- Required next operation is mirror verification only: refresh HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE in the same #53 folder and run final full 10/10 read-back.
- No 10.29-r1 product work has been started by this closeout.

## Previous recovery
- 10.28-r9 TEST — **CLOSED / COMPLETE**; public #874/#875; Drive #52; final 10/10 PASS.
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive #50; final 10/10 PASS.
