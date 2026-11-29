# CHECKPOINT_CURRENT — Taxo

**29.11.2026 — Stable/Latest 10.26-r1; Current Test 10.26-r2.**

## Stable / Latest
- v10.26-r1
- exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`
- 8 canonical assets
- prerelease=false, GitHub Latest
- promotion PR #701 → main `bcc78dae69422b7638f904ba38766ff59d9d07c3`

## Current Test
- v10.26-r2
- exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`
- 8 canonical assets
- prerelease=true
- product PR #703; release-trigger PR #704; publisher #46304908466 SUCCESS
- exact-source START #46303617483 — 1780/1780 PASS
- Windows #46303617279, Win7 #46303617281, macOS #46303617233 — SUCCESS
- Windows/Win7 Defender + post-scan integrity PASS

## Previous stable / rollback
- v10.25-r10
- exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`
- 8 canonical assets

## Acceptance
Stable 10.26-r1 exposes «Працівники для ТЦК…» directly for the selected vehicle while preserving the separate operational driver↔vehicle assignment.

Current Test 10.26-r2 fixes the known in-place edit gap: explicit «Редагувати…», double-click edit, validity dates/note update without remove + re-add, visible note column, overlap guard and clearer remove semantics.

Issue #237 remains OPEN until manual owner UI acceptance. Verify persistence after reopen, VOS/rank/address and independence from the operational driver.

**Unified document storage remains NOT STARTED.**
