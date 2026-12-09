# CHECKPOINT_CURRENT — Taxo

**09.12.2026 — Stable/Latest v10.29-r1; Current Test v10.29-r6. Product, multilingual docs and recovery #60 are CLOSED / COMPLETE.**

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

## Recovery #60 — CLOSED / COMPLETE
- Drive: `60_CURRENT_DOCS_2026-12-09_10.29-r6_TEST` / `1L1IFFVWZo3KeyygkoJ1yc6DNWAJ6AxOg`.
- Historical #54–#59 remain unchanged and immutable.
- Exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- TAXO_PROFILE refreshed after private first-pass record: **491/491 exact**.
- Repeated full source-vs-Drive read-back: **10/10 exact PASS**.
- Counts: profile 491/491; HANDOFF 30/30; PROJECT_STATE 496/496; WORKLOG 2548/2548; CHECKPOINT 20/20; RELEASE_INDEX 125/125; PRODUCT_STATUS 310/310; START 89/89; README 281/281; storage/AI 274/274.
- This public marker closes recovery; final same-folder post-marker refresh/read-back is evidence only.
- Stable promotion was not requested and was not performed.

## Next
Fresh-reconcile from `START_HERE.md` before any next product slice. Do not promote r6 to Stable without explicit owner approval.
