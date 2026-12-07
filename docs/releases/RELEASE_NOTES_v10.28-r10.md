# Taxo 10.28-r10 — винесення чистих datetime-інтервалів з main.py

10.28-r10 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого recovery 10.28-r9. Ревізія не додає нової бізнес-функції: два чисті helper-и операцій над `datetime`-інтервалами винесено з монолітного `main.py` у `src/taxo/datetime_intervals.py`.

## Що змінено

У новий pure module винесено:

- `_merge_dt_intervals`;
- `_subtract_dt_intervals`.

`main.py` імпортує та re-export-ить ті самі імена, тому історичний доступ `main.<name>` зберігається. Розмір `main.py` зменшено з **15 172** до **15 141** рядка. `START.bat` package preflight тепер вимагає `src\taxo\datetime_intervals.py`.

Новий модуль не імпортує `main`, не містить Tk, SQL, workspace paths або mutable application state. Другий helper залежить лише від першого.

Не змінюються UI, DB/schema, plan/fact, правила Бланків підтвердження, storage/backup, офіційні форми, #164 або #556.

## Pre-version gate

PR #877, exact head `33f00811d09a3d2b164dd0b5d1f529c305ee5393`, пройшов повний pre-version gate і merged у `main` як `36572691d442ae637a77686e78dfc8e4330b38f2`.

Evidence:

- START #47700196984 — **1944/1944 PASS**;
- Windows #47700196958 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47700197018 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47700196930 — **ARM64 + x86_64 SUCCESS**.

## Candidate / release boundary

На candidate-етапі machine identity піднята до **10.28-r10**. Stable/Latest лишається **v10.28-r3**, опублікований Current Test до завершення r10 — **v10.28-r9**, а `.release/full-current` навмисно лишається **10.28-r9** до окремого release-finalization checkpoint.

Після повного candidate gate окремий release-finalization PR синхронізує `.release/full-current = 10.28-r10` і лише залежні release guards. Його merge commit має стати immutable exact product source і повторно пройти START/Windows/Windows 7/macOS Intel+ARM + Defender/integrity перед guarded publisher.

Issue #290 лишається **OPEN** після цього bounded extraction.


## Candidate gate / finalization

Final candidate head `b4facfa2f680216590316eaab3bf00f6fd34f452` passed the full candidate gate:

- START #47702237961 — **1944/1944 PASS**;
- Windows #47702237880 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47702237878 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47702237943 — **ARM64 + x86_64 SUCCESS**.

The first minimal candidate bump exposed **114** historical version-identity assertions. They were synchronized from the proven candidate whitelist of PR #871 without product-logic changes and without moving `.release/full-current`.

This release-finalization branch changes `.release/full-current: 10.28-r9 → 10.28-r10` and only the dependent marker guards. Stable remains `10.28-r3`. The finalization merge commit must become the immutable exact product source and pass a fresh full exact-source gate before any publisher run.


## Published Test prerelease

Release-finalization PR #879 merged as immutable exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`.

Fresh exact-source evidence:
- START #47786821260 — **1944/1944 PASS**;
- Windows #47786821269 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47786821231 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47786821243 — **ARM64 + x86_64 SUCCESS**.

Guarded publisher-trigger PR #880 passed its protected checks and merged as `c5eb89346d1ed2582843419f802968817156adef`. Publisher #47789161383 completed **SUCCESS**.

Published release:
- tag: `v10.28-r10`;
- exact target: `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`;
- prerelease=true, draft=false;
- exactly **8 canonical assets**;
- `.release/full-current = 10.28-r10`;
- Stable/Latest remains `v10.28-r3`.

Recovery documentation is a separate docs-only checkpoint; it does not move the release tag or product source. Issue #290 remains **OPEN**.
