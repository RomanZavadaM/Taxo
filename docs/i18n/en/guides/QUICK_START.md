# Quick start — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

On Windows, extract the entire portable ZIP to a separate folder and run Taxo.exe. Windows 7 has a separate build. On Mac, choose arm64 for Apple Silicon or x86_64 for Intel.

Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

In the vehicle document report, choose PDF or Excel and save. Open latest reopens the last file successfully saved in this window. Switching formats or cancelling a save leaves that file available.

- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.

## Choose a package

Windows has installed and portable packages; Windows 7 SP1 x64 uses the dedicated Windows7_x64 package. macOS has arm64 and x86_64 portable packages. START.bat is mainly for source testing and requires the documented Python environment.

Do not run START.bat directly from inside a ZIP. Extract the complete archive first.

## First launch
Choose a separate workspace such as `TaxoData`. The workspace stores databases, managed documents, scans, backups, output and logs. Do not mix it with the application installation directory.

Fill in, in order:
1. company details;
2. employees/drivers;
3. vehicles;
4. routes;
5. document numbering/series;
6. schedules;
7. working-time data.

Create a backup before real use and before mass corrections or upgrades.

## Language
Stable 10.29-r9 supports Ukrainian, English, German, Spanish, French, Korean, Japanese and Simplified Chinese. Choose **Language** from the application menu. The choice is saved and takes effect after restart. Localization changes display text only and does not rewrite working data or official Ukrainian output forms.

## Shared storage
For SMB/NAS use the existing exclusive-workspace rules. For OneDrive/Dropbox/Google Drive, close Taxo on the first computer, wait for sync to finish, then open it on the second computer.

## After update
Verify startup, personnel/roles, one schedule/timesheet record, one vehicle document, one document from the catalog and a backup/restore test before relying on the updated installation.
