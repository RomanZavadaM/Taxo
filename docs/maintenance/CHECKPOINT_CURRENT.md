# CHECKPOINT_CURRENT — Taxo

**30.11.2026 — Stable/Latest 10.26-r2; Current Test 10.26-r4.**

## Stable / Latest
- v10.26-r2
- exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`
- 8 canonical assets
- prerelease=false, GitHub Latest

## Current Test
- v10.26-r4
- exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`
- 8 canonical assets
- prerelease=true
- START #46379830771 — 1795/1795 PASS
- Windows #46379830692, Win7 #46379830588, macOS #46379830600 — SUCCESS
- Windows/Win7 Defender + post-scan integrity PASS
- release-trigger PR #720 merged as `c6d918ca848913f8a7723f7421f44b01ac2375e6`
- publisher #46381757326 — SUCCESS

## Acceptance
10.26-r4 restores the required flexible TCC model:
- same driver may be assigned to several vehicles;
- a vehicle may have 0, 1 or several TCC workers;
- own/balance vehicle without worker stays in the statement;
- PDF/XLSX may contain a blank worker field for such a vehicle;
- missing worker is not a validation error;
- operational driver relation remains separate.

Issue #710 remains **OPEN** until manual owner acceptance.

## Next
Manual acceptance of v10.26-r4. Stable remains v10.26-r2 unless the owner explicitly promotes r4.

**Unified document storage remains NOT STARTED as a new code revision; its preflight is recorded in Issue #289.**
