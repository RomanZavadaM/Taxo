# HANDOFF_CURRENT — Taxo

**05.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r5.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r5`, exact immutable product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets, prerelease=true.
- r5 product PR #843 merged as `7619b26772fde44ea2388252645b953199b9ef8d`.
- release-finalization PR #844 merged as exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`.
- Exact-source START #47531133928 — **1918/1918 PASS**.
- Exact-source Windows #47531133919 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source Win7 #47531133894 — SUCCESS; Defender + post-scan integrity PASS.
- Exact-source macOS #47531133896 — Intel + ARM SUCCESS.
- Test publisher #47532974349 — **SUCCESS**; release `v10.28-r5` has exactly 8 canonical assets and tag target `0e225accbfcf37a19fffc6e6608a8e1e351967e7`.
- current public `main` after publisher retry: `3fd35b0cd0df2d89c53423e75a76e09cd2bbe618`.
- `.release/full-current = 10.28-r5`; `.release/stable-current = 10.28-r3`.

## 10.28-r5 scope — Issue #164
- P-5: one format selector + one `Зберегти…` + one `Відкрити останній`.
- Vehicle document report: one format selector + one `Зберегти…`.
- Selected-person and legacy work report bars: one format selector + one `Зберегти…`.
- Control №340 wording aligned to «Контроль №340».
- No report calculations/content, DB/schema, plan/fact, storage/backup, filename-helper or navigation-route change.
- Duplicate navigation cleanup remains a separate future #164 slice.

## Recovery 10.28-r5 TEST — IN PROGRESS
- Product/release checkpoint is complete and immutable.
- Public multilingual documentation sync is in progress.
- Next: private `profile/taxo` sync → separate Drive checkpoint #48 → full 10/10 read-back → public CLOSED / COMPLETE marker.
- **Stop-rule:** no 10.28-r6 or another product slice before this recovery is CLOSED / COMPLETE.
