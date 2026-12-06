# CHECKPOINT_CURRENT — Taxo

**06.12.2026 — Stable/Latest v10.28-r3; Current Test v10.28-r8. Recovery r8 closeout IN PROGRESS.**

## Exact anchors
- Stable: `v10.28-r3` / `18a3109524e5ca935d05e89f65baf6f9171d1747` / 8 assets / prerelease=false / GitHub Latest.
- Current Test: `v10.28-r8` / `1c033aaacb8f725de4b4c70b57b6499303db5765` / 8 assets / prerelease=true.
- Pre-version PR #864 → `f38ae0d77fbeff8f2caed9a1b32f052800bd913d`.
- Candidate PR #865 final head `5decce8849db1d75b587e8d28a0c613dab4b485c` → merge `c0c7a69a335952f893ac81ef969c40cd10e810ec`.
- Release-finalization PR #866 → exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`.
- Publisher trigger PR #867 → `8ccca867f1b850aaf7320acb733a1f3038f59c83`.
- START #47563680029 — **1931/1931 PASS**.
- Windows #47563680023 / Win7 #47563680043 / macOS #47563680025 — **SUCCESS**.
- Windows/Win7 Defender + post-scan integrity — **PASS**.
- Test publisher #47681414488 — **SUCCESS**.
- markers: stable `10.28-r3`; full `10.28-r8`.

## r8 UI slice — Issue #556
- report «Стан документів транспортних засобів»: small-viewport layout fixed;
- date/calendar, filters, summary, actions separated into rows;
- deterministic Tk stress viewport 900×540 protected by live regression;
- no physical DPI acceptance claim;
- no data/calculation/storage/report-content/filename/official-form change;
- #556 remains OPEN; #164/#290 are separate.

## Recovery 10.28-r8 TEST — IN PROGRESS
- Public multilingual docs closeout is in progress.
- Next: private `profile/taxo` sync → separate Drive checkpoint #51 → full read-back → final marker.
- Product source/tag/8 assets must remain unchanged.
- No r9 product work before closure.

## Previous recovery
- 10.28-r7 TEST — **CLOSED / COMPLETE**; public #862/#863; Drive checkpoint #50; final 10/10 PASS.
- 10.28-r6 TEST — **CLOSED / COMPLETE**; public #855/#856; Drive checkpoint #49; final 10/10 PASS.
