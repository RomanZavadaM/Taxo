# PROJECT_STATE — Taxo

## 16.12.2026 — Stable/Latest v10.29-r9

**16.12.2026 · [Стабільна 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9) · [Попередня 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)**

- У звіті документів авто виберіть PDF або Excel і натисніть «Зберегти…». «Відкрити останній» відкриває останній успішно записаний файл у цьому вікні. Зміна формату або скасування запису не замінює його.
- У перегляді наказу прокручуйте текст. Кнопки створення документів, друку й закриття залишаються доступними. Редагувати можна лише накази, для яких дозволено зміни.
- У формах маршрутів, ТО, ремонту та інтервалів тахографа хрестик і «Скасувати» запитують підтвердження, якщо дані змінено. Виберіть «Ні», щоб продовжити редагування, або «Так», щоб відкинути зміни.

Код випуску `ba884eb92404ca0953cc8a2103af9314bc969e9d`. Вісім файлів. Перевірено 2013 тестів, збірки Windows, Windows 7, macOS Intel та Apple Silicon, Microsoft Defender і цілісність пакетів. Схему бази не змінено. Новішої тестової версії немає.

Власник прийняв 10.29-r9 і доручив перевести її в стабільну. PR #951 — інтерфейс, #953 — тестова збірка, #955 — стабільний випуск (a8a4b78fe58c418ecd75c88bc933ffd59b72d51f). GitHub Actions #49793695161 опублікував наявний випуск без переміщення тегу. Вміст програм збережено, назви пакетів і кореневих папок Portable приведено до стабільного формату.

Перевірки коду випуску — START #49772438867, Windows #49772438884, Windows 7 #49772438981, macOS #49772438921. Повторна перевірка під час переведення — #49792551242, #49792550896, #49792550859, #49792551030.

Версія 10.29-r9 видана. Наступна можлива ревізія 10.29-r10. Перед новою роботою звірити main, PR, Actions і Releases. #164 і #556 залишаються відкритими для подальшої перевірки зручності, клавіатури й масштабу фізичних дисплеїв. #290 на паузі. Не починати механічне дроблення коду.

## Попередні контрольні точки у хронології проєкту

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

**Підтверджено 11.12.2026: Stable/Latest = v10.29-r8; Previous Stable / rollback = v10.29-r1; новішого Current Test немає. Stable promotion, documentation and recovery #63 are CLOSED / COMPLETE.**

## Stable / Latest 10.29-r8
- exact immutable product source/tag target: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`;
- exactly 8 clean Stable assets; prerelease=false; draft=false; GitHub Latest;
- exact-source START #48562874685 — **2007/2007 PASS**;
- exact-source Windows #48562874825 / Win7 #48562874697 / macOS #48562874746 — SUCCESS;
- Windows/Win7 Microsoft Defender + post-scan integrity — PASS;
- Current Test publisher #48566023401 / run #158 — SUCCESS;
- Stable promotion PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`; publisher #48631111429 / run #159 — SUCCESS;
- `.release/full-current = 10.29-r8`; `.release/stable-current = 10.29-r8`;
- Previous Stable / rollback = `v10.29-r1`; no newer Current Test.
- Scope: Issue #290 behavior-preserving extraction of `schedule_audit_day_status_text` to `src/taxo/schedule_audit_values.py`; `main.py` 14 968 → 14 957 lines; historical access preserved.
- No UI/business behavior, DB/schema, plan/fact, time calculations/report behavior, storage/backup, official-form or user-data change.

## Architecture policy #290 — 11.12.2026 — RE-SCOPED
- Owner approved changing #290 from a sequential `main.py` extraction line into a long-lived architecture/maintenance policy.
- Fresh inventory on current `main`: `main.py` **14 957 lines / ~748 KiB**; `src/taxo` **213 Python modules**; **113 < 10 KiB**, **62 < 5 KiB**; **53** version-specific/historical modules.
- Decision: do not consume product revisions for mechanical 2–5 helper extractions; do not target an arbitrary `main.py` line count; do not create one-file-per-helper fragmentation.
- New work goes to an existing coherent domain module where natural. Legacy code is extracted only as a whole meaningful block when that area is being changed or the monolith blocks safe work/testing.
- When touching old `v10..._features.py` areas, prefer safe consolidation into normal domain ownership instead of creating another version-specific layer.
- #290 remains OPEN as **PAUSED / maintenance guard**, not as the automatic next product slice. No version/release/product behavior changed by this decision.

## Stable packaging maintenance — 11.12.2026 — COMPLETE
- Owner explicitly authorized fixing the existing Stable **10.29-r8** packaging without a revision bump; application code/version/DB/user data were not changed.
- PR #947 added a guarded Portable ZIP root normalizer. PR gate: START **2010/2010 PASS**; Windows / Win7 / macOS Intel+ARM SUCCESS.
- First Stable maintenance publisher run #161 failed closed before replacing assets because a zero Windows ZIP `external_attr` is normalized by Python `zipfile`; no product/tag damage occurred.
- PR #948 narrowed that metadata check while retaining payload-byte and meaningful ZIP metadata validation. PR gate: START **2011/2011 PASS**; Windows / Win7 / macOS Intel+ARM SUCCESS.
- PR #948 merged as `c65a596e1385265fa339c2d917e2b915534096fc`; Stable publisher **#48755222568 / run #162 SUCCESS**.
- Four Portable ZIP containers were repacked only to rename the internal root from `Taxo_v10_29_candidate_r8_...` to `Taxo_v10_29_r8_...`; publisher verified **payload bytes preserved** for all four.
- New Portable SHA-256: Windows x64 `88f973074677c7013811763f1b7ac514206fdca54d81331f301c53ffbdf8ba66`; Win7 x64 `c078b2bc8f8299c5b41b539e4f582a64b6ce305986efb559cd720fd6c71bfba7`; macOS arm64 `7ae24dc8abac97dab3142e8627538410d4c051960e7bb320dee36537c0a445df`; macOS x86_64 `edb67e42d65527b90ad325d148f8036b0ab5d2aadcf30d0b53f6f3ad170f4869`.
- Setup Windows / Setup Win7 / START asset IDs and SHA-256 stayed unchanged; checksum manifest was regenerated to `7d3258610ffd1091111abc50a8f447b49dd96c1f26056e25287f28d859e924ae`.
- Exact Stable tag/source remains `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`; exactly 8 assets; prerelease=false; no newer Current Test; no r9 created.

## Recovery 10.29-r8 TEST — CLOSED / COMPLETE
- Public multilingual docs PR #935 merged as `b5e9d36815ce3448a0d2ef194c9b6a8e5e6a2701`; exactly 105 living Markdown files synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; documentation validation #48601145252 SUCCESS.
- New separate Drive checkpoint #62: `62_CURRENT_DOCS_2026-12-10_10.29-r8_TEST` / `1fgwniOwr8AgFfc9FZ8SSwR32clGWN95g`; historical #61 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence and refreshed in #62.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 573/573, HANDOFF 23/23, PROJECT_STATE 541/541, WORKLOG 2587/2587, CHECKPOINT 18/18, RELEASE_INDEX 127/127, PRODUCT_STATUS 326/326, START_HERE 89/89, README 296/296, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #62 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r8; no Stable promotion is authorized.

## Stable recovery 10.29-r8 — CLOSED / COMPLETE
- Stable promotion reused the immutable r8 tag/source/assets; no rebuild/tag move.
- Public Stable docs PR #938 merged as `a460214baf4b4ce16a3275f40f8a62fa09d2f5cb`; exactly 105 living Markdown files synchronized; validation #48633007773 SUCCESS.
- Stable description PR #939 merged as `89e371b89d972cbfe9a61d34da1669724d177bb6`; publisher #48637732330 / run #160 SUCCESS.
- Separate Drive checkpoint #63: `63_CURRENT_DOCS_2026-12-10_10.29-r8_STABLE` / `1n-bXQLsord8s4dSuKDmwb9HLCCdOaKWM`; historical #62 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was refreshed in #63.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 615/615, HANDOFF 23/23, PROJECT_STATE 551/551, WORKLOG 2604/2604, CHECKPOINT 22/22, RELEASE_INDEX 127/127, PRODUCT_STATUS 326/326, START_HERE 89/89, README 288/288, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes Stable recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #63 and run one final 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r8; Previous Stable / rollback remains v10.29-r1; no newer Current Test exists.
- Final live-document audit after Stable promotion: PR #942 (`33ada15db21cfeaa43a964f3e4bee4d42294d7b5`) aligned 92 living README/docs/guides files across UA/EN/DE/ES/FR/KO/JA/zh-CN; docs-only validation #48643128137 SUCCESS.
- Follow-up PR #943 (`a8210ab2bdbb31c320f319d253a1c41fa168b669`) aligned the final r8 no-migration note in 64 guide files; docs-only validation #48644148467 SUCCESS.
- PR #941 was closed without merge after reconciliation; no r9 product code reached `main`.
- Final Drive #63 same-folder mirror/read-back is evidence-only; no release/tag/product change.

## Historical Current Test 10.29-r7
- exact immutable product source/tag target: `37746c603665ba10be3bd238f595f7d832c35753`;
- exactly 8 assets; prerelease=true; draft=false;
- exact-source START #48406398384 — **1999/1999 PASS**;
- exact-source Windows #48406398378 / Win7 #48406398437 / macOS #48406400464 — SUCCESS;
- Windows/Win7 Microsoft Defender + post-scan integrity — PASS;
- publisher #48409222176 / run #157 — SUCCESS;
- `.release/full-current = 10.29-r7`; `.release/stable-current = 10.29-r1`;
- Stable/Latest remains `v10.29-r1`; no Stable promotion.
- Scope: Issue #290 behavior-preserving extraction of `_extract_date_from_ui`, `_apply_date_to_ui`, `ctrl_shortcut_action` to `src/taxo/ui_input_values.py`; `main.py` 15 004 → 14 968 lines; historical access preserved.
- No UI/business behavior, DB/schema, plan/fact, calculations/report behavior, storage/backup, official-form or user-data change.

## Recovery 10.29-r7 TEST — CLOSED / COMPLETE
- Public multilingual docs PR #929 merged as `ca1e3f4dcdebb703f656fbddd2a39c29d180a3bf`; 105 living documents synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; documentation validation #48411311640 SUCCESS.
- New separate Drive checkpoint #61: `61_CURRENT_DOCS_2026-12-09_10.29-r7_TEST` / `10vfWp9ftvuuT4L8_PJIF9mqFbuWHLbsg`; historical #60 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence and refreshed in #61.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 532/532, HANDOFF 30/30, PROJECT_STATE 519/519, WORKLOG 2567/2567, CHECKPOINT 19/19, RELEASE_INDEX 126/126, PRODUCT_STATUS 318/318, START_HERE 89/89, README 288/288, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #61 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r7; no Stable promotion is authorized.

## Historical Current Test 10.29-r6
- exact immutable product source/tag target: `637356e7c5df694d68f4119e2231e696a8887308`;
- exactly 8 assets; prerelease=true; draft=false;
- exact-source START #48273921458 — **1990/1990 PASS**;
- exact-source Windows #48273921729 / Win7 #48273921443 / macOS #48273921463 — SUCCESS;
- Windows/Win7 Microsoft Defender + post-scan integrity — PASS;
- publisher #48389929945 / run #156 — SUCCESS;
- `.release/full-current = 10.29-r6`; `.release/stable-current = 10.29-r1`;
- Stable/Latest remains `v10.29-r1`; no Stable promotion.
- Scope: Issue #290 behavior-preserving extraction of `format_hours`, `_month_export_items`, `_default_export_day_type` to `src/taxo/report_export_values.py`; `main.py` 15 018 → 15 004 lines; historical access preserved.
- No UI/business behavior, DB/schema, plan/fact, report calculations/content, storage/backup, official-form or user-data change.

## Recovery 10.29-r6 TEST — CLOSED / COMPLETE
- Public multilingual docs source: `247b242d1a327e3f971e73c1f327bde73ebbe6ee`; 105 living documents synchronized across UA/EN/DE/ES/FR/KO/JA/zh-CN; documentation validation passed.
- New separate Drive checkpoint #60: `60_CURRENT_DOCS_2026-12-09_10.29-r6_TEST` / `1L1IFFVWZo3KeyygkoJ1yc6DNWAJ6AxOg`.
- Historical #59 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence, refreshed in #60 and matched exact **491/491**.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 491/491, HANDOFF 30/30, PROJECT_STATE 496/496, WORKLOG 2548/2548, CHECKPOINT 20/20, RELEASE_INDEX 125/125, PRODUCT_STATUS 310/310, START_HERE 89/89, README 281/281, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #60 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r6; no Stable promotion is authorized.


## Historical Current Test 10.29-r5
- exact immutable product source/tag target: `f56c4dce5976874676e739f78ab06ea792509819`;
- exactly 8 assets; prerelease=true; draft=false;
- exact-source START #48148907593 — **1983/1983 PASS**;
- exact-source Windows #48148907747 / Win7 #48148907497 / macOS #48148907534 — SUCCESS;
- Windows/Win7 Defender + post-scan integrity — PASS;
- publisher #48155254833 / run #155 — SUCCESS;
- `.release/full-current = 10.29-r5`; `.release/stable-current = 10.29-r1`;
- Stable/Latest remains `v10.29-r1`.
- Scope: Issue #290 behavior-preserving extraction of clock-duration helpers to `src/taxo/clock_durations.py`; `main.py` 15 041 → 15 018; compatibility preserved by import/re-export.
- No UI/business behavior, DB/schema, plan/fact, report calculations/content, storage/backup, user-data or official-form change.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## Recovery 10.29-r5 TEST — CLOSED / COMPLETE
- Public multilingual docs source: `6c3fe706354504a94447673708c3c00aa982feef`; docs validation #48157964342 SUCCESS.
- New separate Drive checkpoint #59: `59_CURRENT_DOCS_2026-12-08_10.29-r5_TEST` / `1SKM3J1YHE8CVxBc2_xfJR3tPXjW0uHLP`.
- Historical #58 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence, refreshed in #59 and matched exact **440/440**.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 440/440, HANDOFF 34/34, PROJECT_STATE 474/474, WORKLOG 2523/2523, CHECKPOINT 32/32, RELEASE_INDEX 124/124, PRODUCT_STATUS 302/302, START_HERE 89/89, README 276/276, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #59 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r5; no Stable promotion is authorized.

## Historical Current Test 10.29-r4
- exact immutable product source/tag target: `20e88a8eef125fbe0e837e9b6471a54ff0eceda2`;
- exactly 8 assets; prerelease=true; draft=false;
- exact-source START #48099377307 — **1975/1975 PASS**;
- exact-source Windows #48099377321 / Win7 #48099377308 / macOS #48099377400 — SUCCESS;
- Windows/Win7 Defender + post-scan integrity — PASS;
- publisher #48102386525 / run #154 — SUCCESS;
- `.release/full-current = 10.29-r4`; `.release/stable-current = 10.29-r1`;
- Stable/Latest remains `v10.29-r1`.
- Scope: Issue #290 behavior-preserving extraction of personnel helpers to `src/taxo/personnel_values.py`; `main.py` 15 057 → 15 041; compatibility preserved by import/re-export.
- No UI/business behavior, DB/schema, plan/fact, historical-timesheet rules, report calculations/content, storage/backup, user-data or official-form change.
- Defender signature update now retries only known transient network/installer failures; malware scan and post-scan integrity remain mandatory.
- #290 remains OPEN; #164/#556 remain separate and OPEN.

## Recovery 10.29-r4 TEST — CLOSED / COMPLETE
- Public multilingual docs source: `73f14519f912c703a6278e063d03a44987e6ffdb`; docs validation #48106039376 SUCCESS.
- New separate Drive checkpoint #58: `58_CURRENT_DOCS_2026-12-08_10.29-r4_TEST` / `1oxLeVKzfDXWWKXRJZv2gEaIUFCBulTio`.
- Historical #57 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence, refreshed in #58 and matched exact **399/399**.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 399/399, HANDOFF 38/38, PROJECT_STATE 446/446, WORKLOG 2503/2503, CHECKPOINT 32/32, RELEASE_INDEX 123/123, PRODUCT_STATUS 294/294, START_HERE 89/89, README 269/269, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #58 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r4; no Stable promotion is authorized.

## Historical Current Test 10.29-r3
- exact source `8aaf225787548759f9e2c31416a16d9e1c809159`; 8 assets; publisher #48076529394 SUCCESS.
- monthly-shift helpers extracted to `src/taxo/monthly_shift_values.py`; `main.py` 15 120 → 15 057.
- recovery #57 is CLOSED / COMPLETE.

## Recovery 10.29-r3 TEST — CLOSED / COMPLETE
- Public multilingual docs source: `4cbd8416576eab93d75baeed3bec5e86142cb2f2`; exactly 105 living docs/state files synchronized and validated.
- New separate Drive checkpoint #57: `57_CURRENT_DOCS_2026-12-08_10.29-r3_TEST` / `1XsfA7arlkST_ZWkE_faiVdt0KZ6dKRKl`.
- Historical #56 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back passed **10/10 exact**.
- Private TAXO_PROFILE was updated with first-pass evidence, refreshed in #57, and exact read-back passed **353/353**.
- Repeated full source-vs-Drive read-back passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 353/353, HANDOFF 31/31, PROJECT_STATE 430/430, WORKLOG 2486/2486, CHECKPOINT 31/31, RELEASE_INDEX 122/122, PRODUCT_STATUS 284/284, START_HERE 89/89, README 260/260, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- This public marker closes recovery. After merge, refresh HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT plus TAXO_PROFILE in the same #57 and run one final full 10/10 read-back as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r3; no Stable promotion is authorized.

## Historical Current Test 10.29-r2
- exact source `a91e96f5ebac7c792f7358156914079babd7a669`; 8 assets; publisher #48036247867 SUCCESS.
- calendar/date helpers extracted to `src/taxo/calendar_values.py`; `main.py` 15 141 → 15 120.
- recovery #56 is CLOSED / COMPLETE.

## Recovery 10.29-r2 TEST — CLOSED / COMPLETE
- Public docs foundation: PR #897 → `b8352c03d9652d27a15c93bd4608d0ae00909857`; exactly 105 docs/state files; docs-only multilingual validation #48037827563 SUCCESS.
- New separate Drive checkpoint #56: `56_CURRENT_DOCS_2026-12-08_10.29-r2_TEST` / `18zQnjudNjxAaojNxXigjoadF9Dm5p_hh`.
- Historical #55 remains unchanged.
- Folder contains exactly **10** standard recovery documents.
- First full source-vs-Drive read-back: **10/10 exact PASS**.
- Private TAXO_PROFILE was refreshed with the first-pass record; repeated full read-back again passed **10/10 exact**.
- Repeated counts: TAXO_PROFILE 306/306, HANDOFF 38/38, PROJECT_STATE 416/416, WORKLOG 2466/2466, CHECKPOINT 32/32, RELEASE_INDEX 121/121, PRODUCT_STATUS 275/275, START_HERE 89/89, README 252/252, DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- Public recovery close marker is this four-document update. After merge, same-folder refresh of HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT + TAXO_PROFILE and final full 10/10 verification is required as evidence only.
- Stable/Latest remains v10.29-r1; Current Test remains v10.29-r2; product source/tag/assets are unchanged.
- No Stable promotion is authorized by this recovery close.

## Stable/Latest 10.29-r1
- exact immutable product source: `f91b204013de3eed8ce475dd88cfb422e39dffdf`;
- 8 canonical assets with clean Stable filenames (`Taxo_v10_29_r1_...`); prerelease=false; draft=false; GitHub Latest;
- START #47821912050 — **1949/1949 PASS**;
- Windows #47821911996 / Win7 #47821912169 / macOS #47821911955 — SUCCESS;
- Windows/Win7 Defender + post-scan integrity — PASS;
- publisher #47823128673 — SUCCESS;
- product PR #883 repaired the r6/r7 navigation regression; candidate PR #884 finalized 10.29-r1;
- direct primary routes **Табель обліку / Графіки / Звіти** restored; Personnel internal routes preserved;
- critical main-menu set equals Stable r3: no primary section lost;
- `.release/full-current = 10.29-r4`; `.release/stable-current = 10.29-r1`;
- Issues #164/#556 remain OPEN for wider/manual acceptance.
- Stable PR #887 → `d2d605f9af3af9a4ad857c141b21e8df6d9069a9`; promotion publisher #47826029577 SUCCESS; existing tag/source/8 assets reused without rebuild or tag move.

### Stable asset naming maintenance — 07.12.2026
- Owner-approved one-time maintenance exception: product version remains **10.29-r1**; no r2 is issued for this filename-only correction.
- PR #890 → `c8c7edf98ad1a31be53503aed301a303afd6e2ba`; START **1953/1953 PASS** + Windows/Win7/macOS protected gate SUCCESS.
- Maintenance publisher #47853783486 SUCCESS.
- 7 ZIP/EXE/START assets renamed in place from `Taxo_v10_29_candidate_r1_...` to `Taxo_v10_29_r1_...`; same asset IDs and SHA-256, no rebuild.
- `SHA256SUMS_v10_29_r1.txt` regenerated for the new filenames only: asset id `846147814`, SHA-256 `4e50647b380cc222ebaff855b40936d94d5d8695faa18807be2a9664f03da31a`.
- Tag target/source remains `f91b204013de3eed8ce475dd88cfb422e39dffdf`; markers remain stable/full = 10.29-r1.
- New post-maintenance recovery checkpoint must be #55; historical #54 remains unchanged.

### r1 boundary
No DB/schema, plan/fact, timesheet calculations, schedule data, storage/backup or official-form change.


## Recovery 10.29-r1 Stable — CLOSED / COMPLETE
- Final post-promotion docs foundation: PR #888 → `88b5a0233ba9c4c9a552cccd7a207775a4a75b46`.
- Drive checkpoint #54: `54_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE` / `1EjA5qnl9gogYVl1HAyDHQreelR-9OI0S`.
- Historical #53 remains unchanged.
- Folder count: exactly **10** standard recovery documents.
- First complete source-vs-Drive read-back: **10/10 PASS**.
- Counts: TAXO_PROFILE 199/199 before checkpoint record; HANDOFF 25/25; PROJECT_STATE 376/376; WORKLOG 2421/2421; CHECKPOINT 24/24; RELEASE_INDEX 120/120; PRODUCT_STATUS 263/263; START_HERE 89/89; README 232/232; DOCUMENT_STORAGE_AND_AI_CLASSIFICATION 274/274.
- After private checkpoint record, TAXO_PROFILE same-folder refresh exposed one trailing "." Google Docs artifact; it was explicitly removed and exact re-read passed **227/227**.
- Required post-marker same-folder refresh of HANDOFF / PROJECT_STATE / WORKLOG / CHECKPOINT + TAXO_PROFILE and final full 10/10 verification follows as close evidence; it does not reopen recovery.
- No 10.29-r2 product work starts before fresh live reconciliation.

## Historical Current Test 10.28-r10

- exact immutable product source: `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`;
- 8 canonical assets; prerelease=true;
- START #47786821260 — **1944/1944 PASS**;
- Windows #47786821269 / Win7 #47786821231 / macOS #47786821243 — SUCCESS;
- Windows/Win7 Defender + post-scan integrity — PASS;
- publisher #47789161383 — SUCCESS;
- publisher-trigger PR #880 merge: `c5eb89346d1ed2582843419f802968817156adef`;
- `.release/full-current = 10.29-r1`;
- `.release/stable-current = 10.28-r3`.

### r10 scope — Issue #290
- `_merge_dt_intervals` and `_subtract_dt_intervals` extracted to `src/taxo/datetime_intervals.py`;
- `main.py` 15 172 → **15 141** lines;
- compatibility preserved by import/re-export;
- new module has no Tk/SQL/workspace-path/main dependency or mutable application state;
- no UI/business behavior, DB/schema, plan/fact, attestation-rule, storage/backup or official-form change;
- #290 remains OPEN; #164/#556 remain separate.

## Recovery 10.28-r10 TEST — CLOSED / COMPLETE
- Public multilingual docs foundation: PR #881 → `0881897a2eb32591b11c2a7bc641b57c62318c94`.
- Private readiness source used for repeated Drive verification: `f826eecd992bccd73cd479d6aa92ac1d60ed22b4`.
- Separate Drive checkpoint #53: `53_CURRENT_DOCS_2026-12-07_10.28-r10_TEST` / `1IGk0BlCvTibU6vFCu7pmCQ16AMCvuWRh`; exactly 10 standard documents.
- First and repeated full source-vs-Drive read-backs: **10/10 PASS**.
- Repeated TAXO_PROFILE exact refresh: **151/151** non-empty paragraphs; WORKLOG **2388/2388**.
- Product source/tag/8 assets unchanged; Stable remains r3 and Current Test remains r10.
- Recovery is **CLOSED / COMPLETE**.
- Required post-marker same-folder mirror refresh/final 10/10 is verification only; it does not reopen recovery.
- No 10.29-r1 product work is started by this marker.

## Previous recovery 10.28-r9 TEST — CLOSED / COMPLETE
- Public #874/#875; Drive checkpoint #52; final full source-vs-Drive read-back **10/10 PASS**.
- Exact r9 product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`; 8 assets; publisher #47690626094 SUCCESS.

## Previous Stable / rollback
- `v10.28-r3`
- exact immutable product source: `18a3109524e5ca935d05e89f65baf6f9171d1747`
- 8 canonical assets; IDs/SHA-256 reused from verified Test
- START **1912/1912 PASS**
- Windows / Windows 7 / macOS Intel+ARM — SUCCESS
- Defender/integrity PASS
- promotion PR #829 → `628720b4567133e53ea97a3f184a0cf1fbc8c617`; publisher #47406626938 SUCCESS
- previous Stable / rollback: `v10.27-r4`
- `.release/stable-current = 10.28-r3`
- `.release/full-current = 10.28-r10`

## Stable 10.28-r3 scope
- r1: prepared DOCX suggested filename no longer exposes internal snapshot ID.
- r2: prepared PDF suggested filename no longer exposes internal document ID.
- r3: behavior-preserving Issue #290 extraction of shared route schedule/time helpers to `src/taxo/route_schedule.py`; `main.py` 15 580 → 15 473.
- No r3 UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.

## Unified document catalog — current source families
- `paper`
- `vault`
- `order`
- `correspondence`
- `employee_document`
- `vehicle_document`
- `tachograph_scan`
- `stoir_document`
- `stoir_request_document`

r6 exact navigation remains for correspondence/employee/vehicle documents. r7 tachograph scans remain exact by `discs.id`. r8 completed STOIR event files and r9 exact repair-request documents remain unchanged. Fresh post-r9 inventory found no additional honest file-bearing source; #289 is completed.

## Architecture / modularity — Issue #290
- Issue #290 is the active architecture line.
- 10.26-r10: `main.py` 15 738 → 15 617; owner `src/taxo/waybill_odometer.py`.
- 10.27-r1: date/time labels → `src/taxo/waybill_datetime.py`; `main.py` 15 617 → 15 597.
- 10.27-r2: attestation-period helpers → `src/taxo/attestation_period.py`; `main.py` 15 597 → 15 579.
- 10.28-r3: shared route schedule/time block → `src/taxo/route_schedule.py`: `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text`, `route_schedule_to_text`.
- r3 moved the shared `time_to_minutes` together with the parser, so no duplicate helper was introduced.
- Historical `main.<name>` access remains available by import/re-export.
- New r3 module has no Tk dependency and no import of `main`.
- r3 `main.py`: 15 580 → **15 473** lines; regression tightens no-growth budget to 15 473.
- No UI/business behavior, DB/schema, plan/fact, storage/backup, user-data or official-output change.
- 10.28-r4: duration-value helpers → `src/taxo/duration_values.py`; `main.py` 15 473 → 15 414.
- 10.28-r9: 12 worklog-segment helpers → `src/taxo/worklog_segments.py`; `main.py` 15 414 → 15 172.
- 10.28-r10: `_merge_dt_intervals` + `_subtract_dt_intervals` → `src/taxo/datetime_intervals.py`; `main.py` 15 172 → 15 141.
- Issue #290 remains OPEN for later bounded extractions.

## Inventory boundaries
- generated `Output` is not a catalog source by itself;
- OTK belongs to vehicle documents;
- returned/signed paper scans belong to DocumentVault;
- no filename/date guessing is used to manufacture ownership;
- no second document database.

## Backup / restore
- existing main + tacho DB mechanisms remain;
- STOIR event/request docs and other managed workspace files retain normal backup/restore behavior;
- TachographScans remain under their existing explicit large-tree option;
- r1 changes no storage contract.

## AI / OCR boundary
- ANALYZE/INVENTORY read-only;
- PROPOSE remains a proposal;
- REVIEW mandatory;
- APPLY only after explicit confirmation;
- no automatic APPLY, duplicate merge or physical source-file resort.

## Recovery 10.28-r4 TEST — CLOSED / COMPLETE
- Public multilingual docs sync: PR #838 → `41e5d5d98727c5464a9c1f89053e8b6f4a1aa7ca`.
- Private recovery readiness anchor: `038b6dabd1cbd41d8bc9ad831c9b3f399555fd3a`.
- Drive checkpoint: `47_CURRENT_DOCS_2026-12-04_10.28-r4_TEST` / `1GKJgN-_8jv5dGNjX83tU9Sz6O2rfuRpn`.
- Exactly 10 standard recovery documents; first full read-back **10/10 PASS**.
- Stable/Latest remains v10.28-r3; Current Test remains v10.28-r4.
- No product source/tag/asset movement during recovery.
- No 10.28-r5 code was started before closure.

## Fresh UX/UI audit #164 / #556 — 05.12.2026

Audit only; no product/release/version change.

- #164 remains OPEN. Current filename helpers are largely normalized and fresh scan found no new confirmed filename collision/internal-ID leak in the audited save-dialogs.
- Confirmed remaining #164 gaps: duplicate Personnel/Timesheet/Schedules/Reports entry paths; P-5 and vehicle-document reports still use parallel PDF/Excel actions instead of one format selector + one Save flow; simple/advanced split is partial.
- #556 remains OPEN, but the original eight concrete defects are historical baseline and are already addressed by existing code/regressions, including Document Catalog 760×470, Order Preview 760×560 and Order Entities 760×520 / 520×240 coverage.
- Remaining #556 boundary: physical/manual DPI 100/125/150 %, 1024×768 / 1366×768, Win/Win7/macOS, complete open/change/cancel/save/reopen matrix, keyboard/focus and one consistent unsaved-changes policy.
- Fresh static risk for a future bounded #556 slice: `vehicle_documents_report_ui.py` uses fixed horizontal top/footer at minimum 900×540 and has no dedicated small-viewport live regression.
- Recommended next bounded #164 slice: P-5 format selector + one `Зберегти…`, without content/calculation/plan-fact changes.
- Full report: `docs/maintenance/AUDIT_164_556_2026-12-05.md`.

## Historical anchors
- Taxo 10.3 / `v10.3` — immutable rollback source `7d2044d2cad00acdd7d6fccdad2ffc037dc2bf60`.
- Stable r4 exact source `956f7804a34218f7264561a3c1e07a7965965cf0`.
- r7 exact source `b411ba4e982a97fa2892e8b9dfcef7785959cb05`.
- r8 exact source `a4e135f5a620b131d981649090dd31f7da731103`.
- r9 exact source `c2e3b26c0c7a172ce697886930f8a5135eebe722`.
- r10 exact source `8fd14f9a1fea053176e7d71422e79eb95cea7b90`.
- r1 exact source `2aed24532792c5c94a6a235ab69961891f1e30da`.
- older release/tag rollback anchors remain immutable.

## Localization — 10.27-r3
- runtime UI: uk/en/de/es/fr/ko/ja/zh-CN;
- visible language selector is persistent and applies after restart;
- Windows / Windows 7 installer: the same 8 languages;
- current public/user/admin documentation: all 8 project languages;
- Ukrainian remains the canonical persisted business language; localization is display-only;
- Combobox display values map back to canonical stored values;
- arbitrary user/entity data is not phrase-translated;
- official Ukrainian output forms are not silently translated;
- completeness + Unicode smoke run in START/Windows/Win7/macOS regression.

## Previous recovery — r10 CLOSED / COMPLETE
- Public final main after r10 recovery: `1ebeac8472fb21fad6676a66a31f86ae1599f351`.
- Private profile/history anchor: `ee18b00f7912a665763b02b55dd6f3ef644998e5`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.26-r10_TEST` / `1KUB1DSjLaEl2c-69XPXl8HyUNuoKVz3B`.
- Exactly 10 recovery documents; repeated full 10/10 read-back PASS.

## Recovery r1 — CLOSED / COMPLETE
- Public multilingual docs/recovery PR #763: `363b9a8aecd79494715f095e65d74f4ac845b5f5`.
- Private profile/history anchor: `8099b7bf5743486425122e584a6315672bf93cf9`.
- Drive checkpoint: `31_CURRENT_DOCS_2026-12-01_10.27-r1_TEST` / `1FdndgPnBIw_iVXYxJo723HLEWT1RWLmb`.
- Exactly 10 standard recovery documents; first full 10/10 read-back PASS.
- Version-bearing Drive copies confirm r1 exact source `2aed24532792c5c94a6a235ab69961891f1e30da`; цей TEST-checkpoint передує promotion у Stable.
- Product source/tag/assets remain immutable; owner approved the same r1 release for Stable on 01.12.2026.
- After merge, changed public recovery copies are refreshed in the same Drive folder and the second 10/10 read-back confirms the mirror.
- No 10.27-r2 code was started in this closeout.

## Next
Historical note: that next-step statement belonged to the 10.27-r1 checkpoint and is no longer current.


## Stable promotion 10.27-r1 — 01.12.2026
- Owner explicitly approved promotion of existing `v10.27-r1` to Stable/Latest.
- Promotion PR #765 merged as `0f08c573dbc8f03848573f6bd8e518304c6a33b2`.
- Publisher #46683654237 — SUCCESS.
- Live release read-back: `v10.27-r1` is prerelease=false, draft=false, GitHub Latest; tag target remains `2aed24532792c5c94a6a235ab69961891f1e30da`.
- Existing 8 asset IDs/digests are unchanged; no product rebuild/tag move/revision reuse.
- Promotion-branch checks: START #46680971367, Windows #46680971292, Win7 #46680971386, macOS #46680971237 — SUCCESS; Windows/Win7 Defender/integrity PASS.
- Public README and UA/EN/DE/ES/FR/KO/JA README translations plus current guides/state/release docs synchronized for Stable r1.
- Stable recovery folder created: `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs`.
- Stable closeout first-pass recovery is **CLOSED / COMPLETE**: private anchor `1fa72d8b952b1f6b7b2276fe048704b4e3092bd9`; Drive `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs`; exactly 10 documents; first full 10/10 read-back PASS.
- Final same-folder refresh/read-back after this status-marker merge is mirror verification only.


## Stable recovery closeout — CLOSED / COMPLETE
- Public closeout foundation PR #766 merged as `b6d49f13ed69355397c3f2a4d24851d101606dfc`.
- Private final Stable anchor: `1fa72d8b952b1f6b7b2276fe048704b4e3092bd9`.
- Drive checkpoint: `32_CURRENT_DOCS_2026-12-01_10.27-r1_STABLE` / `1z0BTgch6kFWJyEJRxiltEgLV1MtVCMZs`.
- Folder contains exactly 10 standard recovery documents; first complete read-back 10/10 PASS.
- Version-bearing copies confirm Stable/Latest r1 exact source; START_HERE is version-neutral by design.
- No 10.27-r2 work was started during closeout.


## 10.27-r2 — architecture / Current Test
- Fresh inventory started from final Stable main `46c7e0c51a4fd5186c88ef14fcb6acb032b0f65c`.
- `parse_attestation_period` + `format_attestation_period` moved to `src/taxo/attestation_period.py`.
- Compatibility `main.<function>` re-export preserved.
- `main.py`: 15 597 → **15 579** lines.
- No Tk/main dependency in the new module; no DB/schema/plan-fact/storage/user-data change.
- Route parser was deliberately left in main because it still shares `time_to_minutes`.
- Exact product source: `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`; START #46703479214 — 1843/1843 PASS; Windows #46703478995; Win7 #46703478956; macOS #46703479192 — SUCCESS; Windows/Win7 Defender + integrity PASS; publisher #46706005312 SUCCESS.
- Next free revision after recovery is **10.27-r3**, reserved for Issue #769 localization.


## Recovery 10.27-r2 — CLOSED / COMPLETE
- Public recovery/docs base before final marker: `275d290e1e881481957d98dfe0943b5833c15caa`.
- Private profile/history anchor: `68568c6ea4f5a2d19d5be25a14ab6103c56f3278`.
- Drive checkpoint: `33_CURRENT_DOCS_2026-12-01_10.27-r2_TEST` / `1j9NQhAzW5K26_qXbtMD8n32YpO1BrCz9`.
- Exactly 10 standard recovery documents; first full 10/10 read-back PASS.
- Version-bearing copies confirm Current Test `v10.27-r2`, exact source `689813d2faa67a8e46a6f1c25e696841d9fa2a4a`, publisher #46706005312 and Stable/Latest `v10.27-r1`; START_HERE is version-neutral.
- Final same-folder refresh/read-back after this marker merge is mirror verification only.
- No 10.27-r3 code has started.


## 10.27-r3 — full localization / Current Test
- Issue #769 product work merged through PR #773 as exact immutable product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`.
- Final PR tree and merged product tree are identical (`4cea69fbf4eb6fb35d73f9758a49ad6944ff5f66`).
- Exact-source matrix: START #46957941240 — 1875/1875 PASS; Windows #46957941216; Win7 #46957941325; macOS #46957941162 — SUCCESS; Defender/integrity PASS.
- `v10.27-r3` published by #46969384618 as prerelease=true with exactly 8 canonical assets and exact tag target `4a13bae…`.
- GitHub artifact-storage transient 503s were handled by release-maintenance PR #776; this did not change product source or Stable.
- Stable/Latest remains `v10.27-r1`; previous Current Test r2 remains immutable history.
- Recovery r3 is **CLOSED / COMPLETE**: public recovery foundation `210b57791f4dad72fcef68d27d7d4b4f96d80107`; private anchor `4a109d9d8bc13d8605f3c96e1b284945ab7a895a`; Drive `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj`, exactly 10 standard documents, first and repeated 10/10 read-back PASS.

## Recovery 10.27-r3 — CLOSED / COMPLETE
- Public product source remains immutable: `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`; release `v10.27-r3` remains Test/prerelease with 8 canonical assets.
- Public recovery foundation PR #778 merged as `210b57791f4dad72fcef68d27d7d4b4f96d80107`; all PR checks passed.
- Private recovery anchor: `4a109d9d8bc13d8605f3c96e1b284945ab7a895a`.
- Drive checkpoint: `34_CURRENT_DOCS_2026-12-02_10.27-r3_TEST` / `11WCWiHYiZDiOA7uOOLBgMdwMQydCNAEj`.
- Exactly 10 standard recovery documents; first 10/10 and repeated 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r1`; no promotion was performed.
- No post-r3 product code was started during this recovery closeout.

## 10.27-r4 — order participant active-order guard / Current Test
- Issue #553/#556 audit confirmed the existing end-to-end order participant/vehicle implementation already covers add, cumulative multi-select/search, role/note edit, remove, fresh reopen, preview sync, structured DOCX/PDF/JPG output and backup→restore.
- Remaining defect fixed in r4: an already-open «Змінити роль / примітку» dialog now re-checks the active order immediately before save. If the register moved to another order, the stale dialog refuses the write, keeps the original role/note unchanged and asks the user to reopen editing.
- New message is display-localized for all 8 runtime locales; persisted values are unchanged.
- No DB/schema, plan/fact, frozen participant snapshot, storage contract or official-output change.
- Product PR #780 merged as exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Exact-source matrix: START #47072541871 — 1876/1876 PASS; Windows #47072541751; Win7 #47072542166; macOS #47072541783 — SUCCESS; Defender/integrity PASS.
- Release-trigger PR #781 merged as `d32857b2b3fcf044d7a898b815893cac6db098e0`; publisher #47074674630 SUCCESS.
- `v10.27-r4` published prerelease=true with exactly 8 canonical assets and exact tag target `10ee33ff…`.
- Stable/Latest remains `v10.27-r1`. Issue #553 remains OPEN pending manual owner acceptance.
- Recovery r4 is **CLOSED / COMPLETE**: public docs merge `5c9848e192cfe77f7ac2001ac1a710c3bb332e40`; private anchor `30afb85b4d0132e6497e1a642e7a782dc951cebd`; Drive `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`, exactly 10 standard documents, first and repeated 10/10 read-back PASS.

## Recovery 10.27-r4 — CLOSED / COMPLETE
- Current Test remains `v10.27-r4`, exact immutable product source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 canonical assets, prerelease=true.
- Public recovery/docs merge: `5c9848e192cfe77f7ac2001ac1a710c3bb332e40`.
- Private recovery anchor: `30afb85b4d0132e6497e1a642e7a782dc951cebd`.
- Drive checkpoint: `35_CURRENT_DOCS_2026-12-03_10.27-r4_TEST` / `1K17r2NQjjY8XN8TaBYPwEUuCXAfuI0Yk`.
- Exactly 10 standard recovery documents; first 10/10 and repeated 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r1`; no promotion was performed.
- Issue #553 remains OPEN only because manual owner acceptance is still required.

## Stable promotion 10.27-r4 — 03.12.2026
- Owner explicitly approved existing `v10.27-r4` for Stable/Latest.
- Promotion PR #784 merged as `273dc268c8b40fee2362060bd96ede66644fc2e3`; publisher #47096686322 SUCCESS.
- Live release read-back: prerelease=false, draft=false, GitHub Latest, exact target `10ee33ff66d8f79757ab40291ea7f709951421bb`.
- Existing 8 asset IDs and SHA-256 digests are unchanged; no rebuild or tag move.
- Stable recovery remains OPEN until public docs, private profile/history and separate exactly-10 Drive Stable checkpoint are synchronized and repeatedly read back.

## Stable recovery 10.27-r4 — CLOSED / COMPLETE
- Stable/Latest remains `v10.27-r4`, exact immutable source `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 unchanged assets, GitHub Latest.
- Public Stable docs/recovery foundation: `46b65366ab7213a41a065a6f00f365f65710273b`.
- Private recovery anchor: `288704c0eeb27b745552e5c4603837aafbf4eec3`.
- Drive checkpoint: `36_CURRENT_DOCS_2026-12-03_10.27-r4_STABLE` / `1-5sVQtpDVX5-XGcg2f8AjuT2s8ocv4z0`.
- Exactly 10 standard recovery documents; first and repeated 10/10 read-back PASS.
- Previous Stable / rollback remains `v10.27-r1`.
- No 10.27-r5 product code started during Stable recovery.

## 10.27-r5 — P-5 filename scope / Current Test
- «Табель П-5» now proposes `Табель_П5_YYYY-MM_активні-працівники.*` or `Табель_П5_YYYY-MM_усі-працівники.*`.
- Helper owner: `src/taxo/personnel_p5_filename.py`; `personnel_v91.py` calls it; no new logic in `main.py`.
- No DB/schema/storage/backup/plan-fact change.
- Issue #164 remains open for the wider UX program.
- Recovery r5 remains OPEN until public/private/Drive repeated 10/10 closeout.

## Recovery 10.27-r5 — CLOSED / COMPLETE
- Current Test: `v10.27-r5`, exact immutable source `5555ec71fd1b08a01b68e0bc66e812448451933d`, 8 assets, prerelease=true.
- Public docs/recovery foundation: `79d3ee4d921f06892d26e5b99ca3994b6052d4d6`.
- Private profile close anchor: `74ea71c6de3fd15e126aa85b6ec5d318872a7952`.
- Drive checkpoint: `37_CURRENT_DOCS_2026-12-03_10.27-r5_TEST` / `1pPJ0Z36Yp2wyfxnFOex0_BEWitdog9Xn`.
- Exactly 10 standard recovery documents; first and repeated 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r4`.
- Issue #164 remains OPEN for the broader UX program.
- Next free product revision after final mirror: `10.27-r6`.

## 10.27-r6 — narrow-window order participant UI / Current Test
- Picker hint wrap follows actual container width; tested at 760×520.
- Edit-dialog identity wrap follows actual container width; tested at 520×240.
- «Додати вибрані» and «Зберегти зміни» remain mapped and inside dialog bounds in live Tk regression.
- No DB/schema/business logic/storage/official-form change.
- Issue #556 remains OPEN for wider/manual DPI/navigation acceptance.
- Recovery r6 is **CLOSED / COMPLETE**: public docs foundation `ebe12b1cae342221bf5c73feef5e42e86f5759e6`; private anchor `2a8584a287a7526ccb5630e32356e935442a1a66`; Drive `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO`, exactly 10 docs, first and repeated 10/10 PASS.

## Recovery 10.27-r6 — CLOSED / COMPLETE
- Current Test: `v10.27-r6`, exact immutable source `5bf5b40001dc24d09600c4b0af9085038494cc64`, 8 assets, prerelease=true.
- Public docs/recovery foundation: `ebe12b1cae342221bf5c73feef5e42e86f5759e6`.
- Private recovery anchor: `2a8584a287a7526ccb5630e32356e935442a1a66`.
- Drive checkpoint: `38_CURRENT_DOCS_2026-12-03_10.27-r6_TEST` / `1bchkjihjLfkRxN4PEHGLBmiB7mgQj5fO`.
- Exactly 10 standard documents; first and repeated full read-back 10/10 PASS.
- Stable/Latest remains `v10.27-r4`.
- Issue #556 remains OPEN for wider/manual DPI/navigation acceptance.
- Next free product revision after final mirror: `10.27-r7`.

## 10.27-r7 — vehicle document report filename scope / Current Test
- Output filenames for «Стан документів транспортних засобів» distinguish all four combinations of active/all vehicles × issues/all statuses.
- Helper owner: `src/taxo/vehicle_document_report_filename.py`; UI calls it from `vehicle_documents_report_ui.py`; no new logic in `main.py`.
- PDF/XLSX contents, filters, DB/schema/business/storage/backup and official Ukrainian forms are unchanged.
- Issue #164 remains OPEN for the wider UX/report naming program.
- Recovery r7 is **CLOSED / COMPLETE**: public foundation `faa86bcf68c3b9ed30b169499d0d6acf8f5ab5e5`; private anchor `8242fc9362bbd25d8652328fbd380a5f02dd80a8`; Drive `39_CURRENT_DOCS_2026-12-03_10.27-r7_TEST` / `1v4XaRakzWmKbJ6lIjKS-rybmZvS-WLuJ`; first and repeated 10/10 PASS.

## Recovery 10.27-r7 — CLOSED / COMPLETE
- Current Test: `v10.27-r7`, exact immutable source `f63c9fbf7530e562c60bd1cd9499aa4d531bb27f`, 8 assets, prerelease=true.
- Public docs/recovery foundation: `faa86bcf68c3b9ed30b169499d0d6acf8f5ab5e5`.
- Private recovery anchor: `8242fc9362bbd25d8652328fbd380a5f02dd80a8`.
- Drive checkpoint: `39_CURRENT_DOCS_2026-12-03_10.27-r7_TEST` / `1v4XaRakzWmKbJ6lIjKS-rybmZvS-WLuJ`.
- Exactly 10 standard documents; first and repeated 10/10 read-back PASS.
- Stable/Latest remains `v10.27-r4`.
- Issue #164 remains OPEN for broader UX/report naming; Issue #556 remains OPEN for broader/manual DPI/navigation acceptance.
- Next free product revision after final mirror: `10.27-r8`.

## 10.27-r8 — Control №340 filename / Current Test
- Suggested PDF filename changed from `Аналіз_340_<ПІБ>_YYYY_MM.pdf` to `Контроль_340_YYYY-MM_<ПІБ>.pdf`.
- Unsafe filename characters in the driver name remain sanitized.
- Calculations, PDF contents, driver/month selection, DB/schema, plan/fact, storage/backup and official forms are unchanged.
- Product owner remains `src/taxo/work_analysis_ext.py`; no new logic in `main.py`.
- Recovery r8 is **CLOSED / COMPLETE** after public/private sync and first/repeated Drive 10/10; final same-folder refresh after the public closeout marker is mirror verification only.

## Recovery 10.27-r8 — CLOSED / COMPLETE
- Current Test: `v10.27-r8`, exact immutable source `a1f2eb2a045e44a86e55f0e6cb83077bcf0bbd48`, 8 assets, prerelease=true.
- Public docs/recovery foundation: `1ba795120eedcd535e176ddf0344887e15209036`.
- Private recovery anchor: `175bb3ad89ddb4ee265eb2289c0827e23866588b`.
- Drive checkpoint: `40_CURRENT_DOCS_2026-12-03_10.27-r8_TEST` / `1vlsGKuD-RHSnUE-SgO1iktUU2Lk7eKpp`.
- Exactly 10 standard documents; first and repeated full read-back 10/10 PASS.
- Stable/Latest remains `v10.27-r4`.
- Issue #164 remains OPEN for broader UX/report naming; Issue #556 remains OPEN for broader/manual DPI/navigation acceptance.
- Next free product revision after final mirror: `10.27-r9`.


## Recovery r9 TEST — CLOSED / COMPLETE (04.12.2026)
- Current Test release: `v10.27-r9`, exact product source `4529ee2b3e8fee2b8a402ec3036882e30dca0efa`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r4`.
- Public docs/recovery foundation PR #807 merged as `8d9d4616b4736a0f3c4df85ddedb1e363a78ec86`.
- Final public recovery checkpoint PR #808 merged as `73b2a153d7a9338af700d9bc0cb3d6cee2b31c42`.
- Drive checkpoint `41_CURRENT_DOCS_2026-12-04_10.27-r9_TEST` / `1j4FTX6PhD40Ci7PY58I-yMQs_HU98_tS` contains exactly 10 standard documents.
- First full read-back 10/10 PASS; after TAXO_PROFILE refresh repeated full read-back 10/10 PASS.
- Final same-folder mirror after PR #808: 10/10 PASS.
- Recovery `10.27-r9 TEST` is CLOSED / COMPLETE. Fresh live backlog audit is required before the next r10 slice.


## Current Test — 10.27-r10
- exact immutable source: `57a22e7a3456afb5763748b1daa9de6de986b0eb`;
- product PR #810; release trigger PR #811 → `9ad963bf9b9f694efd4caaa36f097b7f1bbb204c`;
- 8 canonical assets; prerelease=true; publisher #47354066832 SUCCESS;
- START 1899/1899, Windows, Win7, macOS Intel/ARM and security gates PASS;
- filename-only Issue #164 slice: editable prepared-DOCX copy suggested name is Ukrainian and human-readable;
- DB/schema, snapshot/catalog/storage, DOCX content, plan/fact unchanged;
- Recovery r10 TEST IN PROGRESS; no next revision before closeout.


## Recovery r10 TEST — CLOSED / COMPLETE (04.12.2026)
- Current Test release: `v10.27-r10`, exact product source `57a22e7a3456afb5763748b1daa9de6de986b0eb`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r4`.
- Public docs/recovery foundation PR #812 merged as `234867628b74355a2fef6697a78a9d6bcd91404f`.
- Final public recovery checkpoint PR #813 merged as `61d0684d35432c70b3056f03cca488dcf3eb5442`.
- Drive checkpoint `42_CURRENT_DOCS_2026-12-04_10.27-r10_TEST` / `1kUeRo3SQx5mLPMsvGhfiimUf9PcrYP3j` contains exactly 10 standard documents.
- First full read-back 10/10 PASS; after TAXO_PROFILE refresh repeated full read-back 10/10 PASS.
- Final same-folder mirror after PR #813: 10/10 PASS.
- Recovery `10.27-r10 TEST` is CLOSED / COMPLETE. Fresh live backlog audit is required before the next product revision.


## Current Test — 10.28-r1
- exact immutable source: `170a7fa48aabf40c2707aca0d5c604034f62b1a8`;
- product PR #815; release trigger PR #816 → `654572ca4e2d9e16454a60ae2b91bcd751659669`;
- 8 canonical assets; prerelease=true; publisher #47368111404 SUCCESS;
- exact-source START 1904/1904, Windows, Win7, macOS Intel/ARM and security gates PASS;
- filename-only Issue #164 slice: prepared DOCX visible filename uses timestamp + edit revision, not snapshot ID;
- snapshot/provenance, storage/catalog, DB/schema, plan/fact and DOCX content unchanged;
- Recovery 10.28-r1 TEST IN PROGRESS; no r2 before closeout.


## Recovery 10.28-r1 TEST — CLOSED / COMPLETE (04.12.2026)
- Current Test: `v10.28-r1`, exact product source `170a7fa48aabf40c2707aca0d5c604034f62b1a8`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r4`.
- Public docs/recovery foundation PR #817 merged as `e2ffc6e6f2c2f1a1947d33b3c00515affe06a2f7`.
- Final public recovery checkpoint PR #818 merged as `464d865254dbe5af58f89bbcacaa584b007d7d33`.
- Drive checkpoint `43_CURRENT_DOCS_2026-12-04_10.28-r1_TEST` / `1xOj2HknJN0jDUZZ4DRMEaFdZorL4Zo3j` contains exactly 10 standard documents.
- First full read-back 10/10 PASS; after TAXO_PROFILE refresh repeated full read-back 10/10 PASS.
- Required final same-folder mirror after PR #818: 10/10 PASS.
- Recovery `10.28-r1 TEST` is CLOSED / COMPLETE.
- Fresh live backlog audit is required before the next r2 slice.


## Current Test — 10.28-r2
- exact immutable source: `22b0a5c01f2945b8ce6716474295a01472d2b25a`;
- product PR #820; release trigger PR #821 → `6df299eaa75643344c0fdc8259b3a26bfb82f72e`;
- 8 canonical assets; prerelease=true; publisher #47385836304 attempt 2 SUCCESS;
- START 1905/1905, Windows, Win7, macOS Intel/ARM and security gates PASS;
- filename-only Issue #164 slice: prepared PDF filename uses readable timestamp + revision, no internal document ID;
- PDF content, snapshot/provenance, catalog/store/index, DB/schema, plan/fact unchanged;
- Recovery r2 TEST IN PROGRESS; no r3 before closeout.


## Recovery 10.28-r2 TEST — CLOSED / COMPLETE (04.12.2026)
- Current Test release: `v10.28-r2`, exact product source `22b0a5c01f2945b8ce6716474295a01472d2b25a`, 8 assets, prerelease=true; Stable/Latest remains `v10.27-r4`.
- Public docs/recovery foundation PR #822 merged as `415862a474e867ed527d2a700f26f983dfa656d7`.
- Final public recovery checkpoint PR #823 merged as `eac20ad56c3e73b0fbb05d142f18cfd9eefd5530`.
- Drive checkpoint `44_CURRENT_DOCS_2026-12-04_10.28-r2_TEST` / `1wxauEKo7mNp7Oi58IGXLEqF6cDO6uE9D` contains exactly 10 standard documents.
- First full read-back 10/10 PASS; after TAXO_PROFILE refresh repeated full read-back 10/10 PASS.
- Required final same-folder mirror after PR #823: 10/10 PASS.
- Recovery `10.28-r2 TEST` is CLOSED / COMPLETE. Fresh live backlog audit is required before the next r3 slice.


## 10.28-r3 — route schedule architecture / Current Test
- Product PR #825 merged as exact immutable source `18a3109524e5ca935d05e89f65baf6f9171d1747`.
- Exact-source START **1912/1912 PASS**; Windows, Win7, macOS Intel/ARM SUCCESS; Windows/Win7 Defender + post-scan integrity PASS.
- Release-trigger PR #826 merged as `8d79a97e5ac0ffb81d7af3afaa80dcf455768555`; publisher #47402635644 SUCCESS.
- `v10.28-r3`: 8 canonical assets, prerelease=true, draft=false, exact target `18a31095…`.
- Stable/Latest remains `v10.27-r4`.
- Scope is architecture-only Issue #290: route schedule/time helpers extracted to `src/taxo/route_schedule.py`; old `main.<name>` API preserved; `main.py` 15 580 → 15 473.
- Recovery r3 TEST is IN PROGRESS; no 10.28-r4 code before closeout.


## Recovery 10.28-r3 Stable — CLOSED / COMPLETE
- Public final checkpoint PR #831 merged as `b4ad5aaf2079e0f82fee16b68d65e1d5273bb37a`.
- Private recovery anchor: `44cc4c34dea0b99ba5ec219eef338a60a676e981`.
- Drive: `46_CURRENT_DOCS_2026-12-04_10.28-r3_STABLE` / `128xqwFDI6zr80hFmxIb84HCiQZt9-_Qp`.
- Exactly 10 standard recovery documents.
- First / repeated / required final same-folder read-backs: **10/10 PASS**.
- Stable/Latest remains `v10.28-r3`; exact product source/tag/8 assets are unchanged.
- Recovery CLOSED / COMPLETE. Next revision starts only after fresh live reconciliation/backlog audit.


## Recovery #55 — CLOSED / COMPLETE
- Post-maintenance public docs source before close marker: `2fcaf1b6008cd3019186ed26dbaddbf7483999c4` (PR #891).
- Drive checkpoint #55: `55_CURRENT_DOCS_2026-12-07_10.29-r1_STABLE_MAINTENANCE` / `1dN16JexUy2u4JW2P49HCQm0xRyfVvWbP`.
- Historical #54 remains unchanged.
- Folder count: exactly **10** standard recovery docs.
- First source-vs-Drive read-back: **10/10 PASS** with counts profile 246/246, handoff 42/42, state 394/394, worklog 2441/2441, checkpoint 37/37, release index 120/120, product status 265/265, START 89/89, README 233/233, storage/AI 274/274.
- After private #55 record, TAXO_PROFILE same-folder refresh was corrected for the known trailing "." artifact and re-read **254/254 exact**.
- Post-marker same-folder full 10/10 read-back remains mandatory close evidence but does not reopen the CLOSED / COMPLETE state.
- No 10.29-r2 product code was started during maintenance closeout.
