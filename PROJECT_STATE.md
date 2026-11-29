# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після публікації v10.26-r3 як Current Test.**

## Поточні випуски
- **Stable/Latest:** v10.26-r2 — exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** v10.26-r3 — exact product source `9bc49065483b26a58064ce6f632bc82751018504`, 8 assets, prerelease=true.
- **Previous Stable / rollback:** v10.26-r1 — exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets.
- **Older rollback:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.

## 10.26-r3
- Vehicle context exposes driver-first TCC assignment while retaining an explicit other-employee path.
- TCC assignment remains separate from the operational driver↔vehicle relation.
- Assignment validity must cover the statement date.
- INSERT/UPDATE is read back through the same statement-date query before commit.
- Statement rows display the actual persisted worker name for the selected date.
- PDF/XLSX use the same persisted link/date.
- Own/balance vehicles without a persisted TCC worker block export and route the user back to assignment instead of silently producing a blank worker cell.

## Перевірка й випуск
- Initial r3 PR #711 merged before the owner gap was discovered.
- Final corrective PR #714 merged; exact product source `9bc49065483b26a58064ce6f632bc82751018504`.
- Exact-source START #46313632300 — **1790/1790 PASS**.
- Windows #46313632171, Win7 #46313632186, macOS #46313632195 — SUCCESS.
- Windows/Win7 Defender + post-scan integrity — PASS.
- Obsolete release-trigger #715 for old source `1590082...` was closed, not merged.
- Final release-trigger PR #716 merged as `507dafe6749f3667dbcc008ee32449c17c024f66`.
- Publisher #46314751795 — SUCCESS.
- Release `v10.26-r3`: 8 canonical assets, prerelease=true, exact target `9bc49065483b26a58064ce6f632bc82751018504`.
- Stable/Latest remains `v10.26-r2`.
- Issue #710 remains OPEN pending manual owner acceptance.

## Historical immutable rollback anchors
- Taxo 10.3 / `v10.3` — immutable historical rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`. It remains a regression/compatibility anchor and does not change current Stable/Test assignments.

## Next
Manual owner acceptance of v10.26-r3 is the next product action. Do not promote Stable without explicit owner approval.

Unified document storage remains a separate next product line. Its preflight is recorded in Issue #289; no storage code revision starts before the r3 recovery/acceptance checkpoint is closed.
