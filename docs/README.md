# Документація Taxo

Головна мова документації — українська. Публічний короткий опис доступний ще шістьма мовами: [переклади](i18n/README.md).

**Stable / Latest:** [10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10) — 29.11.2026, 8 файлів, exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, prerelease=false, GitHub Latest; Інструктажі + окреме TCC-закріплення + атомарний XLSX/Дія apply.

**Current Test:** [10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1) — 29.11.2026, 8 файлів, exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`, prerelease=true; пряма дія «Працівники для ТЦК…» у контексті вибраного ТЗ, окремо від робочого водія.

**Попередня Stable / rollback:** [10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).

## Робота з програмою

- [Швидкий старт і оновлення](guides/QUICK_START.md).
- [Експлуатація, СТОІР, накази, Word/PDF/JPG](guides/OPERATIONS_STOIR_GUIDE.md).
- [Керівництво користувача](guides/USER_MANUAL.md).
- [Персонал і графіки](guides/PERSONNEL_GUIDE.md).
- [Тахограф](guides/TACHOGRAPH_GUIDE.md).
- [Звіти](guides/REPORTS_GUIDE.md).
- [Адміністрування й резервні копії](guides/ADMIN_GUIDE.md).
- [Типові проблеми](guides/TROUBLESHOOTING.md).

## Актуально для Stable 10.25-r10 / Test 10.26-r1

Taxo допомагає створювати, редагувати, переглядати й друкувати накази. Паперовий оригінал лишається первинним контролем; позначка паперового підпису не є КЕП і не блокує виправлення робочого запису Taxo.

Доступні DOCX, PDF, JPG та «Створити все». Ще у 10.23-r4 перегляд наказу адаптовано до малого вікна: довгі кнопки форматів і нижні дії не повинні зникати при 760×560. Робоча область бланків і дерево каталогу документів регулюються користувачем.

## Випуски та стан

- [Current Test 10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1) — 8 assets, exact source `38bee1cfe3ff18172a634bb972384cc89cc1c24e`; direct TCC employee assignment from selected vehicle; START 1776 PASS; Windows/Win7/macOS SUCCESS
- [Stable 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10) — 8 assets, exact source `020d507ba40f565eb2e225d8dcb538188a3909a0`, Інструктажі, окремий працівник ТЦК та атомарний XLSX/Дія apply
- [Previous Stable 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9) — Taxo-owned копії документів ТЗ, source path/size/SHA-256 і перевірений backup/restore
- [Previous Test 10.25-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r9) — explicit TCC employee↔vehicle assignment independent from operational driver
- [Previous Test 10.25-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r3) — program revisions + cumulative employee selection + exact prepared DOCX link/SHA-256
- [Previous Test 10.25-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r2) — «На цей квартал» + exact program revision
- [Previous Test 10.24-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r10) — synthetic Orders closeout
- [Test 10.24-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r7) — end-to-end live-control «Учасники / ТЗ»; Stable не змінює
- [Test 10.24-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r6) — full live-control correspondence actions; Stable не змінює
- [Попередній Test 10.24-r5](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r5) — logical cases/threads без копіювання листів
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
