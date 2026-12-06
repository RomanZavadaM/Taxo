# CHECKPOINT_CURRENT — Taxo

**06.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r9. Recovery r9 closeout IN PROGRESS.**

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

## Recovery 10.28-r9 TEST — IN PROGRESS
- Public multilingual docs closeout is in progress.
- Next: private `profile/taxo` sync → Drive checkpoint #52 → full read-back → final marker.
- Product source/tag/8 assets must remain unchanged.
- No r10 product work before closure.

## Previous recovery
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive #50; final 10/10 PASS.
