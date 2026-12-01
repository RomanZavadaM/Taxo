# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), exact source `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.27-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r2), exact source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`, 8 assets, prerelease=true; START 1843/1843 + Windows/Win7/macOS + Defender/integrity PASS.
- **r1 exact proof:** START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 виніс одометр/пробіг шляхівки з `main.py` у `waybill_odometer.py`. r1 виніс форматування дати/часу шляхівки в `waybill_datetime.py`. `main.py` зменшився 15 738 → 15 617 → **15 597** рядків. Новий regression фіксує ownership/re-export і no-growth budget `15597`.

Issue #289 завершений. Source-owned документні домени r5–r9 і generated `Output` boundaries не змінені. r1 переведено у Stable за прямою командою власника 01.12.2026; r4 збережено як rollback.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
