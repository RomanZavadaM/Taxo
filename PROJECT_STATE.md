# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після публікації v10.26-r2 як Current Test.**

## Поточні випуски
- **Stable/Latest:** v10.26-r1 — exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** v10.26-r2 — exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, 8 assets, prerelease=true.
- **Previous Stable / rollback:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.

## 10.26-r2
- Existing TCC employee↔vehicle assignment now has explicit **«Редагувати…»** and double-click edit.
- Validity dates and relation note are editable in place without remove + re-add.
- Relation note is visible in the assignment table.
- Overlap validation remains active when dates are edited.
- Employee and vehicle identity are not silently changed by edit.
- Operational driver↔vehicle assignment remains separate.
- Remove confirmation now states that the TCC assignment is removed while the operational pair is unchanged.

## Verification
- Product PR #703 final head `7abbf832d00facc130577db0667c8cfede7c2120`: START #46303054122 — 1780 PASS; Windows #46303054094, Win7 #46303054071, macOS #46303054103 — SUCCESS; Defender/integrity PASS.
- Product exact source: `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Exact-source main: START #46303617483 — 1780 PASS; Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #704 merged as `f76b422d09e6a8ec76b557dea138c4a23dd96789`; trigger PR matrix also SUCCESS on all platforms.
- Publisher #46304908466 — SUCCESS.
- `v10.26-r2`: 8 canonical assets, prerelease=true, exact target `5bf46477780f86de5e5ad42276a29bfdee70ed10`.
- Stable/Latest remains `v10.26-r1`.

## Next
Issue #237 remains OPEN until manual owner UI acceptance of 10.26-r2.

Manual acceptance should verify the selected-vehicle TCC dialog, Edit button and double-click, persistence of validity dates/note after reopen, VOS/rank/address display, independence from the operational driver and clear remove semantics.

**Next action is acceptance, not another product revision. Unified document storage remains NOT STARTED.**

Maintenance remains separate: architecture #290, Feature Loss/UI #275/#556, docs-only CI #251. Draft #543/#395 remain open.
Automatic mailbox sync, external integrations, OCR/AI APPLY and physical attachment purge remain blocked without explicit owner decision.

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
