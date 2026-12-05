# CHECKPOINT_CURRENT — Taxo

**05.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r5.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r5` / `0e225accbfcf37a19fffc6e6608a8e1e351967e7` / 8 assets / prerelease=true.
- Product PR #843 merged as `7619b26772fde44ea2388252645b953199b9ef8d`.
- Release-finalization PR #844 → exact source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`.
- START #47531133928 — **1918/1918 PASS**.
- Windows #47531133919 / Win7 #47531133894 / macOS #47531133896 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47532974349 — **SUCCESS**.
- markers: stable `10.28-r3`; full `10.28-r5`.

## r5 UX slice — Issue #164
- P-5: format selector + one `Зберегти…` + one `Відкрити останній`.
- Vehicle document report: format selector + one `Зберегти…`.
- Selected-person / legacy work report bars: format selector + one `Зберегти…`.
- Control №340 terminology normalized.
- No calculations/content, DB/schema, plan/fact, storage/backup, filename-helper or navigation-route change.
- Duplicate navigation cleanup remains OPEN for a separate revision.

## Recovery 10.28-r5 TEST — CLOSED / COMPLETE
- Public multilingual docs sync: #848 → `1c68cd63c0764b4775d09c0046dec02cf1e26ec3`; storage-status correction #849 → `43de69aaf3df31cc513aa23f9075b93bde94e6bb`.
- Private recovery readiness anchor: `ca54a5bf292f422388b47230403ffbfaf064113c`.
- Drive: `48_CURRENT_DOCS_2026-12-05_10.28-r5_TEST` / `1Cqme8-_SuW9iqMYzIDlsZMu0a5vo8llG`.
- Exactly 10 standard recovery documents.
- Full read-back: **10/10 PASS**.
- Stable/Latest = `v10.28-r3`; Current Test = `v10.28-r5`; exact product source/tag/assets unchanged.
- CLOSED / COMPLETE.
- Next: fresh live audit before any 10.28-r6 code.
