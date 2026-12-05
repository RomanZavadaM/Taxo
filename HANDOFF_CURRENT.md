# HANDOFF_CURRENT — Taxo

**05.12.2026 — Stable/Latest = v10.28-r3; published Current Test = v10.28-r4; 10.28-r5 release checkpoint IN PROGRESS.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets.
- Published Current Test: `v10.28-r4`, exact source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets.
- r5 product PR #843 merged as `7619b26772fde44ea2388252645b953199b9ef8d`.
- r5 release-finalization PR #844 merged as **exact-source candidate** `0e225accbfcf37a19fffc6e6608a8e1e351967e7`; release notes are now inside the exact tree.
- PR-head full gate for r5: START 1918/1918 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Merge tree is identical to green PR-head tree.
- Post-merge exact-source runs now active: START #47531133928, Windows #47531133919, Win7 #47531133894, macOS #47531133896.
- `.release/full-current = 10.28-r5`; `.release/stable-current = 10.28-r3`.
- **v10.28-r5 is not yet published at this checkpoint.**

## 10.28-r5 scope — Issue #164
- P-5: format selector + one `Зберегти…` + one `Відкрити останній`.
- Vehicle document report: format selector + one `Зберегти…`.
- Selected-person and legacy work report bars: format selector + one `Зберегти…`.
- Control №340 wording aligned to «Контроль №340».
- No report calculations/content, DB/schema, plan/fact, storage/backup, filename-helper or navigation-route change.
- Duplicate navigation cleanup is explicitly deferred to a separate later revision.

## Recovery / stop rule
- r5 release checkpoint is **IN PROGRESS** until exact-source CI → Test publisher → public/private docs → Drive read-back are complete.
- Do not start 10.28-r6 or another product slice.
- After chat interruption: START_HERE → this HANDOFF → live GitHub → exact-source runs above.
