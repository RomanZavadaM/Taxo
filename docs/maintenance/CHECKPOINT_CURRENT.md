# CHECKPOINT_CURRENT — Taxo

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

**11.12.2026 — Stable/Latest 10.29-r8; Stable recovery #63 CLOSED / COMPLETE.**

## Release state
- Stable/Latest: `v10.29-r8`, exact source/tag target `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; exactly 8 clean Stable assets; prerelease=false; GitHub Latest.
- Previous Stable / rollback: `v10.29-r1`.
- Newer Current Test: none.
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r8`.

## Product proof
- Exact-source START #48562874685 — **2007/2007 PASS**.
- Windows #48562874825 / Windows 7 #48562874697 / macOS #48562874746 — SUCCESS.
- Windows/Win7 Defender + integrity — PASS.
- Stable PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`; publisher #48631111429 / run #159 SUCCESS.
- Stable description PR #939 merged as `89e371b89d972cbfe9a61d34da1669724d177bb6`; publisher #48637732330 / run #160 SUCCESS.
- No application rebuild/tag move. Owner-authorized 11.12 packaging maintenance PR #947/#948 repacked only the 4 Portable ZIP containers so their internal roots use clean Stable names; payload bytes preserved. Stable publisher #48755222568 / run #162 SUCCESS; Setup/START unchanged; Portable SHA-256 and checksum manifest changed only because ZIP container paths changed.

## Stable recovery #63 — CLOSED / COMPLETE
- Stable docs PR #938 merged as `a460214baf4b4ce16a3275f40f8a62fa09d2f5cb`; exactly 105 living Markdown files; validation #48633007773 SUCCESS.
- Drive checkpoint: `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` / `1n-bXQLsord8s4dSuKDmwb9HLCCdOaKWM`; exactly 10 standard documents; historical #62 unchanged.
- First and repeated full source-vs-Drive read-backs: **10/10 exact PASS**.
- Repeated counts: profile 615/615; HANDOFF 23/23; PROJECT_STATE 551/551; WORKLOG 2604/2604; CHECKPOINT 22/22; RELEASE_INDEX 127/127; PRODUCT_STATUS 326/326; START 89/89; README 288/288; storage/AI 274/274.
- Final live-document audit PR #942 merged as `33ada15db21cfeaa43a964f3e4bee4d42294d7b5`; 92 living README/docs/guides files aligned across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs-only validation #48643128137 SUCCESS.
- Follow-up PR #943 merged as `a8210ab2bdbb31c320f319d253a1c41fa168b669`; 64 guide files aligned on the r8 no-migration note; docs-only validation #48644148467 SUCCESS.
- PR #941 closed without merge; no new product revision entered `main`.
- Stable recovery remains CLOSED / COMPLETE. Existing Drive #63 receives one evidence-only refresh/read-back from the 11.12 packaging-maintenance final sources; this does not reopen recovery or create a new revision.
