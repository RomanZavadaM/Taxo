# Maintenance / контрольні матеріали Taxo

## Актуальний стан

- **Stable/Latest:** [10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), exact source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged canonical assets, prerelease=false, GitHub Latest.
- **Current Test:** [10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3), exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=true, publisher #47402635644 SUCCESS.
- **r4 exact proof:** START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Defender/integrity PASS.
- **Promotion:** PR #784 → `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 SUCCESS; 8 asset IDs/SHA-256 unchanged.
- **Previous Stable / rollback:** [10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1).

- [Поточний стан](../../PROJECT_STATE.md)
- [Поточна контрольна точка](CHECKPOINT_CURRENT.md)
- [Architecture inventory r1](ARCHITECTURE_INVENTORY_v10.27-r1.md)
- [Architecture inventory r10](ARCHITECTURE_INVENTORY_v10.26-r10.md)
- [Індекс релізів](../releases/RELEASE_INDEX.md)
- [Стан продукту](../PRODUCT_STATUS.md)
- [Правила розробки](DEVELOPMENT_RULES.md)

## Поточна лінія — Issue #290

r10 виніс одометр/пробіг шляхівки у `waybill_odometer.py`; 10.27-r1 — форматування дати/часу в `waybill_datetime.py`; 10.27-r2 — helpers періоду підтвердження діяльності в `attestation_period.py`. У 10.28-r3 увесь спільний блок route schedule (`time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, parser і serializer) винесено в `route_schedule.py` без дублювання та без зміни поведінки. `main.py` 15 580 → **15 473** рядки; no-growth guard 15 473.

Issue #290 лишається OPEN для наступних малих behavior-preserving extraction після повного recovery. Issue #289 завершений; Stable/Latest лишається 10.27-r4.

Історичні аудити не переписувати заднім числом; актуальний стан — у CHECKPOINT_CURRENT/PROJECT_STATE.

## Docs-only CI policy

Після maintenance #251 звичайні зміни `README/HANDOFF/STATE/WORKLOG/docs/**`, включно з release notes та release index, не запускають повне пакування START, Windows 7 або macOS. Обов'язковий Windows PR check лишається і для docs-only виконує lightweight перевірку документації. Зміни product code, tests, build/release/security inputs або самих workflow лишаються full-CI sensitive.

