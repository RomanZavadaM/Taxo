# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Check the start, end, activity and note for the disc interval. Declining to close keeps the values in the form. Choose Save to record them.

When you change a route, maintenance or repair form, or a tachograph interval, closing or cancelling asks for confirmation. Choose No to keep editing or Yes to discard changes.

Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.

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
