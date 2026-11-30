# PROJECT_STATE — Taxo

**Підтверджено GitHub 30.11.2026 після публікації v10.26-r4 як Current Test.**

## Поточні випуски
- **Stable/Latest:** v10.26-r2 — exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** v10.26-r4 — exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 assets, prerelease=true.
- **Previous Test / rollback:** v10.26-r3 — exact source `9bc49065483b26a58064ce6f632bc82751018504`, 8 assets.
- **Previous Stable / rollback:** v10.26-r1 — exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.
- **Older rollback:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.

## 10.26-r4 — TCC worker↔vehicle cardinality
- Explicit TCC relation is many-to-many.
- Same employee may be assigned to multiple vehicles for the same period.
- One vehicle may have zero, one or multiple TCC workers.
- Own/balance vehicle with zero TCC workers remains in the official statement; worker fields are blank.
- Zero workers is not a statement validation error and does not block PDF/XLSX export.
- Explicit persisted link on the statement date remains the only worker source; operational driver is not silently substituted.
- Overlap rejection applies only to the same employee + vehicle pair.
- No DB/schema migration was required.

## Перевірка й випуск
- Product PR #719 merged; exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Exact-source START #46379830771 — **1795/1795 PASS**.
- Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity — PASS.
- Release-trigger PR #720 merged as `c6d918ca848913f8a7723f7421f44b01ac2375e6`.
- Trigger START #46380815311 — **1795/1795 PASS**; Windows #46380815284, Win7 #46380815288, macOS #46380815292 — SUCCESS.
- Publisher #46381757326 — SUCCESS.
- Release `v10.26-r4`: 8 canonical assets, prerelease=true, exact target `956f7804a34218f7264561a3c1e07a7965965cf0`.
- Stable/Latest remains `v10.26-r2`.
- Issue #710 remains OPEN pending manual owner acceptance.

## Historical immutable rollback anchors
- v10.26-r3 remains immutable history of the over-strict worker-required Test behavior; r4 is the corrective Current Test.
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.

## Next
Manual owner acceptance of v10.26-r4. Do not promote Stable without explicit owner approval.

Unified document storage remains a separate next product line. Its preflight is recorded in Issue #289; no storage code revision starts before the r4 recovery/acceptance checkpoint is closed.
