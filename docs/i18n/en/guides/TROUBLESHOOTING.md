# Troubleshooting

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

If a file was saved but did not open, check the path in the message. Open it from that folder or try again in the report window.

In the vehicle document report, choose PDF or Excel and save. Open latest reopens the last file successfully saved in this window. Switching formats or cancelling a save leaves that file available.

When you change a route, maintenance or repair form, or a tachograph interval, closing or cancelling asks for confirmation. Choose No to keep editing or Yes to discard changes.

Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.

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

## Windows Defender / SmartScreen

Download ready-to-run builds only from the official Stable release and verify SHA-256 against `SHA256SUMS_v10_29_r9.txt`. Do not disable Defender or SmartScreen globally. If Windows blocks or quarantines a file, verify the checksum first and review **Windows Security → Protection history**. Bypass a SmartScreen warning only for a verified file from the official release; if the SHA-256 does not match, do not run it.

## macOS blocks the application

Extract the ZIP completely. If Gatekeeper blocks `Taxo.app`, verify the package came from the official Stable release and its checksum matches, then use **Control-click → Open** or **System Settings → Privacy & Security → Open Anyway**. Do not disable macOS security globally.

## The portable folder was moved or data appears missing

Moving the application folder must not move or delete the working workspace: data is stored separately. If you see an empty database after moving the program, do not re-enter data; first verify the selected workspace. For moving data to another computer use **Full copy / transfer**.

## Backup will not open or restore fails

Do not unpack a backup manually over a live workspace and do not replace individual SQLite files. Restore through Taxo into a new/empty folder. If the archive is damaged, fails integrity validation, or a required managed file is missing, stop and use another verified backup; Taxo intentionally reports such losses instead of hiding them.

## Logs and safe diagnostic data

Technical logs are stored in the workspace `Logs` directory; also check `Taxo_errors.log` when an error is reported. Usually the Taxo version, OS/architecture, exact steps, error text/screenshot and the relevant log file are enough for diagnosis. Do not post a working SQLite database, scans or personal documents in a public issue.
