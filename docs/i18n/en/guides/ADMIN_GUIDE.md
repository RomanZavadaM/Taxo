# Taxo administration guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.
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

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
