# Working with personnel

<!-- TAXO_RELEASE_STATE_START -->
> **[Stable release 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Previous release 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Create one record per employee. Assign roles with effective dates in that record. Check the month and actual hours before generating P-5.

In the P-5 timesheet, choose a format and save the report. Use Open latest to view the saved file again.

Scroll through the order preview. Document creation, printing and closing remain accessible. Editing is available only for orders that allow changes.

Back up your workspace before upgrading. The database schema is unchanged and no migration is required.

- Direct **Timesheet / Schedules / Reports** entries are restored; **Employees → Registry / Planning / Timesheet / Reports** remains available as an additional route.


## P-5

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
