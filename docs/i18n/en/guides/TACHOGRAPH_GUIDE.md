# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-07:** **Stable/Latest = v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with the same 8 canonical assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/integrity PASS. Test publisher #47823128673 and Stable promotion publisher #47826029577 both succeeded; promotion reused the same tag/source/assets with no rebuild or tag move. Previous Stable / rollback is **v10.28-r3**. r1 restores direct **Timesheet / Schedules / Reports** entries while keeping **Employees → Registry / Planning / Timesheet / Reports** as an additional route. DB/schema, plan/fact, storage/backup and official forms are unchanged. Issues #164/#556 remain OPEN for broader/manual UX acceptance.
<!-- TAXO_RELEASE_STATE_END -->

Taxo supports analogue tachograph chart scans as a separate source-owned domain.

## Workflow
1. select driver/vehicle and chart date;
2. add or open a scan;
3. use recognition as a candidate only;
4. review/edit detected intervals;
5. confirm the verified intervals;
6. use reports/statistics as needed.

A scan file is stored in the tachograph storage area and referenced by a stable record ID. The unified document catalog exposes it read-only and can navigate to the exact tachograph record.

Automatic recognition is not an official fact by itself. A responsible user must verify the result before it is used in working-time analysis.

Tachograph database and scan bytes participate in backup according to the established backup options/full-copy rules.

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
