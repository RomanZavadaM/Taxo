# Working with personnel

<!-- TAXO_RELEASE_STATE_START -->
> **Release state — 2026-12-05:** Stable/Latest is **v10.28-r3**. Current Test is **v10.28-r7**, exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM and Defender/integrity all PASS; publisher #47552575001 SUCCESS. r7 aligns the **Sections** menu with the personnel sidebar: ordinary navigation now has one canonical **Personnel** → Registry route; duplicate **Timesheet** and **Driver schedule** section entries are removed from that menu, while legacy/core/service routes and the underlying functions remain available through Personnel/compatibility routes. DB/schema, plan/fact, calculations, storage/backup, report content, filename helpers and official forms are unchanged.
<!-- TAXO_RELEASE_STATE_END -->

## Personnel navigation in Current Test 10.28-r6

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

## Stable 10.28-r3 — update

- Stable / Latest is **v10.28-r3**, exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`, with 8 verified assets.
- Compared with v10.27-r4, r1/r2 make prepared DOCX/PDF suggested filenames readable and remove internal IDs; r3 is architecture-only and moves route-schedule/time helpers to `src/taxo/route_schedule.py`.
- r3 does not change UI/business behavior, DB/schema, plan/fact, workspace/storage, user data or official Ukrainian output forms.
- Workspace data stays outside the release. Make a backup before an upgrade; this release does not require a data migration.
