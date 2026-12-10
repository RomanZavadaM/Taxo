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

Promotion використовує **той самий immutable release `v10.29-r8`**, exact source `7b0138dd6fa384024a6400bba85aa05b76d5ecc0` і ті самі 8 перевірених assets. Нової компіляції та переміщення tag немає. Stable publisher перейменував candidate assets у чисті Stable-назви зі збереженням asset ID/digest, оновив checksum manifest лише через нові назви та встановив `prerelease=false` / GitHub Latest. Попередній Stable / rollback після promotion — **v10.29-r1**.

## Фактичний Stable promotion

- Stable PR #937 head `9e37cd26ea111b77fafe03c528fba65bce9a5d1c` пройшов повний gate: START #48629739374 — **2007/2007 PASS**; Windows #48629739430 / Win7 #48629739373 / macOS #48629739584 — SUCCESS; Defender/integrity PASS.
- PR #937 merged as `e04a5c7f07bd746450c26988e7c04fb378a73ded`.
- Stable publisher #48631111429 / run #159 — **SUCCESS**.
- `v10.29-r8`: `prerelease=false`, GitHub Latest, exactly 8 clean Stable assets.
- Exact immutable tag/source remains `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`.
- Seven package assets retained the same asset IDs and SHA-256 digests; checksum manifest was regenerated only because filenames changed.
- No rebuild and no tag move.
- Previous Stable / rollback: **v10.29-r1**.
- Newer Current Test: none.
