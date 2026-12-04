# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.27-r4; Current Test = v10.27-r9.**

## Підтверджена база
- Stable/Latest: `v10.27-r4`, exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.27-r9`, exact immutable product source `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`, 8 assets, prerelease=true, draft=false.
- Product PR #805 merged as exact release target `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`.
- Exact-source START — **1894/1894 PASS**; Windows/Win7/macOS SUCCESS; Defender/integrity PASS.
- Release-trigger PR #806 merged as `4d050e525b5769396a1c97d3ece77c28bf6b9907`; publisher #47288274106 SUCCESS.
- `.release/stable-current = 10.27-r4`; `.release/full-current = 10.27-r9`.
- r9 scope: простий місячний графік для одного працівника без ПІБ використовує `працівник-<табельний-номер>` або `працівник-<Taxo-ID>` замість технічного `ID-...`.
- Named employee і multi-employee filename contracts не змінені; DB/schema, plan/fact, storage/backup і contents документів не змінені.
- Issue #164 remains OPEN for wider UX/report naming; #556 remains OPEN; #290 remains modularity boundary.

## Recovery r9 TEST — FINAL MIRROR PENDING
- Public multilingual docs/recovery foundation PR #807 merged as `8d9d4616b4736a0f3c4df85ddedb1e363a78ec86`.
- Private TAXO_PROFILE/DEVELOPMENT_LOG synchronized.
- Drive checkpoint: `41_CURRENT_DOCS_2026-12-04_10.27-r9_TEST` / `1j4FTX6PhD40Ci7PY58I-yMQs_HU98_tS`.
- Exactly 10 standard recovery documents.
- First full read-back: **10/10 PASS**.
- TAXO_PROFILE refreshed; repeated full read-back: **10/10 PASS**.
- Final action: refresh these final public recovery copies + TAXO_PROFILE in the same folder and run final mirror 10/10.
- До final mirror PASS **не починати 10.27-r10** і не вважати recovery CLOSED / COMPLETE.

## Next
Finish r9 recovery only. Stable r4 does not move without explicit owner instruction.
