# HANDOFF_CURRENT — Taxo

**06.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r9. Recovery r9 TEST — CLOSED / COMPLETE.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r9`, exact immutable product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true.
- Architecture PR #870 merged as `4afb05cec2d15d982b3e38a370d5cdd83ca73e7d`.
- Candidate PR #871 final head `8bc7e47c8636e76019b6466e038fa020e6f8b625`, merged as `5901c0f63e131094ea076044d93cf5cf1c5fd9fa`.
- Release-finalization PR #872 merged as exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`.
- Publisher-trigger PR #873 merged as `4a3ccc704a3b21a141943d54011e5ababc007edd`.
- Exact-source START #47689400026 — **1938/1938 PASS**.
- Exact-source Windows #47689400004 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source Win7 #47689399986 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source macOS #47689399989 — ARM64 + x86_64 SUCCESS.
- Test publisher #47690626094 — **SUCCESS**; `v10.28-r9` has exactly 8 canonical assets and tag target `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`.
- `.release/full-current = 10.28-r9`; `.release/stable-current = 10.28-r3`.

## 10.28-r9 scope — Issue #290
- 12 pure worklog segment normalization/integrity helpers moved from `main.py` to `src/taxo/worklog_segments.py`;
- historical `main.<name>` / `core.<name>` access remains by import/re-export;
- `main.py`: 15 414 → **15 172** lines;
- new module has no Tk, SQL, workspace paths or import of `main`;
- no DB/schema, plan/fact, UI, storage/backup, official-form or user-behavior change;
- Issue #290 remains **OPEN**; #164/#556 were not mixed.

## Recovery 10.28-r9 TEST — CLOSED / COMPLETE
- Product/release checkpoint is immutable: `v10.28-r9`, exact source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true.
- Public multilingual docs foundation: PR #874 → `9dbb0ec2b201fa742bf0b566619cff61616aaea3`.
- Private readiness source: `01ed0dbf2facb41205334e18e8f6023a86688ca2`.
- Drive checkpoint #52: `52_CURRENT_DOCS_2026-12-06_10.28-r9_TEST` / `12X2sLDIv8wgPMOlCR2Eg5uNKf6LrGKlR`; historical #51 was not modified.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**; readiness TAXO_PROFILE refresh is exact **154/154** and WORKLOG remains **2371/2371** non-empty paragraphs.
- Stable/Latest remains `v10.28-r3`; Current Test remains `v10.28-r9`; product source/tag/8 assets unchanged during recovery.
- Recovery is **CLOSED / COMPLETE**.
- Same-folder post-marker refresh of HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE is complete.
- Final full source-vs-Drive read-back: **10/10 PASS**; final TAXO_PROFILE mirror: **159/159 PASS**.
- Recovery remains **CLOSED / COMPLETE**; product source/tag/8 assets are unchanged.
- Next safe product step: fresh live backlog audit and one bounded `10.28-r10` slice. No r10 product work has been started yet.

## Previous recovery
### 10.28-r8 TEST — CLOSED / COMPLETE
- Product/release checkpoint is immutable: `v10.28-r8`, exact source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets, prerelease=true.
- Public multilingual docs foundation: PR #868 → `3ed1950aba37bb499330e3f72be575514d73ffb9`.
- Private readiness source: `95d1db52411b1ed5088102ec2b8faa2e6acceec3`.
- Drive checkpoint #51: `51_CURRENT_DOCS_2026-12-06_10.28-r8_TEST` / `1QXtixFs0tGFm6VD6cinkv0RZaH6Pxgkk`; historical #50 was not modified.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- Repeated full read-back after TAXO_PROFILE refresh: **10/10 PASS**; readiness TAXO_PROFILE refresh is exact **153/153** and WORKLOG remains **2351/2351** non-empty paragraphs.
- Stable/Latest remains `v10.28-r3`; Current Test remains `v10.28-r8`; product source/tag/8 assets unchanged during recovery.
- Recovery is **CLOSED / COMPLETE**.
- Required next: same-folder post-marker refresh of HANDOFF_CURRENT / PROJECT_STATE / WORKLOG / CHECKPOINT_CURRENT plus TAXO_PROFILE, then final full 10/10 mirror verification. This is mirror verification only and does not reopen recovery.
- No r9 product work is started by this closeout.

## Previous recovery
- 10.28-r7 TEST recovery is **CLOSED / COMPLETE**: public #862/#863, Drive checkpoint `50_CURRENT_DOCS_2026-12-05_10.28-r7_TEST` / `1LMVJ3DwY9T9riuOs-bXAfHHOImwUD6wP`, final full 10/10 read-back PASS.
- 10.28-r6 TEST recovery is **CLOSED / COMPLETE**: public #855/#856, Drive checkpoint `49_CURRENT_DOCS_2026-12-05_10.28-r6_TEST` / `1uLIHnKruU9eOkCDHEbUKoWwlpbpNEu2S`, final 10/10 read-back PASS.
