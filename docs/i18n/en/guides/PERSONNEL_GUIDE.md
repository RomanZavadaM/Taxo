# Working with personnel

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-08:** **Stable/Latest = v10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 cleanly named Stable assets. **Current Test = v10.29-r3**, exact immutable source `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/integrity PASS; publisher #48076529394 / run #153 SUCCESS. r3 is a bounded behavior-preserving Issue #290 step: `monthly_shift_report_filename`, `_monthly_shift_print_cell`, and `_split_month_days_a4` moved from `main.py` to `src/taxo/monthly_shift_values.py`; `main.py` 15,120 → 15,057 lines. UI, DB/schema, plan/fact, calculations and report contents, storage/backup, official forms, and user data are unchanged. Issues #164/#290/#556 remain OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Use the single top-level **Personnel** entry. Inside it, switch between **Registry / Planning / Timesheet / Reports**. The existing Driver schedule remains available through **Personnel → Planning**. Legacy/core/service routes are preserved internally for compatibility; employee data, plan/fact rules and calculations are unchanged.


## P-5 report UX from 10.28-r5 (still current in r6)

In Personnel → Reports, choose **PDF — for printing** or **Excel — for editing** and use one **Save…** button. **Open last** follows the selected format. P-5 data, plan/fact substitution rules and report contents are unchanged.

## Employee registry
Enter an employee once. Core employment data and special roles are separate. Roles have date ranges so history is preserved. A person may hold several roles when their time intervals do not conflict.

## Registry/state data
Use the personnel data center for supported official XLSX files. Taxo identifies the supported file type, shows a preview and lets the user reconcile, fill empty fields or accept non-conflicting changes. Empty external fields never erase local values automatically. Identity conflicts require manual review.

## Employee documents
A document can be **required** and **validity-controlled** independently. Managed file copies are stored in `Data/EmployeeDocuments`. Archiving an old record does not remove the requirement for that document type.

Control screens show missing required documents, missing expiry dates when required, expired/expiring documents, missing managed copies and valid records.

## Scheduling
The simple monthly schedule supports common patterns (Mon–Fri, 2/2, 3/3, every day and selected weekdays). Detailed planning supports roles, exact times, overnight D+ handling, locations and custom cycles. Existing fact and absences are not silently overwritten.

Driver route schedules remain a specialised separate plan. Employee-facing PDF/Excel output includes only explicitly selected employees.

## Work regimes and absences
Work regimes define the norm; do not assume eight hours is universal. Absences have priority in the timesheet without deleting historical plan. Doctor/mechanic absence also prevents silent use as on-duty staff.

## P-5 and balances
P-5 reports distinguish plan and fact. If plan exists without fact, the user explicitly decides whether to substitute plan for the output. Weekly/monthly balances show norm, plan, fact and deviations.

## Stable 10.29-r1 — update

- Stable/Latest is **v10.29-r1**, exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, with 8 canonical assets.
- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.
- Published Stable packages use clean `Taxo_v10_29_r1_...` names without the internal `candidate` marker. The 7 ZIP/EXE/START assets were not rebuilt and keep the same asset IDs/SHA-256; only the checksum manifest was refreshed for the new filenames.
- Workspace data stays outside the release. Make a backup before upgrading; 10.29-r1 requires no data migration.
