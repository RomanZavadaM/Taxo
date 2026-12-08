# HANDOFF_CURRENT — Taxo

**08.12.2026 — Stable/Latest = v10.29-r1. Current Test = v10.29-r2. Product release is published; multilingual docs/recovery close are the active closeout.**

## Підтверджена база
- Stable/Latest: `v10.29-r1`, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 clean Stable assets, prerelease=false, GitHub Latest.
- Current Test: `v10.29-r2`, exact immutable product source/tag target `a91e96f5ebac7c792f7358156914079babd7a669`, exactly 8 assets, prerelease=true, draft=false.
- `.release/full-current = 10.29-r2`.
- `.release/stable-current = 10.29-r1`.
- Previous Stable / rollback: `v10.28-r3`.
- Issues #164/#290/#556 remain OPEN.

## 10.29-r2 — що зроблено
- Issue #290 bounded architecture-only slice.
- `MONTH_NAMES_UA`, `fmt_date`, `month_dates`, `month_name_ua` moved from `main.py` to `src/taxo/calendar_values.py`.
- Historical `main.<name>` access preserved by import/re-export.
- `MONTH_NAMES_UA` remains a list; `fmt_date(s=...)` keyword compatibility preserved.
- `main.py` 15 141 → **15 120** lines.
- START package preflight requires `src\taxo\calendar_values.py`.
- No UI/navigation, DB/schema, plan/fact, report content/calculation, storage/backup, official forms or user-data behavior changed.

## Gate / provenance
- Pre-version PR #893 exact head `7b4fb17699dd9e5942116b3853762d94cba47459` — full gate GREEN; merged as `6a36bb2abf962e9f880e9f319d8ae53055c124c0`.
- Candidate PR #894 exact head `e9c8ad3f66a326260c5348f569a1461fd8e4a54d` — full gate GREEN; merged as `045123524999c612235657cce2e83a9463a74e93`.
- Finalization PR #895 exact head `30859b7f040b01a6ae66c29e8a3430b747826b6a` — full gate GREEN; merged exact source `a91e96f5ebac7c792f7358156914079babd7a669`.
- Exact-source START #48034146528 / #5647 — **1961/1961 PASS**.
- Exact-source Windows #48034146444 / #3413 — SUCCESS; Defender/integrity PASS.
- Exact-source Win7 #48034146505 / #2200 — SUCCESS; Python 3.8 + Defender/integrity PASS.
- Exact-source macOS #48034146660 / #3125 — Intel + ARM SUCCESS.
- Publisher-trigger PR #896 → merge `303053e893bb823274761d8a22238d3e996d37ad`.
- Publisher #48036247867 / #152 — **SUCCESS**.

## Release read-back
- `v10.29-r2`: prerelease=true, draft=false.
- tag target exactly `a91e96f5ebac7c792f7358156914079babd7a669`.
- exactly 8 assets: Windows Setup+Portable, Win7 Setup+Portable, macOS ARM+Intel, START, SHA256.
- Stable/Latest read-back remains `v10.29-r1`.

## Recovery history
- #54 Stable 10.29-r1 — CLOSED / COMPLETE.
- #55 Stable 10.29-r1 asset-name maintenance — CLOSED / COMPLETE.
- #56 `56_CURRENT_DOCS_2026-12-08_10.29-r2_TEST` / `18zQnjudNjxAaojNxXigjoadF9Dm5p_hh` — **CLOSED / COMPLETE**.
- #56 contains exactly 10 standard documents; first full source-vs-Drive read-back **10/10 exact PASS**.
- After refreshing private TAXO_PROFILE with the first-pass record, repeated full source-vs-Drive read-back again passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE **306/306**, HANDOFF **38/38**, PROJECT_STATE **416/416**, WORKLOG **2466/2466**, CHECKPOINT **32/32**, RELEASE_INDEX **121/121**, PRODUCT_STATUS **275/275**, START_HERE **89/89**, README **252/252**, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION **274/274**.
- Historical checkpoints are immutable and are not reused.
- After this public close marker merges, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #56 and run a final full 10/10 read-back as evidence only; this does not reopen recovery.

## Наступна одна дія
Complete the final post-marker #56 mirror verification, then the next session must start with fresh reconciliation from `START_HERE.md`. Do **not** promote r2 to Stable without an explicit owner decision.
