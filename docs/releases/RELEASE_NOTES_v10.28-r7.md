# Taxo 10.28-r7 — єдиний кадровий маршрут у меню «Розділи»

10.28-r7 — вузький UX-крок Issue #164 після fresh live audit завершеного 10.28-r6. Він доводить ordinary section navigation до того самого одного кадрового входу, який r6 вже встановив у лівому sidebar.

## Що змінюється

У меню **«Розділи»** лишається один канонічний кадровий маршрут:

- **Працівники** → новий Personnel workspace / Реєстр.

Старі ordinary section entries:

- **Працівники** → legacy driver tab;
- **Табель**;
- **Графік водіїв**

прибираються саме з меню **«Розділи»**, щоб не дублювати основний шлях.

## Що збережено

Ця ревізія не видаляє функціональність:

- sidebar-контракт r6 лишається без змін;
- локальна навігація **Реєстр / Планування / Табель / Звіти** лишається;
- **Графік водіїв** і табель лишаються доступні через Personnel та service/compatibility routes;
- legacy tabs/callbacks фізично збережені;
- service menu не скорочується.

Не змінюються DB/schema, plan/fact, розрахунки робочого часу, storage/backup, зміст або назви звітів, офіційні форми, транспорт, ТЦК, тахограф і документи.

## Межі Issues

- **#164 лишається OPEN**: simple/advanced redesign, ширший legacy/service cleanup і фізичне manual UI-приймання не входять у r7.
- **#556 не змішується** з цією ревізією: повне DPI/platform/manual acceptance лишається окремо.
- **#290 не змішується**: architecture extraction не входить у r7.

## Pre-version gate

PR #857, head `7886061abe17e393da41d778c6c1bf2a67f96372`, інтегровано в main як `35e5ce441df52339f11d4911e7705904b19d06b4`.

Перевірки bounded slice:

- START #47545604978 — **1928/1928 PASS**;
- Windows #47545604922 — **SUCCESS**, Defender/integrity PASS;
- Windows 7 #47545604980 — **SUCCESS**, Defender/integrity PASS;
- macOS #47545604927 — **ARM64 + x86_64 SUCCESS**.

## Candidate / release boundary

Під час candidate gate:

- machine identity: **10.28-r7**;
- Stable/Latest лишається **v10.28-r3**;
- опублікований Current Test до завершення r7 — **v10.28-r6**;
- `.release/full-current` навмисно лишається **10.28-r6**.

Після повного candidate gate окремий release-finalization PR синхронізує `.release/full-current = 10.28-r7`. Його merge commit стане immutable exact product source і повторно пройде exact-source START/Windows/Windows 7/macOS + security/integrity gate перед публікацією Current Test prerelease.
