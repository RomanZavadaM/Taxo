# Taxo — current checkpoint

**29.11.2026 — Stable/Latest 10.25-r10; Current Test 10.26-r1.**

## Stable / Latest
- v10.25-r10
- exact product source `020d507ba40f565eb2e225d8dcb538188a3909a0`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test
- v10.26-r1
- exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`
- 8 canonical assets
- prerelease=true
- START #46291940290: 1776/1776 PASS
- Windows #46291940374, Win7 #46291940350, macOS #46291940315: SUCCESS
- Defender/integrity: PASS
- publisher #46293063554: SUCCESS

## Acceptance
10.26-r1 exposes «Працівники для ТЦК…» directly for the selected vehicle while preserving the separate operational driver↔vehicle assignment.

Issue #237: OPEN until manual owner acceptance.
Unified document storage: NOT STARTED.


## Known pre-acceptance UX gap
- Existing TCC assignment cannot be edited in place in 10.26-r1; only Add / Copy operational / Remove are exposed.
- Validity dates/note therefore require remove + re-add.
- Remove confirmation wording «лише з цієї відомості» may be misleading for the shared TCC assignment scope.
- Issue #237 remains OPEN. No next product revision until owner acceptance.
