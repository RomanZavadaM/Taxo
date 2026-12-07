# HANDOFF_CURRENT — Taxo

**07.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.29-r1. Owner requested promotion to Stable after documentation sync.**

## Підтверджена база
- Current Test: `v10.29-r1`, exact immutable product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 canonical assets, prerelease=true.
- Product fix pre-version PR #883 merged as `03f7e9af91971b7896c8edbb7884f5d89e7a385e`.
- Candidate PR #884 exact tested head `efc59165f380042176674dfe11c95245a28af90e`; merged product source `f91b204013de3eed8ce475dd88cfb422e39dffdf` has the same tree.
- Exact-source START #47821912050 — **1949/1949 PASS**.
- Exact-source Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**; macOS Intel+ARM SUCCESS.
- Publisher PR #885 merged as `d7f33788918e777e4abf74c412effe7558a91feb`; publisher #47823128673 — **SUCCESS**.
- `.release/full-current = 10.29-r1`; `.release/stable-current = 10.28-r3`.
- Stable/Latest before promotion: `v10.28-r3`, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`.

## 10.29-r1 scope — navigation regression repair
- r6/r7 had intentionally hidden direct top-level **«Табель обліку» / «Графіки» / «Звіти»**; owner comparison with Stable r3 identified this as regression.
- r1 restores those three direct entries and keeps **Працівники → Реєстр / Планування / Табель / Звіти** as an additional route.
- menu «Розділи» keeps direct **Табель** and **Графік водіїв**; «Працівники» routes to the new registry.
- old r6/r7 tests were inverted; hiding the primary entries must now fail.
- critical main-menu label set matches Stable r3; no primary section was lost.
- no DB/schema, plan/fact, report calculation, storage/backup or official-form change.
- Issues #164/#556 remain OPEN for wider/manual UX acceptance; #290 remains separate.

## Наступна одна дія
Завершити multilingual public docs gate, синхронізувати private profile/ledger, після чого за прямою командою власника **promote existing v10.29-r1 to Stable/Latest without rebuilding or moving the tag**.
