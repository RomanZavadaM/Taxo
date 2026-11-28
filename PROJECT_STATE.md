# PROJECT_STATE — Taxo

**Підтверджено GitHub 28.11.2026 після публікації v10.25-r8 Test.**

## Поточні випуски

- **Stable/Latest:** [v10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), exact source `e3770aa72b0744eee192979a2e569651bac4f257`, 8 assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.25-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r8), exact source `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`, 8 assets, prerelease=true.
- **Release-trigger main:** `dbf2f556296b2c2bd80d73127eae73efae55638f` before the r8 docs/recovery checkpoint.
- **Previous Test:** v10.25-r7 — existing-copy/fill workflow + A4/signature-sheet correction.

## Інструктажі 10.25 — r1→r8

- r1–r5: immutable program revisions, regular/event planning, frozen employees, prepared/conducted separation, exact DOCX links, full backup/restore and synthetic end-to-end acceptance.
- r6: real TemplateLibrary/CompanyTemplates program bases, human program lines, editable I–IV quarter working themes, event-specific addendum, improved approval header.
- r7: existing company copy opens instead of error; direct fill/prepare workflow; human library kinds; signer suggestion; A4 DOCX; position instead of internal number; human `rN`.
- r8: owner-facing language polish of the same workflow. Technical preview/snapshot/immutable terms are removed from visible UI; internal ID/type details are hidden from the field list; button flow is «Заповнити → Перевірити → Зберегти → DOCX». Internal snapshot/SHA/provenance safety remains intact.
- Реальна база власника для r1–r8 автоматичними тестами не використовувалась.

## Current Test 10.25-r8

- Candidate `76518b0ddfcdef4c44bfb7986492e9cc0ce4fb10`: START #46170060819 — 1754 tests PASS; Windows #46170060824; Win7 #46170060813; macOS #46170060829 — SUCCESS; Defender/integrity PASS.
- Exact source `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`: START #46170541611 — 1754 tests PASS; Windows #46170541555; Win7 #46170541606; macOS #46170541577 — SUCCESS; Defender/integrity PASS.
- Product PR #686 merged; release trigger #687 merged `dbf2f556296b2c2bd80d73127eae73efae55638f`; publisher #46171346030 SUCCESS.
- `v10.25-r8`: 8 canonical assets, prerelease=true, draft=false, exact target `c9fb6c5da62ddb95bf45d753d99d9d5870e4511c`. Stable r9 unchanged.

## Next

Issue #237 remains OPEN until manual owner UI acceptance of r8. Focus: human Library/fill/prepare/document workflow plus regression of r7/r6 functionality. **Unified document storage remains not started.**

Maintenance remains separate: architecture #290, Feature Loss/UI #275/#556, docs-only CI #251. Draft #543/#395 remain open.

Automatic e-mail/mailbox sync, external integrations, OCR/AI APPLY and physical attachment purge remain blocked without explicit owner decision.

Історична контрольна точка Taxo 10.3 / `v10.3`: `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
