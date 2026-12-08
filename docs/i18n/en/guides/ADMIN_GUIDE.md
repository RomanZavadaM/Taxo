# Taxo administration guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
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

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
