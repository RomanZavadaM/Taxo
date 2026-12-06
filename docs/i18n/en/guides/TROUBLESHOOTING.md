# Troubleshooting

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-06:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r9**, exact source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets; START 1938/1938 + platform/security PASS; publisher #47690626094 SUCCESS. r9: Issue #290, 12 pure helpers → `src/taxo/worklog_segments.py`; `main.py` 15,414 → 15,172. No UI/DB/storage/forms/user-behavior change; #290 OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Taxo does not start
Make sure the full package was extracted/installed. For START.bat, do not run from inside a ZIP and verify that requirements and `taxo_app.py` are beside it.

## Workspace cannot be opened
Check that the path exists and is writable and that another Taxo instance is not holding the workspace lock. For synchronized folders, wait for sync and avoid concurrent use.

## A managed document says the copy is missing
A path in the database is not proof that bytes exist. Check the managed workspace folder and a known-good full backup. If neither source nor backup bytes exist, Taxo cannot recreate the original file.

## A report has no fact
Plan and fact are separate. Enter/confirm fact or explicitly use the report option that permits plan substitution.

## UI language did not change
10.27-r3 applies the saved language after restarting Taxo. Changing language does not rewrite the database.

## Installer language is wrong
Restart the installer and select one of the eight supported languages. Application language is selected separately inside Taxo.

## After an update
Verify startup, workspace, one employee/role, one vehicle document, one timesheet day, document catalog open/source navigation, and backup/restore. If a new package is suspected, keep the previous Stable release as rollback and do not overwrite the workspace with program files.

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
