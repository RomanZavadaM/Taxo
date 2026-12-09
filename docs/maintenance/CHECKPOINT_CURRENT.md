# CHECKPOINT_CURRENT — Taxo

**09.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r6. Тестову версію опубліковано й перевірено. 105 документів у 8 мовах синхронізовано; recovery #60 ще не закрито.**

## Поточний стан
- Stable/Latest: `v10.29-r1` / exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf` / 8 clean Stable assets / prerelease=false / GitHub Latest.
- Current Test: `v10.29-r6` / exact immutable source `637356e7c5df694d68f4119e2231e696a8887308` / exactly 8 assets / prerelease=true / draft=false.
- markers: stable `10.29-r1`; full `10.29-r6`.
- Release tag target exactly `637356e7c5df694d68f4119e2231e696a8887308`.
- Publisher #48389929945 / run #156 — **SUCCESS**.
- START #48273921458 — **1990/1990 PASS**.
- Windows #48273921729 — SUCCESS; Defender + post-scan integrity PASS.
- Windows 7 #48273921443 — SUCCESS; Defender + post-scan integrity PASS.
- macOS #48273921463 — Intel + ARM SUCCESS.
- r6: `format_hours`, `_month_export_items`, `_default_export_day_type` → `src/taxo/report_export_values.py`; `main.py` 15 018 → 15 004; behavior unchanged.
- Issues #164/#290/#556 remain OPEN.

## Recovery
- Historical #54–#59 remain CLOSED / COMPLETE and immutable.
- Recovery #60 for Current Test r6 is **IN PROGRESS**.
- Public multilingual documentation was merged as PR #922 / `247b242d1a327e3f971e73c1f327bde73ebbe6ee`; the documentation check passed.
- Drive checkpoint #60 and final 10/10 exact read-back are still pending. Do not mark recovery CLOSED before they pass.
- Stable promotion was not requested and was not performed.
