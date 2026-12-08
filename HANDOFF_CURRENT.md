# HANDOFF_CURRENT — Taxo

**08.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r3. Product release published and verified; multilingual docs/recovery close are the active closeout.**

## Що фактично є
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r3`, exact immutable source/tag target `8aaf225787548759f9e2c31416a16d9e1c809159`, exactly 8 assets, prerelease=true.
- `.release/full-current = 10.29-r3`.
- `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164/#290/#556 remain OPEN.

## 10.29-r3 — що зроблено
- Issue #290 bounded architecture-only slice.
- `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`.
- Historical `main.<name>` access preserved by import/re-export.
- `main.py` 15 120 → **15 057** lines.
- START package preflight requires `src\taxo\monthly_shift_values.py`.
- No UI/navigation, DB/schema, plan/fact, schedule calculations, report content, storage/backup, official forms or user-data behavior changed.

## Перевірка і публікація
- Exact-source START #48072174298 — **1968/1968 PASS**.
- Windows #48072174429 — SUCCESS; Defender/integrity PASS.
- Windows 7 #48072174299 — SUCCESS; Python 3.8 + Defender/integrity PASS.
- macOS #48072174334 — Intel + ARM SUCCESS.
- Publisher #48076529394 / run #153 — **SUCCESS**.
- Release read-back: `v10.29-r3`, prerelease=true, exactly 8 assets, tag target exactly `8aaf225787548759f9e2c31416a16d9e1c809159`.
- Stable/Latest read-back remains `v10.29-r1`.

## Recovery history
- #54 Stable 10.29-r1 — CLOSED / COMPLETE.
- #55 Stable 10.29-r1 asset-name maintenance — CLOSED / COMPLETE.
- #56 Current Test 10.29-r2 — CLOSED / COMPLETE.
- Historical checkpoints are immutable and are not reused.

## Наступна одна дія
Complete **10.29-r3 TEST multilingual documentation + a new separate recovery checkpoint**, exact read-back and private Taxo profile/history refresh. Do not promote r3 to Stable without an explicit owner decision and do not start the next product revision before this closeout.
