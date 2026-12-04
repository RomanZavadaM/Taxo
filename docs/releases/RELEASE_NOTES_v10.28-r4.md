# Taxo 10.28-r4 — модуль перетворення тривалості

10.28-r4 продовжує Issue #290 одним малим behavior-preserving кроком.

## Що змінилось
Сім допоміжних перетворень робочого часу/тривалості винесені з великого `main.py` у чистий `src/taxo/duration_values.py`.

Користувацька поведінка не змінюється:
- `2:30`, `2.5`, `2,5` і legacy decimal значення трактуються так само;
- формат `ГГ:ХХ`, десяткове відображення та signed balance лишаються тими самими;
- старі `main.<name>` доступні через import/re-export.

## Архітектурний результат
- `main.py`: 15 473 → 15 414 рядків;
- новий модуль не залежить від Tk або `main`;
- START preflight та regression захищають ownership і стару поведінку.

## Не змінено
DB/schema, plan/fact, storage/backup, робочі дані, UI, офіційні українські форми, release/security механізми.

## Перевірка
- exact product source: `2e08336a507d2599d666b3354870964e8a7f40df`;
- START #47423273125 — **1918/1918 PASS**;
- Windows #47423273917 — SUCCESS; Defender + post-scan integrity PASS;
- Win7 #47423272451 — SUCCESS; Defender + post-scan integrity PASS;
- macOS #47423272629 — Intel + ARM SUCCESS;
- publisher #47425411982 — SUCCESS;
- release: prerelease=true, exactly 8 canonical assets, tag target `2e08336a507d2599d666b3354870964e8a7f40df`;
- Stable/Latest remains v10.28-r3.
