# Taxo 10.29-r8 — Current Test candidate

## Межа зміни

10.29-r8 продовжує Issue #290 одним вузьким behavior-preserving кроком:

- `schedule_audit_day_status_text` винесено з `main.py` до `src/taxo/schedule_audit_values.py`;
- історичний доступ `main.schedule_audit_day_status_text` збережено через import/re-export;
- `main.py` зменшено з 14 968 до **14 957** рядків;
- додано окремий regression/ownership guard для нового чистого модуля.

## Що не змінено

- UI/layout/navigation;
- DB/schema;
- plan/fact та часові розрахунки;
- зміст звітів;
- storage/backup;
- офіційні форми;
- дані користувача.

## Candidate boundary

- `APP_VERSION`, `VERSION.txt`, `START.bat` = **10.29-r8**;
- `.release/full-current` навмисно лишається **10.29-r7** до окремої release-finalization перевірки;
- `.release/stable-current` лишається **10.29-r1**;
- Stable/Latest лишається **v10.29-r1**.

Release/publisher evidence буде дописано лише після повного candidate → finalization → exact-source → publisher циклу.
