# PROJECT_STATE — Taxo

**Підтверджено GitHub 28.11.2026 після публікації v10.25-r10 Test.**

## Поточні випуски
- **Stable/Latest:** v10.24-r9 — exact source `e3770aa72b0744eee192979a2e569651bac4f257`, 8 assets, prerelease=false.
- **Current Test:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets, prerelease=true.
- **Previous Test:** v10.25-r9 — exact source `dee3deded61026ad5e40a91f3406b6f012665e61`, 8 assets, prerelease=true.
- Release-trigger main before this docs checkpoint: `35f9734fbc0ead92fb14960e864c74ec3ac29756`.

## 10.25 line
- r1–r5: safe Instructions planning/event/prepared/conducted/backup chain.
- r6: real TemplateLibrary/CompanyTemplates program bases and event addendum.
- r7: existing-copy/fill/A4/signature-sheet correction.
- r8: human fill→review→save→DOCX owner-facing workflow.
- r9: explicit TCC worker↔vehicle assignment independent from operational driver.
- r10: atomic government XLSX/Diia application, including new-card creation, canonical fields, military profile, documents, raw source snapshot and reconciliation in one rollback boundary.

## r10 verification
- Candidate `1d2b1ec7f439fc8bb85383304f2d30980db90569`: START #46189166208 — 1771 PASS; Windows #46189166294; Win7 #46189166202; macOS #46189166417 — SUCCESS; Defender/integrity PASS.
- Exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`: START #46189742934 — 1771 PASS; Windows #46189742883; Win7 #46189742879; macOS #46189742953 — SUCCESS; Defender/integrity PASS.
- Product PR #691 merged; trigger #692 merged `35f9734fbc0ead92fb14960e864c74ec3ac29756`; publisher #46190311313 SUCCESS.
- `v10.25-r10`: 8 canonical assets, prerelease=true, exact target `020d507ba40f565eb2e225d8dcb538188a3909a0`.

## Next
Issue #237 remains OPEN until manual owner acceptance. Acceptance must include r8 Instructions UX, r9 TCC-specific worker assignment, and r10 government XLSX/Diia apply into real owner data.

**Unified document storage remains NOT STARTED.**

Next completed product revision after 10.25-r10 is **10.26-r1**.

Maintenance remains separate: architecture #290, Feature Loss/UI #275/#556, docs-only CI #251. Draft #543/#395 remain open.
Automatic mailbox sync, external integrations, OCR/AI APPLY and physical attachment purge remain blocked without explicit owner decision.

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
