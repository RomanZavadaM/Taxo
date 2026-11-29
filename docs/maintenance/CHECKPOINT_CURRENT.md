# CHECKPOINT_CURRENT — Taxo

**29.11.2026 — Stable/Latest 10.26-r2; Current Test 10.26-r3.**

## Stable / Latest
- v10.26-r2
- exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`
- 8 canonical assets
- prerelease=false, GitHub Latest
- Stable publisher #46307587812 — SUCCESS

## Current Test
- v10.26-r3
- exact product source `9bc49065483b26a58064ce6f632bc82751018504`
- 8 canonical assets
- prerelease=true
- START #46313632300 — 1790/1790 PASS
- Windows #46313632171, Win7 #46313632186, macOS #46313632195 — SUCCESS
- Windows/Win7 Defender + post-scan integrity PASS
- release-trigger PR #716 merged as `507dafe6749f3667dbcc008ee32449c17c024f66`
- publisher #46314751795 — SUCCESS

## Acceptance
10.26-r3 closes the owner-reported gap where a selected/non-active TCC worker could disappear from the statement:
- driver-first assignment remains explicit and separate from the operational driver;
- validity must cover the statement date;
- persisted link is read back before commit;
- statement/PDF/XLSX use the same worker on the same date;
- own/balance vehicle export is blocked when no persisted TCC worker exists.

Issue #710 remains **OPEN** until manual owner acceptance.

## Next
Manual acceptance of v10.26-r3. Stable remains v10.26-r2 unless the owner explicitly promotes r3.

**Unified document storage remains NOT STARTED as a new code revision; its preflight is recorded in Issue #289.**
