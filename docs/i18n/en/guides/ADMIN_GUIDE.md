# Taxo administration guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-10:** **Stable/Latest = v10.29-r8**, exact immutable source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 clean Stable assets, prerelease=false, GitHub Latest. **Previous Stable / rollback = v10.29-r1**. There is no newer Current Test at this time. Stable promotion publisher #48631111429 / run #159 SUCCESS; the tag and product source were not moved and the product was not rebuilt. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. r8 is a behavior-preserving Issue #290 step; UI, DB/schema, plan/fact, calculations/reports, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Workspace
The workspace is the root of all mutable data. Keep it separate from program files. It may be local, SMB/NAS or a synchronized folder, but only one Taxo instance may own it at a time according to the workspace lock.

For synchronized cloud folders, never work concurrently on two computers. Close the first instance, wait for sync, then start the second.

## Backups
Use regular lightweight backups and periodic full workspace copies. Before upgrades, mass registry imports, schema-sensitive work or bulk corrections, create a backup. A restore must validate databases and managed file families; a stored path alone is not enough.

## Updates
Install/update program binaries without replacing the workspace. After update check startup, workspace selection, personnel, vehicle documents, timesheet, document catalog and backup.

## Languages
10.27-r3 stores the selected UI locale as a setting. Ukrainian remains canonical in stored business data. Changing UI language must not migrate or rewrite the database.

## Security and dependencies
Use only official GitHub release assets and verify SHA-256. Taxo packages are scanned by the Windows/Win7 malware gate and post-scan integrity check before release. New dependencies must satisfy the project license policy; PyMuPDF/fitz is prohibited.

## Recovery
If a workspace is unavailable, select another existing or new workspace through the application workflow. Do not copy random database files into the installation folder. For migration, use the full-copy/restore path documented by Taxo.

## Stable 10.29-r8 — update

- Stable/Latest is **v10.29-r8**, exact product source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- The GitHub Stable asset filenames use the clean `Taxo_v10_29_r8_...` format, but the published **portable ZIPs** still create a top-level folder containing `candidate_r8` after extraction. This is a known 10.29-r8 packaging issue found by the final release-readiness audit; `Taxo.exe` / `Taxo.app` still report version 10.29-r8.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r8 requires no data migration.
