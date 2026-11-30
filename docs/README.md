# Документація Taxo

Головна мова документації — українська. Публічний короткий опис доступний ще шістьма мовами: [переклади](i18n/README.md).

**Stable / Latest:** [10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2) — 29.11.2026, 8 файлів, exact product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test:** [10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4) — 8 файлів, exact product source `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=true.

**Попередня Stable / rollback:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

## Робота з програмою

- [Швидкий старт і оновлення](guides/QUICK_START.md).
- [Експлуатація, СТОІР, накази, Word/PDF/JPG](guides/OPERATIONS_STOIR_GUIDE.md).
- [Керівництво користувача](guides/USER_MANUAL.md).
- [Персонал і графіки](guides/PERSONNEL_GUIDE.md).
- [Тахограф](guides/TACHOGRAPH_GUIDE.md).
- [Звіти](guides/REPORTS_GUIDE.md).
- [Адміністрування й резервні копії](guides/ADMIN_GUIDE.md).
- [Типові проблеми](guides/TROUBLESHOOTING.md).

## Актуально для Stable 10.26-r2

Taxo допомагає створювати, редагувати, переглядати й друкувати накази. Паперовий оригінал лишається первинним контролем; позначка паперового підпису не є КЕП і не блокує виправлення робочого запису Taxo.

Доступні DOCX, PDF, JPG та «Створити все». Ще у 10.23-r4 перегляд наказу адаптовано до малого вікна: довгі кнопки форматів і нижні дії не повинні зникати при 760×560. Робоча область бланків і дерево каталогу документів регулюються користувачем.

## Випуски та стан

- [Stable 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2) — 8 assets, exact source `5bf46477780f86de5e5ad42276a29bfdee70ed10`; direct TCC employee↔vehicle control + in-place validity/note edit; prerelease=false, GitHub Latest
- [Current Test 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4) — гнучке ТЦК-закріплення: один працівник на кілька ТЗ; ТЗ може бути без працівника; blank worker export allowed; Issue #710 OPEN
- [Previous Stable 10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1) — direct TCC employee↔vehicle control from selected vehicle
- [Older rollback 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10) — Instructions line + explicit TCC worker↔vehicle assignment + atomic government XLSX/Diia apply
- [Previous Stable 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9) — Taxo-owned копії документів ТЗ, source path/size/SHA-256 і перевірений backup/restore
- [Previous Test 10.25-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r9) — explicit TCC employee↔vehicle assignment independent from operational driver
- [Previous Test 10.25-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r3) — program revisions + cumulative employee selection + exact prepared DOCX link/SHA-256
- [Previous Test 10.25-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r2) — «На цей квартал» + exact program revision
- [Previous Test 10.24-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r10) — synthetic Orders closeout
- [Test 10.24-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r7) — end-to-end live-control «Учасники / ТЗ»; Stable не змінює
- [Test 10.24-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r6) — full live-control correspondence actions; Stable не змінює
- [Попередній Test 10.24-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r5) — logical cases/threads без копіювання листів
- [Що нового у 10.26-r4](releases/RELEASE_NOTES_v10.26-r4.md)
- [Що нового у 10.26-r3](releases/RELEASE_NOTES_v10.26-r3.md)
- [Що нового у 10.26-r2](releases/RELEASE_NOTES_v10.26-r2.md)
- [Що нового у 10.26-r1](releases/RELEASE_NOTES_v10.26-r1.md)
- [Що нового у 10.25-r10](releases/RELEASE_NOTES_v10.25-r10.md)
- [Що нового у 10.25-r5](releases/RELEASE_NOTES_v10.25-r5.md)
- [Що нового у 10.25-r4](releases/RELEASE_NOTES_v10.25-r4.md)
- [Що нового у 10.25-r3](releases/RELEASE_NOTES_v10.25-r3.md)
- [Що нового у 10.25-r2](releases/RELEASE_NOTES_v10.25-r2.md)
- [Що нового у 10.25-r1](releases/RELEASE_NOTES_v10.25-r1.md)
- [Що нового у 10.24-r10](releases/RELEASE_NOTES_v10.24-r10.md)
- [Що нового у 10.24-r9](releases/RELEASE_NOTES_v10.24-r9.md)
- [Попередній Test 10.24-r8](releases/RELEASE_NOTES_v10.24-r8.md)
- [Що нового у 10.24-r7](releases/RELEASE_NOTES_v10.24-r7.md)
- [Що нового у 10.24-r6](releases/RELEASE_NOTES_v10.24-r6.md)
- [Що нового у 10.24-r5](releases/RELEASE_NOTES_v10.24-r5.md)
- [Попередній Test 10.24-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r4) — explicit sent/received, state history, due/overdue
- [Що нового у 10.24-r4](releases/RELEASE_NOTES_v10.24-r4.md)
- [Що нового у 10.24-r3](releases/RELEASE_NOTES_v10.24-r3.md)
- [Індекс випусків](releases/RELEASE_INDEX.md)
- [Стан продукту](PRODUCT_STATUS.md)
- [Модель даних і резервування](DATA_MODEL_AND_STORAGE.md)
- [Збереження, класифікація та AI-сортування документів](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Ліцензія](LEGAL_AND_COPYRIGHT.md)

## Для розробки та відновлення

- [START_HERE.md](../START_HERE.md) — перший файл будь-якого сеансу.
- [HANDOFF_CURRENT.md](../HANDOFF_CURRENT.md) — поточна контрольна точка.
- [PROJECT_RULES.md](../PROJECT_RULES.md), [PROJECT_STATE.md](../PROJECT_STATE.md), [WORKLOG.md](../WORKLOG.md).
- [Чекліст випуску](maintenance/RELEASE_CHECKLIST.md), [Політика main](maintenance/MAIN_BRANCH_POLICY.md).
- Issue #61 — live development ledger.

Робочі бази, скани й особисті документи не публікуються разом із програмою. Перед оновленням робіть резервну копію.
