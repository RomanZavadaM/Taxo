# CHECKPOINT_CURRENT — Taxo

**08.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r2. Product release PUBLISHED / VERIFIED; multilingual docs and TEST recovery close are in progress.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 clean Stable assets / prerelease=false / GitHub Latest.
- Current Test: `v10.29-r2` / exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669` / exactly 8 assets / prerelease=true / draft=false.
- markers: stable `10.29-r1`; full `10.29-r2`.
- Previous Stable / rollback: `v10.28-r3`.
- Publisher-trigger PR #896 merged as `303053e893bb823274761d8a22238d3e996d37ad`.
- Publisher #48036247867 / run #152 — **SUCCESS**.

## Exact-source product gate
- START #48034146528 / run #5647 — **1961/1961 PASS**.
- Windows #48034146444 / run #3413 — **SUCCESS**; Defender + post-scan integrity PASS.
- Windows 7 #48034146505 / run #2200 — **SUCCESS**; Python 3.8 regression + Defender + integrity PASS.
- macOS #48034146660 / run #3125 — **Intel x86_64 + ARM64 SUCCESS**.

## r2 scope — Issue #290
- `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` extracted from `main.py` to `src/taxo/calendar_values.py`.
- `main.py` 15 141 → **15 120** lines.
- old `main.<name>` access and keyword/type compatibility preserved.
- START preflight requires the new module.
- no UI/navigation, DB/schema, plan/fact, report content/calculation, storage/backup, official-form or user-data change.
- #290 remains OPEN; #164/#556 remain OPEN separately.

## Release read-back
- `v10.29-r2` tag target exactly `a91e96f5ebac7c792f7358156914079babd7a669`.
- exactly 8 assets.
- Stable/Latest read-back remains `v10.29-r1`.
- r2 is not promoted automatically.

## Recovery
- Historical #54 and #55 remain CLOSED / COMPLETE and immutable.
- New separate 10.29-r2 TEST recovery checkpoint is required after multilingual docs merge.
- Recovery is **not yet CLOSED** at this marker.

## Next
Finish multilingual docs validation, merge the docs PR, create a new separate Drive recovery checkpoint, refresh the private Taxo profile/history, and verify the full recovery set by exact read-back. Do not start another product revision before this closeout.
