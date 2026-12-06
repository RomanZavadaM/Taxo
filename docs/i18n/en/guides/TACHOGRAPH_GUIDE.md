# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-06:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r8**, exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets; START 1931/1931, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47681414488 SUCCESS. r8 fixes confirmed clipping in the **Vehicle document status** report on a small viewport by placing date, filters, summary and actions on separate rows. Report data, PDF/XLSX content, DB/schema, plan/fact, filename helper and storage/backup are unchanged. Issue #556 remains OPEN for physical/manual DPI and broader UI acceptance.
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
