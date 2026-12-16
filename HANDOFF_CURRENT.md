# HANDOFF_CURRENT — Taxo

## 16.12.2026 — опубліковано [10.29-r9 для тестування](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)

Stable/Latest — v10.29-r8. Попередня стабільна — v10.29-r1. Current Test — v10.29-r9 (prerelease, 8 файлів). Номер r9 видано, повторно не використовувати. Наступна можлива ревізія — 10.29-r10.

PR #953 об'єднав перевірений коміт `ba884eb92404ca0953cc8a2103af9314bc969e9d` із main (`d0f886e23b236edc451fd99bded072f0319faf31`). Дерева файлів ідентичні. Тег v10.29-r9 вказує на перевірений коміт. START #49772438867 — 2013/2013. Windows #49772438884, Win7 #49772438981, macOS Intel та ARM #49772438921, Defender, цілісність і публікація #49773638120 — успішно. Stable не змінено.

Очікується ручна перевірка довгого наказу, підсумків і повторного відкриття звіту авто, попереджень про незбережені зміни. [Опис і сценарії](https://github.com/RomanZavadaM/Taxo/blob/main/docs/releases/RELEASE_NOTES_v10.29-r9.md). Не переводити в Stable без рішення власника.

## Історія інтеграції до випуску r9

## 16.12.2026 — інтегровано виправлення інтерфейсу, PR #951

За командою власника «інтегруй» зміни увійшли в `main` як `ddb603b131fabe597a7f04fbb53344370cde6c47`. Вміст збігається з перевіреним комітом `754cf0048c925b853296eebb03f1ef347c689e04`. Це підготовка до 10.29-r9. Маркери версії залишилися 10.29-r8. Stable/Latest v10.29-r8 і резервна v10.29-r1 незмінні. Нової тестової збірки для користувачів ще немає. Для відтворення Stable використовувати тег, а не поточний main.

- У звіті документів авто можна відкрити останній збережений файл за час роботи вікна. Підсумок переноситься за шириною. Після помилки автоматичного відкриття видно, що файл створено.
- У перегляді наказу кнопки залишаються доступними на малих екранах. Десять форм маршрутів, ТО, ремонту й тахографа запитують про відкидання змін при скасуванні та закритті.
- GitHub Actions на перевіреному коміті пройшли успішно. START 2013/2013 (#49760962263), Windows #49760962224, Win7 #49760962316, macOS Intel та ARM #49760962221. Перевірки Defender і цілісності пройдено.
- #164 і #556 залишаються відкритими. Перевірки на фізичних дисплеях за різного масштабування ще потрібні. #290 залишається на паузі.

## Попередній стан опублікованої версії

**11.12.2026 — Stable/Latest = v10.29-r8. Previous Stable / rollback = v10.29-r1. Новішого Current Test немає. Stable promotion, повний багатомовний documentation audit і recovery #63 — CLOSED / COMPLETE.**

## Що фактично є
- Stable/Latest: `v10.29-r8`, exact immutable product source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, exactly 8 clean Stable assets, prerelease=false, GitHub Latest.
- Previous Stable / rollback: `v10.29-r1`.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r8`.
- Current Test: новішої за Stable r8 тестової ревізії немає.
- Stable promotion PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`; publisher #48631111429 / run #159 SUCCESS.
- Tag/source не пересувались; продукт не перебудовувався. 11.12.2026 owner-authorized packaging maintenance перепакував лише 4 Portable ZIP: внутрішні кореневі папки тепер мають clean Stable names, payload bytes перевірені як незмінні; Setup/START не змінені; checksum manifest оновлений.
- Exact-source product proof: START 2007/2007 PASS; Windows/Win7/macOS Intel+ARM SUCCESS; Defender/integrity PASS.
- Issues #164, #290 and #556 remain OPEN and separate. #290 від 11.12.2026 переведений у maintenance/policy: не дробити `main.py` механічно, не плодити дрібні модулі й не починати нову ревізію лише заради extraction.

## Architecture decision #290 — 11.12.2026
- Fresh audit: `main.py` = 14 957 рядків / ~748 KiB; `src/taxo` = 213 Python-модулів; 113 < 10 KiB, 62 < 5 KiB; 53 version-specific/historical modules.
- Початкова мета #290 значною мірою виконана: нові домени вже винесені, але подальше механічне дроблення створює ризик надмірної фрагментації.
- Нова ціль: тримати доменні межі без нових монолітів **і** без сотень дрібних файлів. Виносити лише цілі блоки за практичної потреби; version-specific residue поступово консолідувати, коли це безпечно.
- #290 = PAUSED / maintenance guard; автоматично починати r9/r10 з нього не можна.

## Stable packaging maintenance — 11.12.2026
- PR #947 додав безпечне перепакування Portable ZIP і regression guard; повний gate: START 2010/2010 PASS, Windows/Win7/macOS SUCCESS.
- Publisher run #161 зупинився до заміни assets через надто сувору перевірку нульового ZIP external_attr; продукт не пошкоджено.
- PR #948 виправив лише цю перевірку; START 2011/2011 PASS, Windows/Win7/macOS SUCCESS.
- PR #948 merged as `c65a596e1385265fa339c2d917e2b915534096fc`; Stable publisher #48755222568 / run #162 SUCCESS.
- Усі 4 Portable ZIP мають однакову Stable-назву зовні й у кореневій папці всередині; publisher підтвердив для кожного `payload bytes preserved`.
- Exact tag/source лишився `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; версія лишилась **10.29-r8**; нової ревізії не створено.

## 10.29-r8 — що входить у Stable
- `schedule_audit_day_status_text` винесено з `main.py` до `src/taxo/schedule_audit_values.py`; історичний доступ збережено.
- `main.py` 14 968 → **14 957** рядків.
- UI, DB/schema, plan/fact, часові розрахунки/звіти, storage/backup, офіційні форми та дані користувача не змінені.
- Test recovery #62 — CLOSED / COMPLETE; Drive #62 final 10/10 exact PASS.

## Stable recovery #63 — CLOSED / COMPLETE
- Public Stable docs PR #938 merged as `a460214baf4b4ce16a3275f40f8a62fa09d2f5cb`; exactly 105 living Markdown files synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs validation #48633007773 SUCCESS.
- Stable description PR #939 merged as `89e371b89d972cbfe9a61d34da1669724d177bb6`; publisher #48637732330 / run #160 SUCCESS.
- Drive checkpoint #63: `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` / `1n-bXQLsord8s4dSuKDmwb9HLCCdOaKWM`; historical #62 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First and repeated source-vs-Drive read-backs passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 615/615, HANDOFF 23/23, PROJECT_STATE 551/551, WORKLOG 2604/2604, CHECKPOINT 22/22, RELEASE_INDEX 127/127, PRODUCT_STATUS 326/326, START_HERE 89/89, README 288/288, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Final documentation audit: PR #942 merged as `33ada15db21cfeaa43a964f3e4bee4d42294d7b5`; 92 living README/docs/guides files aligned to Stable r8 across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs-only validation #48643128137 SUCCESS.
- Final consistency follow-up: PR #943 merged as `a8210ab2bdbb31c320f319d253a1c41fa168b669`; 64 guide files aligned on the r8 no-migration note; docs-only validation #48644148467 SUCCESS.
- Premature product PR #941 was CLOSED WITHOUT MERGE; `main`, version markers and Stable product source were never changed by it.
- Final same-folder Drive #63 mirror is evidence-only and does not reopen recovery or create a new revision.
- Stable/Latest remains v10.29-r8; Previous Stable / rollback remains v10.29-r1; there is no newer Current Test.
