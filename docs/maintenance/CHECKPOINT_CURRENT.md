# Taxo — current checkpoint

**29.11.2026 — Stable/Latest 10.26-r1; новішого Test ще немає.**

## Stable / Latest
- v10.26-r1
- exact product source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`
- 8 canonical assets
- prerelease=false, GitHub Latest
- promotion PR #701 → main `bcc78dae69422b7638f904ba38766ff59d9d07c3`
- publisher #46299110501: SUCCESS

## Previous stable / rollback
- v10.25-r10
- exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`

## Acceptance
10.26-r1 exposes «Працівники для ТЦК…» directly for the selected vehicle while preserving the separate operational driver↔vehicle assignment.

Issue #237: OPEN until manual owner acceptance.
Unified document storage: NOT STARTED.


## Known pre-acceptance UX gap
- Existing TCC assignment cannot be edited in place in 10.26-r1; only Add / Copy operational / Remove are exposed.
- Validity dates/note therefore require remove + re-add.
- Remove confirmation wording «лише з цієї відомості» may be misleading for the shared TCC assignment scope.
- Issue #237 remains OPEN. No next product revision until owner acceptance.
