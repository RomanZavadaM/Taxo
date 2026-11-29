# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після promotion v10.25-r10 у Stable/Latest.**

## Поточні випуски
- **Stable/Latest:** v10.25-r10 — exact product source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets, prerelease=false, draft=false, GitHub Latest.
- **Previous Stable / rollback:** v10.24-r9 — exact source `e3770aa72b0744eee192979a2e569651bac4f257`, 8 assets.
- **Previous Test:** v10.25-r9 — exact source `dee3deded61026ad5e40a91f3406b6f012665e61`, 8 assets.
- Новішого Test після v10.25-r10 ще немає.

## Stable promotion
- Owner decision: 29.11.2026.
- PR #694 merged: `6ad07f953e840472f4cc235259983370ba6a33d6`.
- Verification head `594d132e9636b9112a4b88ece3417cae97ff794c`: START #46289013149 — 1771 PASS; Windows #46289013131, Win7 #46289013175, macOS #46289013219 — SUCCESS; Defender/integrity PASS.
- Publisher #46289575653 — SUCCESS.
- Existing release v10.25-r10 was promoted in place; tag target remains `020d507ba40f565eb2e225d8dcb538188a3909a0`; 8 canonical assets preserved.

## Stable 10.25 scope
- r1–r8: Instructions planning / programs / prepared DOCX / event / owner-facing template workflow.
- r9: explicit TCC worker↔vehicle assignment independent from operational driver.
- r10: atomic government XLSX/Diia apply, including missing-card creation, employee fields, military profile, documents, raw source snapshot, reconciliation and DB read-back before commit.

## Next
Manual owner feedback 29.11: TCC assignment must be reachable directly from the selected vehicle. Current data model is correct, but UX is incomplete because editing lives only inside the statement window.

**Next completed product revision: 10.26-r1 — direct vehicle-context action «Працівники для ТЦК…», reusing the explicit TCC assignment mechanism without mixing it with operational driver assignment.**

Issue #237 remains OPEN until manual owner acceptance of 10.26-r1.

**Unified document storage remains NOT STARTED.**

Maintenance remains separate: architecture #290, Feature Loss/UI #275/#556, docs-only CI #251. Draft #543/#395 remain open.
Automatic mailbox sync, external integrations, OCR/AI APPLY and physical attachment purge remain blocked without explicit owner decision.

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
