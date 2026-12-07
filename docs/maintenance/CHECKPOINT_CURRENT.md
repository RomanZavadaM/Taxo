# CHECKPOINT_CURRENT — Taxo

**07.12.2026 — Stable/Latest v10.28-r3; Current Test v10.29-r1. Stable promotion explicitly requested after docs sync.**

## Exact anchors
- Current Test: `v10.29-r1` / `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 assets / prerelease=true.
- Product repair PR #883 → `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 tested head `efc59165f380042176674dfe11c95245a28af90e`; merged exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`.
- START #47821912050 — **1949/1949 PASS**.
- Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Publisher PR #885 → `d7f33788918e777e4abf74c412effe7558a91feb`; publisher #47823128673 — **SUCCESS**.
- markers before Stable promotion: stable `10.28-r3`; full `10.29-r1`.

## r1 regression repair
- restored direct **Табель обліку / Графіки / Звіти** in the main shell;
- kept **Працівники → Реєстр / Планування / Табель / Звіти** as an additional route;
- restored direct Табель / Графік водіїв in «Розділи»;
- regression guards now protect presence rather than absence of those primary entries;
- explicit primary-menu comparison with Stable r3: **no missing main section**;
- no DB/schema/plan-fact/storage/official-form change.

## Previous recovery
- 10.28-r10 TEST — **CLOSED / COMPLETE**; public #881/#882; Drive #53; final 10/10 PASS.
- 10.28-r9 TEST — **CLOSED / COMPLETE**; public #874/#875; Drive #52; final 10/10 PASS.
- 10.28-r8 TEST — **CLOSED / COMPLETE**; public #868/#869; Drive #51; final 10/10 PASS.
