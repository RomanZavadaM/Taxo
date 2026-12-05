# HANDOFF_CURRENT — Taxo

**04.12.2026 — Stable/Latest = v10.28-r3; Current Test = v10.28-r4.**

## Підтверджена база
- Stable/Latest: `v10.28-r3`, exact immutable product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets, prerelease=false, GitHub Latest.
- Current Test: `v10.28-r4`, exact immutable product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets, prerelease=true.
- Product PR #835 merged as `2e08336a507d2599d666b3354870964e8a7f40df`; merged tree identical to green candidate tree.
- Exact-source START #47423273125 — **1918/1918 PASS**.
- Exact-source Windows #47423273917, Win7 #47423272451, macOS #47423272629 — **SUCCESS**.
- Windows / Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47425411982 — **SUCCESS**; tag target = `2e08336a507d2599d666b3354870964e8a7f40df`.
- `.release/stable-current = 10.28-r3`; `.release/full-current = 10.28-r4`.
- r4: 7 duration-value helpers moved from `main.py` to `src/taxo/duration_values.py`; `main.py` 15 473 → **15 414**.
- No r4 UI/business, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- Issues #164, #556, #290 remain OPEN; #290 is the active architecture line.

## Recovery 10.28-r4 TEST — CLOSED / COMPLETE
- Public multilingual docs sync PR #838 merged as `41e5d5d98727c5464a9c1f89053e8b6f4a1aa7ca`.
- Private recovery readiness anchor: `038b6dabd1cbd41d8bc9ad831c9b3f399555fd3a`.
- Drive checkpoint: `47_CURRENT_DOCS_2026-12-04_10.28-r4_TEST` / `1GKJgN-_8jv5dGNjX83tU9Sz6O2rfuRpn`.
- Exactly 10 standard recovery documents.
- Full Drive read-back: **10/10 PASS**; every non-empty Google Docs paragraph matches its current GitHub source in order.
- Stable/Latest remains `v10.28-r3`; Current Test remains `v10.28-r4`; product source/tag/8 assets unchanged.
- Recovery is **CLOSED / COMPLETE**.
- Next code revision may begin only from a fresh live backlog audit and one bounded slice.


## Fresh audit #164 / #556 — 05.12.2026
- Audit-only; product code/version/release unchanged.
- #164 OPEN: filename cleanup largely complete; confirmed residual = duplicate entry paths + inconsistent report format/save flow.
- #556 OPEN: original 8 code defects addressed; remaining = full manual DPI/platform/navigation acceptance, keyboard/focus, unsaved-change policy, plus isolated fresh viewport risks.
- Full report: `docs/maintenance/AUDIT_164_556_2026-12-05.md`.
- No 10.28-r5 code started. Next action: choose exactly one bounded slice from the fresh audit.
