# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-09:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r6**, exact immutable source `637356e7c5df694d68f4119e2231e696a8887308`, 8 assets, prerelease=true; START **1990/1990 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48389929945 / run #156 SUCCESS. r6 is a bounded behavior-preserving Issue #290 step: `format_hours`, `_month_export_items`, and `_default_export_day_type` moved from `main.py` to `src/taxo/report_export_values.py`; `main.py` 15,018 → 15,004 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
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
