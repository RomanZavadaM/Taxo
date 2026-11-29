# PROJECT_STATE — Taxo

**Підтверджено GitHub 29.11.2026 після promotion v10.26-r1 у Stable/Latest.**

## Поточні випуски
- **Stable/Latest:** v10.26-r1 — exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, 8 assets, prerelease=false, GitHub Latest.
- **Previous Stable / rollback:** v10.25-r10 — exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, 8 assets.
- Новішого Test після Stable v10.26-r1 ще немає.

## 10.26-r1
- Direct vehicle-context action «Працівники для ТЦК…».
- Reuses the explicit TCC employee↔vehicle assignment store/dialog already used by Appendix 1.
- Operational driver↔vehicle assignment stays separate; no silent copy/substitution.
- Explicit «Взяти робоче закріплення» remains available inside the TCC dialog.
- Existing adaptive vehicle toolbar layout is reused for small-window safety.

## Verification
- Candidate `6cb059e61c636a578bdef8b18219b1c61b7d3cd3`: START #46291451834 — 1776 PASS; Windows #46291451741, Win7 #46291451617, macOS #46291451619 — SUCCESS; Defender/integrity PASS.
- Product PR #696 merged as exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Exact source: START #46291940290 — 1776 PASS; Windows #46291940374, Win7 #46291940350, macOS #46291940315 — SUCCESS; Defender/integrity PASS.
- Trigger PR #697 merged `d6b3f579ec7684955043c632276e954d1059423d`; publisher #46293063554 SUCCESS.
- `v10.26-r1`: 8 canonical assets, prerelease=false, GitHub Latest, exact target `38bee1cfe3ff18172a634bb972384cc89cc1c24e`.
- Promotion PR #701 merged `bcc78dae69422b7638f904ba38766ff59d9d07c3`; publisher #46299110501 SUCCESS.

## Next
Issue #237 remains OPEN for the known in-place TCC assignment edit UX gap after Stable promotion.

Pre-acceptance static review found a known UX gap: existing TCC assignment has Add / Copy operational / Remove but no in-place Edit path; validity dates/note currently require remove + re-add. Remove confirmation also says «лише з цієї відомості», which may misstate the scope of the shared TCC employee↔vehicle assignment.

**Next action is acceptance, not another product revision. Unified document storage remains NOT STARTED.**

Maintenance remains separate: architecture #290, Feature Loss/UI #275/#556, docs-only CI #251. Draft #543/#395 remain open.
Automatic mailbox sync, external integrations, OCR/AI APPLY and physical attachment purge remain blocked without explicit owner decision.

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
