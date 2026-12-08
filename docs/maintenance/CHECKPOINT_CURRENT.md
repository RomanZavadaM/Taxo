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

## Recovery #56 — CLOSED / COMPLETE
- Public docs foundation: PR #897 → `b8352c03d9652d27a15c93bd4608d0ae00909857`; docs-only validation #48037827563 SUCCESS.
- New separate Drive checkpoint: `56_CURRENT_DOCS_2026-12-08_10.29-r2_TEST` / `18zQnjudNjxAaojNxXigjoadF9Dm5p_hh`.
- Historical #54/#55 remain CLOSED / COMPLETE and immutable.
- Exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- TAXO_PROFILE refresh after first-pass record: **306/306 exact PASS**.
- Repeated full source-vs-Drive read-back: **10/10 exact PASS**.
- Repeated counts: TAXO_PROFILE 306/306; HANDOFF 38/38; PROJECT_STATE 416/416; WORKLOG 2466/2466; CHECKPOINT 32/32; RELEASE_INDEX 121/121; PRODUCT_STATUS 275/275; START_HERE 89/89; README 252/252; DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Public CLOSED marker is this checkpoint update.
- Required post-marker same-folder refresh of HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE and final full 10/10 verification is evidence-only and does not reopen recovery.

## Next
After the final post-marker #56 mirror verification, start the next session with fresh reconciliation from `START_HERE.md`. Do not start another product revision before that verification. Do not promote r2 to Stable without explicit owner approval.
