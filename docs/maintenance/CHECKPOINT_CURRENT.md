# CHECKPOINT_CURRENT — Taxo

**07.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r10. Recovery r10 TEST — CLOSED / COMPLETE.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r10` / `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb` / 8 assets / prerelease=true.
- Pre-version PR #877 → merge `36572691d442ae637a77686e78dfc8e4330b38f2`.
- Candidate PR #878 final head `b4facfa2f680216590316eaab3bf00f6fd34f452` → merge `f8ed37bb4faa9531a3e507d576e63ad33c242bc5`.
- Release-finalization PR #879 → exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`.
- START #47786821260 — **1944/1944 PASS**.
- Windows #47786821269 / Win7 #47786821231 / macOS #47786821243 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**; macOS ARM64 + x86_64 SUCCESS.
- Publisher trigger PR #880 → `c5eb89346d1ed2582843419f802968817156adef`; publisher #47789161383 — **SUCCESS**.
- markers: stable `10.28-r3`; full `10.28-r10`.

## r10 architecture slice — Issue #290
- `_merge_dt_intervals` + `_subtract_dt_intervals` extracted to `src/taxo/datetime_intervals.py`;
- `main.py` 15 172 → 15 141 lines;
- no UI/business/DB/schema/plan-fact/attestation/storage/official-form change;
- #290 remains OPEN; #164/#556 remain separate.

## Recovery 10.28-r10 TEST — CLOSED / COMPLETE
- Public docs foundation: #881 → `0881897a2eb32591b11c2a7bc641b57c62318c94`.
- Private readiness source used for repeated Drive verification: `f826eecd992bccd73cd479d6aa92ac1d60ed22b4`.
- Drive #53: `53_CURRENT_DOCS_2026-12-07_10.28-r10_TEST` / `1IGk0BlCvTibU6vFCu7pmCQ16AMCvuWRh`; exactly 10 standard documents; historical #52 unchanged.
- First full read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**; TAXO_PROFILE **151/151**, WORKLOG **2388/2388**.
- Stable/Latest = `v10.28-r3`; Current Test = `v10.28-r10`; product source/tag/8 assets unchanged.
- Recovery status: **CLOSED / COMPLETE**.
- Required same-folder post-marker refresh/final 10/10 is mirror verification only.

## Previous recovery
- 10.28-r9 TEST — **CLOSED / COMPLETE**; public #874/#875; Drive #52; final 10/10 PASS.
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive #50; final 10/10 PASS.
