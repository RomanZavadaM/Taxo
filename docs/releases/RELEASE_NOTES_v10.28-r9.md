# Taxo 10.28-r9 — винесення логіки частин зміни з main.py

10.28-r9 — вузький behavior-preserving architecture-крок Issue #290 після повністю закритого recovery 10.28-r8. Ревізія не додає нової бізнес-функції: один зв'язний чистий блок нормалізації та перевірки частин зміни винесено з монолітного `main.py` у `src/taxo/worklog_segments.py`.

## Що змінено

У новий pure module винесено 12 helper-функцій:

- `_record_value`;
- `interval_within`;
- `_segment_work_pair`;
- `segments_summary`;
- `normalized_segment_intervals`;
- `segment_overlap_details`;
- `segments_union_minutes`;
- `segments_overlap_minutes`;
- `gaps_minutes`;
- `gaps_summary`;
- `segment_overlap_message`;
- `segment_integrity_issues`.

`main.py` імпортує та re-export-ить ті самі імена, тому старі `main.<name>` і `core.<name>` callers зберігають контракт. Розмір `main.py` зменшено з **15 414** до **15 172** рядків. `START.bat` package preflight тепер вимагає `src\taxo\worklog_segments.py`.

Новий модуль не імпортує `main`, не містить Tk, SQL, workspace paths або mutable application state. Залежності — вже винесені pure helpers `route_schedule.time_to_minutes` та `duration_values.minutes_hhmm`.

Не змінюються DB/schema, plan/fact, UI, storage/backup, офіційні форми, #164 або #556.

## Pre-version gate

PR #870, final exact head `3e289699599166fa42c0b2e48a8b7f7c90c7fe3d`, merged to main as `4afb05cec2d15d982b3e38a370d5cdd83ca73e7d`.

Перший test head `b3b99c074f285ccc139f7123026e036b9cf926ec` відтворив одну помилку в **новому test assertion**, а не product regression: тест помилково очікував `drive_overlap` для інтервалів 08:00–10:00 і 10:00–12:00, які лише стикуються. Guard виправлено так, щоб він перевіряв правильну відмінність: `work_overlap` є, `drive_overlap` немає.

Final pre-version evidence:

- START #47684139806 — **1938/1938 PASS**;
- Windows #47684139751 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47684139741 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47684139867 — **ARM64 + x86_64 SUCCESS**.

## Candidate / release boundary

На candidate-етапі:

- machine identity: **10.28-r9**;
- Stable/Latest лишається **v10.28-r3**;
- опублікований Current Test до завершення r9 — **v10.28-r8**;
- `.release/full-current` навмисно лишається **10.28-r8**.

Після повного candidate gate окремий release-finalization PR синхронізує `.release/full-current = 10.28-r9` і лише залежні release guards. Його merge commit має стати immutable exact product source і повторно пройти START/Windows/Windows 7/macOS Intel+ARM + Defender/integrity перед guarded publisher.

Issue #290 лишається **OPEN** після цього bounded extraction.


## Candidate gate / finalization

Final candidate head `8bc7e47c8636e76019b6466e038fa020e6f8b625` passed the full candidate gate:

- START #47687881550 — **1938/1938 PASS**;
- Windows #47687881545 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47687881573 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47687881588 — **ARM64 + x86_64 SUCCESS**.

The first candidate bump exposed **111** historical version-identity guards. After targeted synchronization, a second gate exposed **40** residual identity assertions where VERSION checks sat adjacent to the protected `.release/full-current` marker. Those were corrected without changing product logic. No product regression was found.

This release-finalization branch changes `.release/full-current: 10.28-r8 → 10.28-r9` and only the dependent marker guards. Stable remains `10.28-r3`. The finalization merge commit must become the immutable exact product source and pass a fresh full exact-source gate before any publisher run.

## Exact-source gate і публікація

Final candidate head `8bc7e47c8636e76019b6466e038fa020e6f8b625` passed the full candidate gate and PR #871 merged as `5901c0f63e131094ea076044d93cf5cf1c5fd9fa`.

Release-finalization PR #872 synchronized `.release/full-current = 10.28-r9` plus only dependent marker guards and merged as immutable exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`.

Exact-source evidence:
- START #47689400026 — **1938/1938 PASS**;
- Windows #47689400004 — **SUCCESS**, Defender + post-scan integrity PASS;
- Windows 7 #47689399986 — **SUCCESS**, Defender + post-scan integrity PASS;
- macOS #47689399989 — **ARM64 + x86_64 SUCCESS**.

Publisher-trigger PR #873 passed its own protected checks, merged as `4a3ccc704a3b21a141943d54011e5ababc007edd` with the exact-source resolver token, and publisher #47690626094 completed **SUCCESS**.

Published release:
- tag: `v10.28-r9`;
- exact target: `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`;
- prerelease: `true`;
- exactly **8 canonical assets**;
- Stable/Latest remains `v10.28-r3`.

Issue #290 remains **OPEN** for later bounded behavior-preserving extractions.
