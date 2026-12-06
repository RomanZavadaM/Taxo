# HANDOFF_CURRENT — Taxo

**06.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r8. Recovery r8 TEST — IN PROGRESS.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r8`, exact immutable product source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets, prerelease=true.
- Pre-version PR #864 merged as `f38ae0d77fbeff8f2caed9a1b32f052800bd913d`.
- Candidate PR #865 final head `5decce8849db1d75b587e8d28a0c613dab4b485c`, merged as `c0c7a69a335952f893ac81ef969c40cd10e810ec`.
- Release-finalization PR #866 merged as exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`.
- Publisher-trigger PR #867 merged as release-maintenance main `8ccca867f1b850aaf7320acb733a1f3038f59c83`.
- Exact-source START #47563680029 — **1931/1931 PASS**.
- Exact-source Windows #47563680023 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source Win7 #47563680043 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source macOS #47563680025 — ARM64 + x86_64 SUCCESS.
- Test publisher #47681414488 — **SUCCESS**; release `v10.28-r8` has exactly 8 canonical assets and tag target `1c033aaacb8f725de4b4c70b57b6499303db5765`.
- `.release/full-current = 10.28-r8`; `.release/stable-current = 10.28-r3`.

## 10.28-r8 scope — Issue #556
- confirmed small-viewport clipping in **«Стан документів транспортних засобів»** is fixed by layout only;
- date/calendar, filters, summary and action controls use separate rows;
- deterministic live-Tk stress guard covers 900×540 with enlarged Tk metrics;
- this is **not** a physical Windows 150% DPI acceptance claim;
- DB/schema, plan/fact, document-expiry rules, PDF/XLSX content, filename helper, storage/backup and official forms are unchanged;
- Issue #556 remains **OPEN** for physical/manual DPI 100/125/150%, 1024×768 / 1366×768, open→change→cancel→save→reopen, keyboard/focus, scroll reachability and a common unsaved-changes policy;
- #164 and #290 were not mixed into r8.

## Recovery 10.28-r8 TEST — IN PROGRESS
- Product/release checkpoint is complete and immutable.
- Public multilingual documentation sync is being completed on `docs/10.28-r8-recovery`.
- Next: merge public docs → sync private `profile/taxo` → create separate Drive checkpoint #51 → full read-back → final public/private recovery marker.
- Stable/Latest remains `v10.28-r3`; Current Test remains `v10.28-r8`; exact product source/tag/8 assets must not change during recovery.
- Do not start a new r9 product slice before recovery closure.

## Previous recovery
- 10.28-r7 TEST recovery is **CLOSED / COMPLETE**: public #862/#863, Drive checkpoint `50_CURRENT_DOCS_2026-12-05_10.28-r7_TEST` / `1LMVJ3DwY9T9riuOs-bXAfHHOImwUD6wP`, final full 10/10 read-back PASS.
- 10.28-r6 TEST recovery is **CLOSED / COMPLETE**: public #855/#856, Drive checkpoint `49_CURRENT_DOCS_2026-12-05_10.28-r6_TEST` / `1uLIHnKruU9eOkCDHEbUKoWwlpbpNEu2S`, final 10/10 read-back PASS.
