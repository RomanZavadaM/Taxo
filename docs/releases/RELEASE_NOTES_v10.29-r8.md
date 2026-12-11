# Taxo 10.29-r8 — helper статусу аудиту дня поза main.py

10.29-r8 — вузький технічний крок Issue #290 без зміни поведінки користувача.

## Що зроблено

- `schedule_audit_day_status_text` винесено з `main.py` до `src/taxo/schedule_audit_values.py`;
- історичний доступ `main.schedule_audit_day_status_text` збережено через import/re-export;
- `main.py` зменшено з **14 968** до **14 957** рядків;
- додано окремий regression/ownership guard для нового малого модуля.

## Що НЕ змінюється

Не змінюються UI/layout/navigation, DB/schema, plan/fact і часові розрахунки, зміст звітів, storage/backup, офіційні форми та дані користувача.

## Повна перевірка кандидатної збірки

Після синхронізації лише підтверджених старих перевірок номера версії exact candidate head `779d481dfe57c15a699a0cbd6053dc63e662b199` пройшов:

- START #48558853897 — **2006/2006 PASS**;
- Windows #48558853935 — regression/build/Portable/installer **SUCCESS**, Microsoft Defender та post-scan integrity **PASS**;
- Windows 7 #48558853892 — regression/build/Portable/installer **SUCCESS**, Microsoft Defender та post-scan integrity **PASS**;
- macOS #48558853877 — Intel x86_64 та ARM64 **SUCCESS**.

У candidate gate `.release/full-current` навмисно залишався **10.29-r7**, а `.release/stable-current` — **10.29-r1**.

## Завершення тестової версії

На цьому етапі внутрішній покажчик поточної тестової версії переходить з **10.29-r7** на **10.29-r8**. Стабільна версія залишається **10.29-r1**.

Після інтеграції цього кроку той самий код має ще раз пройти повну exact-source перевірку START + Windows + Windows 7 + macOS Intel/ARM і обов'язкові security/integrity gates перед фактичною публікацією Current Test.

## Фактична публікація Current Test

- exact immutable product source/tag target: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`;
- exact-source START #48562874685 — **2007/2007 PASS**;
- Windows #48562874825 — SUCCESS; Defender + post-scan integrity PASS;
- Windows 7 #48562874697 — SUCCESS; Defender + post-scan integrity PASS;
- macOS #48562874746 — Intel + ARM SUCCESS;
- publisher #48566023401 / run #158 — **SUCCESS**;
- `v10.29-r8` опубліковано як prerelease з рівно 8 assets;
- `.release/full-current = 10.29-r8`;
- Stable/Latest і `.release/stable-current` залишаються **10.29-r1**.

## Stable promotion

Після повного exact-source gate, публікації Current Test, синхронізації 105 живих документів і закритого recovery #62 власник прямо схвалив promotion цієї ж ревізії у Stable/Latest.

Під час початкового promotion використано **той самий release `v10.29-r8`**, exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0` і ті самі 8 перевірених assets. Нової компіляції та переміщення tag не було. Початковий Stable publisher перейменував candidate assets у чисті Stable-назви зі збереженням asset ID/digest, оновив checksum manifest лише через нові назви та встановив `prerelease=false` / GitHub Latest. Попередній Stable / rollback після promotion — **v10.29-r1**.

## Фактичний Stable promotion

- Stable PR #937 head `9e37cd26ea111b77fafe03c528fba65bce9a5d1c` пройшов повний gate: START #48629739374 — **2007/2007 PASS**; Windows #48629739430 / Win7 #48629739373 / macOS #48629739584 — SUCCESS; Defender/integrity PASS.
- PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`.
- Stable publisher #48631111429 / run #159 — **SUCCESS**.
- `v10.29-r8`: `prerelease=false`, GitHub Latest, exactly 8 clean Stable assets.
- Exact immutable tag/source remains `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`.
- На момент початкового promotion сім package assets зберегли ті самі asset ID і SHA-256; checksum manifest було регенеровано лише через зміну filenames.
- No rebuild and no tag move.
- Previous Stable / rollback: **v10.29-r1**.
- Newer Current Test: none.

## Stable packaging maintenance — 11.12.2026

Після фінального зовнішнього аудиту виявлено, що чотири Portable ZIP мали чисті Stable filenames, але коренева папка **всередині** ще містила `candidate_r8`. Власник прямо дозволив виправити пакування в чинній Stable **10.29-r8** без нової ревізії.

- PR #947 додав безпечний ZIP root normalizer і regression guard; START **2010/2010 PASS**, Windows / Win7 / macOS Intel+ARM SUCCESS.
- Publisher run #161 fail-closed зупинився до заміни assets через надто сувору перевірку нульового Windows ZIP `external_attr`; реліз не був пошкоджений.
- PR #948 виправив лише цю metadata-перевірку; START **2011/2011 PASS**, Windows / Win7 / macOS Intel+ARM SUCCESS.
- PR #948 merged as `c65a596e1385265fa339c2d917e2b915534096fc`; Stable publisher **#48755222568 / run #162 SUCCESS**.
- Усі 4 Portable ZIP перепаковані лише на рівні ZIP-контейнера: `Taxo_v10_29_candidate_r8_...` → `Taxo_v10_29_r8_...` у внутрішній кореневій папці.
- Для кожного Portable publisher підтвердив **payload bytes preserved**; код програми, БД, користувацькі дані та функціональність не змінювались.
- Нові Portable SHA-256: Windows x64 `88f973074677c7013811763f1b7ac514206fdca54d81331f301c53ffbdf8ba66`; Windows 7 x64 `c078b2bc8f8299c5b41b539e4f582a64b6ce305986efb559cd720fd6c71bfba7`; macOS arm64 `7ae24dc8abac97dab3142e8627538410d4c051960e7bb320dee36537c0a445df`; macOS x86_64 `edb67e42d65527b90ad325d148f8036b0ab5d2aadcf30d0b53f6f3ad170f4869`.
- Setup Windows x64, Setup Windows 7 x64 і START зберегли попередні asset IDs та SHA-256.
- `SHA256SUMS_v10_29_r8.txt` регенерований для нових Portable containers; SHA-256 manifest: `7d3258610ffd1091111abc50a8f447b49dd96c1f26056e25287f28d859e924ae`.
- Exact tag/source **не пересувався**: `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`. Версія лишається **v10.29-r8 Stable/Latest**; нової ревізії немає.
