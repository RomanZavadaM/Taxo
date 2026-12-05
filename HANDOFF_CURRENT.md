# HANDOFF_CURRENT — Taxo

**05.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r7. Recovery r7 TEST — CLOSED / COMPLETE.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r7`, exact immutable product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets, prerelease=true.
- Pre-version product PR #857 merged as `35e5ce441df52339f11d4911e7705904b19d06b4`.
- Candidate PR #858 merged as `75f8683ecbd6583f186147134fa430f47fa27825`.
- Release-finalization PR #859 merged as exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.
- Publisher-trigger PR #861 merged as release-maintenance main `50addf806100dd97261f21e7b827ecf1eca3985f`.
- Exact-source START #47548536547 — **1929/1929 PASS**.
- Exact-source Windows #47548536597 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source Win7 #47548536613 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source macOS #47548536540 — Intel + ARM SUCCESS.
- Test publisher #47552575001 — **SUCCESS**; release `v10.28-r7` has exactly 8 canonical assets and tag target `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.
- `.release/full-current = 10.28-r7`; `.release/stable-current = 10.28-r3`.

## 10.28-r7 scope — Issue #164
- menu **«Розділи»** now exposes one canonical ordinary personnel route: **Працівники → Реєстр**;
- duplicate ordinary section entries **«Табель»** and **«Графік водіїв»** are removed from that menu only;
- sidebar r6 contract remains: **Працівники → Реєстр / Планування / Табель / Звіти**, driver schedule through **Працівники → Планування**;
- legacy/core/service tabs and callbacks remain present for compatibility;
- no DB/schema, plan/fact, work-time calculation, storage/backup, report-content, filename-helper or official-form change;
- Issue #164 remains OPEN for simple/advanced split, later legacy/service cleanup and manual UI acceptance;
- #556 and #290 were not mixed into r7.

## Recovery 10.28-r7 TEST — CLOSED / COMPLETE
- Public multilingual documentation foundation: PR #862 → `7a2774111074a3f5f57c6a7aabe0f99e68a0e834`.
- Private recovery readiness anchor after repeated Drive verification: `0a1e325841b129a84e8c94223852a514f5b39670`.
- Drive checkpoint: `50_CURRENT_DOCS_2026-12-05_10.28-r7_TEST` / `1LMVJ3DwY9T9riuOs-bXAfHHOImwUD6wP`.
- Folder contains exactly 10 standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- After TAXO_PROFILE refresh, repeated full read-back: **10/10 PASS**; TAXO_PROFILE **160/160**, WORKLOG **2329/2329** non-empty paragraphs.
- Stable/Latest remains `v10.28-r3`; Current Test remains `v10.28-r7`; exact product source/tag/8 assets unchanged during recovery.
- Recovery is **CLOSED / COMPLETE**.
- Required next: same-folder post-marker refresh of changed public recovery documents plus TAXO_PROFILE, then final full 10/10 mirror verification. This verification does not reopen recovery.
- No 10.28-r8 product work started during closeout.

## Previous recovery
- 10.28-r6 TEST recovery is **CLOSED / COMPLETE**: public #855/#856, private final anchor `a0a84c7eb77af38df17a1050b2569f9e7f7fc135`, Drive checkpoint `49_CURRENT_DOCS_2026-12-05_10.28-r6_TEST` / `1uLIHnKruU9eOkCDHEbUKoWwlpbpNEu2S`, final 10/10 read-back and TAXO_PROFILE 159/159 PASS.
- 10.28-r5 TEST recovery is **CLOSED / COMPLETE**: public #848/#849/#850, private anchor `ca54a5bf292f422388b47230403ffbfaf064113c`, Drive checkpoint `48_CURRENT_DOCS_2026-12-05_10.28-r5_TEST`, full 10/10 read-back PASS.
