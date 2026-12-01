# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), exact source `956f7804a34218f7264561a3c1e07a7965965cf0`, 8 canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [v10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), prerelease=true, exact target `2aed24532792c5c94a6a235ab69961891f1e30da`, 8 canonical assets; publisher #46648148140 SUCCESS.
- **r1 exact proof:** START #46646174114 — 1839/1839 PASS; Windows #46646174016; Win7 #46646173968; macOS #46646173956 — SUCCESS; Defender/integrity PASS.
- **Previous Stable / rollback:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 виніс одометр/пробіг шляхівки з `main.py` у `waybill_odometer.py`. r1 виніс форматування дати/часу шляхівки в `waybill_datetime.py`. `main.py` зменшився 15 738 → 15 617 → **15 597** рядків. Новий regression фіксує ownership/re-export і no-growth budget `15597`.

Issue #289 завершений. Source-owned документні домени r5–r9 і generated `Output` boundaries не змінені. Stable r4 не рухається без прямої команди власника.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.
