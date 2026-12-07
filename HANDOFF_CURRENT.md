# HANDOFF_CURRENT — Taxo

**07.12.2026 — Stable/Latest = v10.29-r1. Release, multilingual docs and recovery close are COMPLETE.**

## Підтверджена база
- Stable/Latest: `v10.29-r1`, exact immutable product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, exactly 8 canonical assets, prerelease=false, draft=false, GitHub Latest.
- Product repair PR #883 merged as `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 tested head `efc59165f380042176674dfe11c95245a28af90e`; exact product source after merge: `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exact-source START #47821912050 — **1949/1949 PASS**.
- Exact-source Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47823128673 — SUCCESS.
- Pre-Stable multilingual docs PR #886 → `9c243670eaeec0d750146e4ebce4de2e40a9d195`, 105 living docs, validation #47824253120 SUCCESS.
- Stable PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`; all protected START/Windows/Win7/macOS checks SUCCESS.
- Stable promotion publisher #47826029577 — **SUCCESS**; it executed only “Promote existing current release to stable”; rebuild/download/new-publish steps were skipped.
- Tag target remains `f91b204013de3eed8ce475dd88cfb422e39dffdf`; all 8 asset IDs and SHA-256 digests unchanged from Test.
- `.release/stable-current = 10.29-r1`; `.release/full-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.

## 10.29-r1 scope
- restored direct **Табель обліку / Графіки / Звіти** after r6/r7 navigation regression;
- preserved **Працівники → Реєстр / Планування / Табель / Звіти** as an additional path;
- primary menu set explicitly compared with Stable 10.28-r3 — no missing section;
- regression guards now require primary routes to stay visible;
- no DB/schema, plan/fact, timesheet calculations, schedule data, storage/backup or official-form change;
- Issues #164/#556 remain OPEN for wider/manual UX acceptance; #290 remains separate/open.

## Recovery 10.29-r1 Stable — CLOSED / COMPLETE
- Final post-promotion public docs: PR #888 → `88b5a0233ba9c4c9a552cccd7a207775a4a75b46`.
- Separate Drive checkpoint #54: `54_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE` / `1EjA5qnl9gogYVl1HAyDHQreelR-9OI0S`.
- Historical Drive #53 remains unchanged.
- #54 contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 PASS**.
- TAXO_PROFILE was refreshed from private source after recording #54; trailing Google Docs "." artifact was detected, removed, and profile re-read passed **227/227 exact**.
- Public recovery close marker is this PR. The required post-marker same-folder refresh/read-back is an evidence-only verification step and does not reopen recovery.

## Наступна одна дія
Fresh reconciliation from `START_HERE.md` before any new product revision. Do not start 10.29-r2 from stale context; first re-check live main, PRs, Actions, releases, markers, Issues #61/#164/#290/#556 and private profile.
