# CHECKPOINT_CURRENT — Taxo

**07.12.2026 — Stable/Latest v10.29-r1. Stable promotion COMPLETE; final recovery synchronization in progress.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / exactly 8 unchanged assets / prerelease=false / GitHub Latest.
- Product repair PR #883 → `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 → exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- Exact-source START #47821912050 — **1949/1949 PASS**.
- Exact-source Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — SUCCESS; Defender/integrity PASS.
- Test publisher #47823128673 — SUCCESS.
- Pre-Stable docs PR #886 → `9c243670eaeec0d750146e4ebce4de2e40a9d195`; 105 living docs; validation #47824253120 SUCCESS.
- Stable PR #887 protected gate: START #47824962273 / Windows #47824962068 / Win7 #47824962342 / macOS #47824962198 — all SUCCESS; Defender/integrity PASS.
- Stable PR #887 merged as `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`.
- Stable promotion publisher #47826029577 — **SUCCESS**; existing release promoted without rebuild/tag move.
- markers: stable `10.29-r1`; full `10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.

## r1 regression repair
- restored direct **Табель обліку / Графіки / Звіти**;
- kept Personnel **Реєстр / Планування / Табель / Звіти** as an additional route;
- direct main-menu comparison with previous Stable r3 found no lost primary section;
- regression guards now fail if those primary routes are hidden;
- no DB/schema/plan-fact/storage/official-form change.

## Recovery
- New separate Stable Drive checkpoint must be **#54**; historical #53 must remain unchanged.
- Exactly 10 standard recovery docs + source-vs-Drive full 10/10 verification required before recovery close.
