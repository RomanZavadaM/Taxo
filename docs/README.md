# Документація Taxo

## Актуальний стан — 08.12.2026

- **Current Test:** **10.29-r6**, exact source `637356e7c5df694d68f4119e2231e696a8887308`, 8 assets, prerelease=true; START **1990/1990 PASS** + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS; publisher #48389929945 / run #156 SUCCESS; architecture-only Issue #290, no user-visible behavior change.
- **Stable / Latest:** **10.29-r1**, exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets, prerelease=false, GitHub Latest; START **1949/1949 PASS** + Windows/Win7/macOS Intel+ARM + Defender/integrity PASS; Stable publisher #47826029577 SUCCESS.
- **Stable asset names:** clean `Taxo_v10_29_r1_...` names after owner-approved maintenance #890 / publisher #47853783486; package bytes unchanged, checksum manifest refreshed for filenames.
- **Previous Stable / rollback:** 10.28-r3, exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- r5 — clock-duration helpers moved from `main.py` to `src/taxo/clock_durations.py`; `main.py` 15 041 → 15 018; no behavior/data change.
- r4 — personnel employment/name helpers moved from `main.py` to `src/taxo/personnel_values.py`; `main.py` 15 057 → 15 041; no behavior/data change.
- r3 — historical monthly-shift helper extraction; `main.py` 15 120 → 15 057.
- r1 — owner-reported navigation regression repair: direct **Табель обліку / Графіки / Звіти** restored; Personnel local navigation preserved; regression tests now require primary routes.
- explicit menu comparison against Stable r3 found no missing primary section.
- r10/r9/r4/r3 remain historical Issue #290 architecture slices; their behavior/data boundaries are unchanged.
- r8 remains historical Issue #556 small-viewport work.
- r7/r6 remain historical Issue #164 decisions, but their “hide duplicate primary routes” UX contract was **superseded by 10.29-r1**.
- Stable localization boundary: uk/en/de/es/fr/ko/ja/zh-CN, display-only.
- Історичні release notes/audits не переписуються як поточний стан.

## Користувацькі довідки
- [Короткий старт](guides/QUICK_START.md)
- [Повна інструкція користувача](guides/USER_MANUAL.md)
- [Адміністрування, workspace і backup](guides/ADMIN_GUIDE.md)
- [Персонал](guides/PERSONNEL_GUIDE.md)
- [Звіти й друк](guides/REPORTS_GUIDE.md)
- [Експлуатація та СТОІР](guides/OPERATIONS_STOIR_GUIDE.md)
- [Тахограф](guides/TACHOGRAPH_GUIDE.md)
- [Типові проблеми](guides/TROUBLESHOOTING.md)

## Система і дані
- [Огляд системи](SYSTEM_OVERVIEW.md)
- [Модель даних і зберігання](DATA_MODEL_AND_STORAGE.md)
- [Збереження документів та AI-класифікація](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Стан продукту](PRODUCT_STATUS.md)

## Розробка / recovery
- [START_HERE](../START_HERE.md)
- [HANDOFF_CURRENT](../HANDOFF_CURRENT.md)
- [PROJECT_STATE](../PROJECT_STATE.md)
- [Release index](releases/RELEASE_INDEX.md)
- [Release notes 10.29-r8 — Stable/Latest](releases/RELEASE_NOTES_v10.29-r8.md)
- [Historical release notes 10.29-r7](releases/RELEASE_NOTES_v10.29-r7.md)
- [Historical release notes 10.29-r6](releases/RELEASE_NOTES_v10.29-r6.md)
- [Historical release notes 10.29-r5](releases/RELEASE_NOTES_v10.29-r5.md)
- [Release notes 10.29-r4 — historical Test](releases/RELEASE_NOTES_v10.29-r4.md)
- [Release notes 10.29-r3 — historical Test](releases/RELEASE_NOTES_v10.29-r3.md)
- [Release notes 10.29-r2 — historical Test](releases/RELEASE_NOTES_v10.29-r2.md)
- [Release notes 10.29-r1 — Stable](releases/RELEASE_NOTES_v10.29-r1.md)
- [Release notes 10.28-r10 — historical Test](releases/RELEASE_NOTES_v10.28-r10.md)
- [Release notes 10.28-r7 — Test](releases/RELEASE_NOTES_v10.28-r7.md)
- [Release notes 10.28-r6 — historical Test](releases/RELEASE_NOTES_v10.28-r6.md)
- [Release notes 10.28-r5 — historical Test](releases/RELEASE_NOTES_v10.28-r5.md)
- [Release notes 10.28-r4 — historical Test](releases/RELEASE_NOTES_v10.28-r4.md)
- [Release notes 10.28-r3 — Stable](releases/RELEASE_NOTES_v10.28-r3.md)
- [Release notes 10.28-r2](releases/RELEASE_NOTES_v10.28-r2.md)
- [Release notes 10.28-r1](releases/RELEASE_NOTES_v10.28-r1.md)
- [Release notes 10.27-r10](releases/RELEASE_NOTES_v10.27-r10.md)
- [Release notes 10.27-r9](releases/RELEASE_NOTES_v10.27-r9.md)
- [Release notes 10.27-r8](releases/RELEASE_NOTES_v10.27-r8.md)
- [Release notes 10.27-r7](releases/RELEASE_NOTES_v10.27-r7.md)
- [Release notes 10.27-r4 — Stable](releases/RELEASE_NOTES_v10.27-r4.md)
- [Release notes 10.27-r3](releases/RELEASE_NOTES_v10.27-r3.md)
- [Release notes 10.27-r2](releases/RELEASE_NOTES_v10.27-r2.md)
- [Release notes 10.27-r1](releases/RELEASE_NOTES_v10.27-r1.md)
- [Release notes 10.26-r10](releases/RELEASE_NOTES_v10.26-r10.md)
- [Release notes 10.26-r9](releases/RELEASE_NOTES_v10.26-r9.md)
- [Release notes 10.26-r8](releases/RELEASE_NOTES_v10.26-r8.md)
- [Release notes 10.26-r7](releases/RELEASE_NOTES_v10.26-r7.md)
- [Release notes 10.26-r6](releases/RELEASE_NOTES_v10.26-r6.md)
- [Release notes 10.26-r5](releases/RELEASE_NOTES_v10.26-r5.md)
- [Stable closeout audit 10.26-r4](maintenance/STABLE_CLOSEOUT_10_26_R4_2026-11-30.md)

Історичні release notes і audits зберігаються як історія та не використовуються замість live state.
