# CHECKPOINT_CURRENT — Taxo

**08.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r3. Product, multilingual docs and recovery #57 are CLOSED / COMPLETE.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 clean Stable assets / prerelease=false / GitHub Latest.
- Current Test: `v10.29-r3` / exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159` / exactly 8 assets / prerelease=true / draft=false.
- markers: stable `10.29-r1`; full `10.29-r3`.
- Previous Stable / rollback: `v10.28-r3`.
- Publisher #48076529394 / run #153 — **SUCCESS**.

## Exact-source product gate
- START #48072174298 — **1968/1968 PASS**.
- Windows #48072174429 — **SUCCESS**; Defender + post-scan integrity PASS.
- Windows 7 #48072174299 — **SUCCESS**; Python 3.8 regression + Defender + integrity PASS.
- macOS #48072174334 — **Intel x86_64 + ARM64 SUCCESS**.

## r3 scope — Issue #290
- `monthly_shift_report_filename`, `_monthly_shift_print_cell`, `_split_month_days_a4` extracted from `main.py` to `src/taxo/monthly_shift_values.py`.
- `main.py` 15 120 → **15 057** lines.
- old `main.<name>` access preserved.
- START preflight requires the new module.
- no UI/navigation, DB/schema, plan/fact, schedule calculation, report content, storage/backup, official-form or user-data change.
- #290 remains OPEN; #164/#556 remain OPEN separately.

## Release read-back
- `v10.29-r3` tag target exactly `8aaf225787548759f9e2c31416a16d9e1c809159`.
- exactly 8 assets.
- Stable/Latest read-back remains `v10.29-r1`.
- r3 is not promoted automatically.

## Recovery #57 — CLOSED / COMPLETE
- Drive: `57_CURRENT_DOCS_2026-12-08_10.29-r3_TEST` / `1XsfA7arlkST_ZWkE_faiVdt0KZ6dKRKl`.
- Historical #54/#55/#56 remain unchanged and immutable.
- Exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- TAXO_PROFILE refreshed after private first-pass record: **353/353 exact**.
- Repeated full source-vs-Drive read-back: **10/10 exact PASS**.
- Counts: profile 353/353; HANDOFF 31/31; PROJECT_STATE 430/430; WORKLOG 2486/2486; CHECKPOINT 31/31; RELEASE_INDEX 122/122; PRODUCT_STATUS 284/284; START 89/89; README 260/260; storage/AI 274/274.
- This public marker closes recovery; final same-folder post-marker refresh/read-back is evidence only.
- No Stable promotion is authorized.

## Next
Fresh-reconcile from `START_HERE.md` before any next product slice.
