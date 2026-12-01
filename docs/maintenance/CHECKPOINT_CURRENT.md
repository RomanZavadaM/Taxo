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
- START #46637419029 — **1835/1835 PASS**
- Windows #46637419044 — SUCCESS
- Win7 #46637418941 — SUCCESS
- macOS Intel/ARM #46637418969 — SUCCESS
- Defender/integrity — PASS
- release markers: stable-current=r4, full-current=r10

## r10 scope — Issue #290
- behavior-preserving architecture extraction only
- `main.py`: 15 738 → 15 617 lines
- new owner: `src/taxo/waybill_odometer.py`
- extracted: odometer/route-distance parsing, forecast/display, consistency warnings, save/read of waybill odometer readings
- old `main.<function>` compatibility retained
- no Tk/`main` dependency in the new module
- no schema, plan/fact, user-file or Stable change
- post-extraction no-growth regression protects `main.py`

## Issue #289
- CLOSED / completed after fresh post-r9 inventory
- generated `Output` remains excluded from source discovery
- existing catalog source families and storage semantics remain unchanged

## Stable r4 acceptance retained
Flexible TCC many-to-many remains unchanged; vehicle may have zero TCC people and still remain/export in the statement; operational driver assignment remains separate.

## Recovery closeout — OPEN
- product/release complete;
- public multilingual docs are being synchronized;
- private profile + new Drive checkpoint/read-back remain;
- GitHub remains canonical; Drive is docs/recovery backup only;
- do not start 10.27-r1 before CLOSED / COMPLETE.

## Next
Public docs → private profile → new Drive checkpoint with exactly 10 standard recovery documents → full read-back → final CLOSED / COMPLETE marker.
