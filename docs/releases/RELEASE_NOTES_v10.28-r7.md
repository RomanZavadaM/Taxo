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

## Candidate gate

Release-candidate PR #858, final head `5f430ae3d0b621e91b43e504efbb7ad53594c3fd`, merged to main as `75f8683ecbd6583f186147134fa430f47fa27825`:

- START #47546962709 — **1929/1929 PASS**;
- Windows #47546962650 — **SUCCESS**, Defender/integrity PASS;
- Windows 7 #47546962667 — **SUCCESS**, Defender/integrity PASS;
- macOS #47546962657 — **ARM64 + x86_64 SUCCESS**.

## Release finalization і immutable publication

Release-finalization PR #859 синхронізував `.release/full-current = 10.28-r7` і був merged як immutable exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.

Exact-source gate на цьому SHA:
- START #47548536547 — **1929/1929 PASS**;
- Windows #47548536597 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47548536613 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47548536540 — **ARM64 + x86_64 SUCCESS**.

Publisher-trigger PR #861 merged as `50addf806100dd97261f21e7b827ecf1eca3985f`; publisher #47552575001 — **SUCCESS**. Release `v10.28-r7` має рівно **8 canonical assets**, `prerelease=true`, exact tag target `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`.

Stable/Latest лишається **v10.28-r3**. Issue #164 лишається OPEN; #556 і #290 не змішувались з r7.
