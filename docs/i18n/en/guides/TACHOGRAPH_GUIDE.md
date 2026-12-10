# Tachograph guide

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-10:** **Stable/Latest = v10.29-r8**, exact immutable source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 clean Stable assets, prerelease=false, GitHub Latest. **Previous Stable / rollback = v10.29-r1**. There is no newer Current Test at this time. Stable promotion publisher #48631111429 / run #159 SUCCESS; the tag and product source were not moved and the product was not rebuilt. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS. r8 is a behavior-preserving Issue #290 step; UI, DB/schema, plan/fact, calculations/reports, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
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

## Stable 10.29-r8 — update

- Stable/Latest is **v10.29-r8**, exact product source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- The GitHub Stable asset filenames use the clean `Taxo_v10_29_r8_...` format, but the published **portable ZIPs** still create a top-level folder containing `candidate_r8` after extraction. This is a known 10.29-r8 packaging issue found by the final release-readiness audit; `Taxo.exe` / `Taxo.app` still report version 10.29-r8.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r8 requires no data migration.
