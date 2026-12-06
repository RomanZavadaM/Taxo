# CHECKPOINT_CURRENT — Taxo

**06.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r9. Recovery r9 TEST — CLOSED / COMPLETE.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r9` / `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2` / 8 assets / prerelease=true.
- Architecture PR #870 → `4afb05cec2d15d982b3e38a370d5cdd83ca73e7d`.
- Candidate PR #871 final head `8bc7e47c8636e76019b6466e038fa020e6f8b625` → merge `5901c0f63e131094ea076044d93cf5cf1c5fd9fa`.
- Release-finalization PR #872 → exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`.
- Publisher trigger PR #873 → `4a3ccc704a3b21a141943d54011e5ababc007edd`.
- START #47689400026 — **1938/1938 PASS**.
- Windows #47689400004 / Win7 #47689399986 / macOS #47689399989 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47690626094 — **SUCCESS**.
- markers: stable `10.28-r3`; full `10.28-r9`.

## r9 architecture slice — Issue #290
- 12 pure worklog segment helpers extracted to `src/taxo/worklog_segments.py`;
- `main.py` 15 414 → 15 172 lines;
- no UI/business/DB/storage/official-form change;
- #290 remains OPEN.

## Recovery 10.28-r9 TEST — CLOSED / COMPLETE
- Public docs foundation: #874 → `9dbb0ec2b201fa742bf0b566619cff61616aaea3`.
- Private readiness source: `01ed0dbf2facb41205334e18e8f6023a86688ca2`.
- Drive #52: `52_CURRENT_DOCS_2026-12-06_10.28-r9_TEST` / `12X2sLDIv8wgPMOlCR2Eg5uNKf6LrGKlR`; exactly 10 standard documents.
- First full read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**; readiness profile exact **154/154**, WORKLOG **2371/2371**.
- Stable/Latest = `v10.28-r3`; Current Test = `v10.28-r9`; product source/tag/8 assets unchanged.
- Recovery status: **CLOSED / COMPLETE**.
- Same-folder post-marker refresh is complete.
- Final full source-vs-Drive read-back: **10/10 PASS**; final TAXO_PROFILE mirror: **159/159 PASS**.
- Recovery remains **CLOSED / COMPLETE**; product source/tag/8 assets are unchanged.
- Next safe product step: fresh live backlog audit and one bounded `10.28-r10` slice. No r10 product work has been started yet.

## Previous recovery
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive #50; final 10/10 PASS.
