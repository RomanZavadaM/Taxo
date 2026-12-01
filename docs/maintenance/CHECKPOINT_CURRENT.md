# CHECKPOINT_CURRENT — Taxo

**01.12.2026 — Stable/Latest 10.26-r4; Current Test v10.26-r10 published as prerelease=true, 8 canonical assets, exact target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`; publisher #46639423269 — SUCCESS.**

## Stable / Latest
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test — r10
- product/tag target: `8fd14f9a1fea053176e7d71422e79eb95cea7b90`
- product PR #756; trigger PR #757 merge `9e1180218a9f28bbacf4fdff0fdfa82fa5a10e5a`
- publisher #46639423269 SUCCESS
- START #46638430057 — 1835/1835 PASS
- Windows #46638429997 — SUCCESS
- Win7 #46638429939 — SUCCESS
- macOS Intel/ARM #46638429926 — SUCCESS
- Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r10

## r10 scope
- architecture-only Issue #290 slice
- waybill odometer/mileage domain extracted from `main.py`
- owner: `src/taxo/waybill_odometer.py`
- `main.py`: 15 738 → 15 617 lines
- no Tk or `main` dependency in extracted module
- legacy `main.<function>` API preserved by import/re-export
- no schema, business behavior, plan/fact, storage or user-data change
- post-extraction no-growth regression added

## Document catalog closeout
- fresh post-r9 inventory found no additional honest file-bearing source domain
- Issue #289 is CLOSED / completed
- generated Output remains excluded as a synthetic source family
- existing r5–r9 source ownership and exact navigation remain unchanged

## Stable r4 acceptance retained
Flexible TCC many-to-many remains unchanged; vehicle may have zero TCC people and still remain/export in the statement; operational driver assignment remains separate.

## Recovery r10 — CLOSED / COMPLETE
- public docs/recovery PR #758 merged as `0a3c2d1d7371b0e38a36257f2ca34ce54c94fed6`;
- private `profile/taxo` anchor: `ee18b00f7912a665763b02b55dd6f3ef644998e5`;
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r10_TEST` / `1KUB1DSjLaEl2c-69XPXl8HyUNuoKVz3B`;
- folder count: exactly 10 standard recovery documents;
- full repeated read-back: 10/10 PASS after stale copies found by the first check were corrected;
- version-bearing copies confirm Current Test r10 exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`, publisher #46639423269 and Stable r4;
- GitHub remains canonical; Drive is docs/recovery backup only;
- no 10.27-r1 code has started.

## Next
Fresh chat → live reconciliation → Issue #290 → next free revision **10.27-r1** → one small behavior-preserving extraction.
