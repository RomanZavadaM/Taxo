# CHECKPOINT_CURRENT — Taxo

**08.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r4. Product release PUBLISHED / VERIFIED; multilingual docs and TEST recovery close are in progress.**

## Exact anchors
- Stable/Latest: `v10.29-r1` / exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 clean Stable assets / prerelease=false / GitHub Latest.
- Current Test: `v10.29-r4` / exact immutable source `20e88a8eef125fbe0e837e9b6471a54ff0eceda2` / exactly 8 assets / prerelease=true / draft=false.
- markers: stable `10.29-r1`; full `10.29-r4`.
- Previous Stable / rollback: `v10.28-r3`.
- Publisher #48102386525 / run #154 — **SUCCESS**.

## Exact-source product gate
- START #48099377307 / run #5702 — **1975/1975 PASS**.
- Windows #48099377321 / run #3472 — **SUCCESS**; Defender + post-scan integrity PASS.
- Windows 7 #48099377308 / run #2255 — **SUCCESS**; Python 3.8 regression + Defender + integrity PASS.
- macOS #48099377400 / run #3180 — **Intel x86_64 + ARM64 SUCCESS**.

## r4 scope — Issue #290
- `employee_employed_on` and `employee_name` extracted from `main.py` to `src/taxo/personnel_values.py`.
- `main.py` 15 057 → **15 041** lines.
- old `main.<name>` access preserved.
- START preflight requires the new module.
- no UI/navigation, DB/schema, plan/fact, historical-timesheet rule, report calculation/content, storage/backup, official-form or user-data change.
- Defender signature update retries known transient network/installer failures only; malware scanning and integrity checks remain mandatory.
- #290 remains OPEN; #164/#556 remain OPEN separately.

## Release read-back
- `v10.29-r4` tag target exactly `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`.
- exactly 8 assets.
- Stable/Latest read-back remains `v10.29-r1`.
- r4 is not promoted automatically.

## Recovery
- Historical #54/#55/#56/#57 remain CLOSED / COMPLETE and immutable.
- New separate 10.29-r4 TEST recovery checkpoint **#58** is required after multilingual docs merge.
- Recovery #58 is **not yet CLOSED** at this marker.

## Next
Finish multilingual docs validation, merge the docs PR, create separate Drive recovery #58, refresh the private Taxo profile/history, and verify the full recovery set by exact read-back. Do not start another product revision before this closeout and do not promote r4 to Stable without explicit owner approval.
