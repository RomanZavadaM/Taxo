# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-04:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r4**, exact product source `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS. r4 is architecture-only: duration-value helpers moved to `src/taxo/duration_values.py`; user behavior, DB/schema, plan/fact, storage/backup, user data and official Ukrainian output forms are unchanged.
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

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
