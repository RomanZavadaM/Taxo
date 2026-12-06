# Taxo 10.28-r8 — звіт документів ТЗ на малому viewport

10.28-r8 — вузький UI-крок Issue #556 після повністю закритого recovery 10.28-r7. Ревізія виправляє підтверджений live-Tk clipping у вікні **«Стан документів транспортних засобів»** без зміни даних або логіки звіту.

## Що підтверджено до виправлення

Test-only probe PR #864 на exact pre-version head `a65a4c8ae849800a49b923b21fab855e6a51bfa4` відтворив проблему при `900×540` і enlarged Tk metrics:

- фільтр **«Тільки проблемні / попередження»** не був mapped;
- START regression зупинився на новому guard: **1930 tests, 1 failure**;
- попередні 1929 regression-тестів залишилися без нових failures.

Це deterministic Tk scaling stress reproduction, а не твердження про фізичний Windows 150% DPI acceptance.

## Що змінено

У `src/taxo/vehicle_documents_report_ui.py` змінено тільки компонування:

- дата й календар лишаються у верхньому рядку;
- два фільтри винесені в окремий повноширинний рядок;
- підсумок звіту винесений у власний рядок footer;
- дії **Оновити / Формат / Зберегти… / Закрити** лишаються окремим action-row;
- таблиця та горизонтальна/вертикальна прокрутка збережені.

Не змінюються DB/schema, plan/fact, правила строків документів, PDF/XLSX content, filename helper, storage/backup, офіційні форми або інші модулі.

## Pre-version gate

PR #864, final head `b6d294b5a1188d837dbaf9971838b745701bb499`, merged to main as `f38ae0d77fbeff8f2caed9a1b32f052800bd913d`.

Перевірки bounded slice:

- START #47560110137 — **1930/1930 PASS**;
- Windows #47560110116 — **SUCCESS**, Defender/integrity PASS;
- Windows 7 #47560110093 — **SUCCESS**, Defender/integrity PASS;
- macOS #47560110088 — **ARM64 + x86_64 SUCCESS**.

## Candidate / release boundary

Під час candidate gate:

- machine identity: **10.28-r8**;
- Stable/Latest лишається **v10.28-r3**;
- опублікований Current Test до завершення r8 — **v10.28-r7**;
- `.release/full-current` навмисно лишається **10.28-r7**.

Після повного candidate gate окремий release-finalization PR синхронізує `.release/full-current = 10.28-r8`. Його merge commit стане immutable exact product source і повторно пройде exact-source START/Windows/Windows 7/macOS + security/integrity gate перед публікацією Current Test prerelease.

## Межа #556

Ця ревізія закриває один конкретний viewport regression. **Issue #556 лишається OPEN** для physical/manual DPI 100/125/150%, 1024×768/1366×768, повної open→change→cancel→save→reopen матриці, keyboard/focus та єдиної політики незбережених змін.


## Candidate gate — підтверджено

Release-candidate PR #865, final head `5decce8849db1d75b587e8d28a0c613dab4b485c`, merged to main as `c0c7a69a335952f893ac81ef969c40cd10e810ec`:

- START #47562040171 — **1931/1931 PASS**;
- Windows #47562040122 — **SUCCESS**, Defender/integrity PASS;
- Windows 7 #47562040115 — **SUCCESS**, Defender/integrity PASS;
- macOS #47562040134 — **ARM64 + x86_64 SUCCESS**.

## Release finalization

Окремий finalization синхронізує `.release/full-current = 10.28-r8` і залежні release guards. Stable/Latest лишається **v10.28-r3**. Merge commit finalization PR є immutable exact product source; після merge він має окремо пройти exact-source START/Windows/Windows 7/macOS + Defender/integrity gate перед публікацією Current Test `v10.28-r8`.

## Exact-source gate і публікація

Release-finalization PR #866 merged as immutable exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765` with `.release/full-current = 10.28-r8` and Stable marker unchanged at `10.28-r3`.

Exact-source evidence:
- START #47563680029 — **1931/1931 PASS**;
- Windows #47563680023 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47563680043 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47563680025 — **ARM64 + x86_64 SUCCESS**.

Publisher-trigger PR #867 merged as `8ccca867f1b850aaf7320acb733a1f3038f59c83` with an explicit `exact product source 1c033aaacb8f725de4b4c70b57b6499303db5765` resolver token. Publisher #47681414488 completed **SUCCESS**.

Published release:
- tag: `v10.28-r8`;
- target: `1c033aaacb8f725de4b4c70b57b6499303db5765`;
- prerelease: `true`;
- exactly **8 canonical assets**;
- Stable/Latest remains `v10.28-r3`.

Issue #556 remains **OPEN** for physical/manual DPI and the broader UI acceptance matrix.
