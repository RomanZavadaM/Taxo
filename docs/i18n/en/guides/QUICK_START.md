# Quick start — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47552575001 SUCCESS. r7 aligns the **Sections** menu with the personnel sidebar: ordinary navigation now has one canonical **Personnel** → Registry route; duplicate **Timesheet** and **Driver schedule** section entries are removed from that menu, while legacy/core/service routes and the underlying functions remain available through Personnel/compatibility routes. DB/schema, plan/fact, calculations, storage/backup, report content, filename helpers and official forms are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

## Choose a package
For ordinary work use **Stable/Latest 10.28-r3**. Current Test is v10.28-r6; Stable/Latest remains v10.28-r3.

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
Stable 10.28-r3 supports Ukrainian, English, German, Spanish, French, Korean, Japanese and Simplified Chinese. Choose **Language** from the application menu. The choice is saved and takes effect after restart. Localization changes display text only and does not rewrite working data or official Ukrainian output forms.

## Shared storage
For SMB/NAS use the existing exclusive-workspace rules. For OneDrive/Dropbox/Google Drive, close Taxo on the first computer, wait for sync to finish, then open it on the second computer.

## After update
Verify startup, personnel/roles, one schedule/timesheet record, one vehicle document, one document from the catalog and a backup/restore test before relying on the updated installation.

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Within the 10.28 line, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
